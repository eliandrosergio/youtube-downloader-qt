"""Lógica do YouTube Downloader.

A interface vive nos arquivos .ui (editáveis no Qt Designer) e é convertida
para Python com o pyside6-uic:

    pyside6-uic designer/main_window.ui -o src/ui_main_window.py
    pyside6-uic designer/choose_format_dialog.ui -o src/ui_choose_format_dialog.py
    pyside6-uic designer/about_app_dialog.ui -o src/ui_about_app_dialog.py
    pyside6-uic designer/about_me_dialog.ui -o src/ui_about_me_dialog.py

Este arquivo só contém a lógica: formatos, threads do yt-dlp e os
controladores que ligam os widgets aos eventos.
"""

import copy
import html
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

import yt_dlp
from PySide6.QtCore import Qt, QThread, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QIcon, QPainter, QPainterPath, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QMainWindow,
    QMessageBox,
)
from yt_dlp.version import __version__ as YTDLP_VERSION

from ui_about_app_dialog import Ui_AboutAppDialog
from ui_about_me_dialog import Ui_AboutMeDialog
from ui_choose_format_dialog import Ui_ChooseFormatDialog
from ui_main_window import Ui_MainWindow

APP_VERSION = "1.2.0"
PHOTO_PATH = BASE_DIR / "assets" / "eliandro.jpg"
APP_ICON_PATH = BASE_DIR / "assets" / "icons" / "icon.png"

# O YouTube exige um runtime JavaScript para liberar os formatos.
JS_RUNTIMES = {"deno": {}, "node": {}}

DYNAMIC = "Escolher ao analisar"


# --------------------------------------------------------------------------
# Especificações de formato (dicionários de opções do yt-dlp)
# --------------------------------------------------------------------------
def video_spec(height=None) -> dict:
    """Vídeo MP4 com a melhor qualidade até `height` (ou a melhor, se None)."""
    if height is None:
        fmt = "bv*+ba/b"
    else:
        # Fallback final (wv*+ba/w): se o vídeo não tiver nada <= height,
        # baixa a menor qualidade disponível em vez de falhar.
        fmt = f"bv*[height<={height}]+ba/b[height<={height}]/wv*+ba/w"
    return {"format": fmt, "merge_output_format": "mp4"}


MP3_SPEC = {
    "format": "bestaudio/best",
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }
    ],
}

M4A_SPEC = {"format": "bestaudio[ext=m4a]/bestaudio/best"}

PRESETS = {
    "Melhor qualidade (MP4)": video_spec(),
    "Vídeo até 4K / 2160p (MP4)": video_spec(2160),
    "Vídeo até 1440p (MP4)": video_spec(1440),
    "Vídeo até 1080p (MP4)": video_spec(1080),
    "Vídeo até 720p (MP4)": video_spec(720),
    "Vídeo até 480p (MP4)": video_spec(480),
    "Vídeo até 360p (MP4)": video_spec(360),
    "Vídeo até 240p (MP4)": video_spec(240),
    "Áudio (MP3)": MP3_SPEC,
}


def human_size(n) -> str:
    if not n:
        return ""
    n = float(n)
    for unit in ("B", "KiB", "MiB"):
        if n < 1024:
            return f"{n:.0f} B" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} GiB"


def build_format_options(info: dict, show_size: bool = True) -> list[tuple[str, dict]]:
    """Transforma a lista de formatos do vídeo em opções legíveis.

    Em playlists o tamanho não é mostrado: seria só o do 1.º vídeo.
    """
    formats = info.get("formats") or []

    def size(f):
        return (f.get("filesize") or f.get("filesize_approx") or 0) if f else 0

    videos = [
        f for f in formats if f.get("vcodec") not in (None, "none") and f.get("height")
    ]
    audios = [
        f
        for f in formats
        if f.get("acodec") not in (None, "none") and f.get("vcodec") in (None, "none")
    ]
    best_audio = max(audios, key=lambda f: f.get("abr") or 0, default=None)
    audio_size = size(best_audio)

    by_height: dict[int, list[dict]] = {}
    for f in videos:
        by_height.setdefault(int(f["height"]), []).append(f)

    options: list[tuple[str, dict]] = []
    for height in sorted(by_height, reverse=True):
        group = by_height[height]
        fps = max((f.get("fps") or 0) for f in group)
        total = max(size(f) for f in group) + audio_size

        parts = [f"{height}p"]
        if fps:
            parts.append(f"{int(fps)} fps")
        parts.append("MP4")
        s = human_size(total) if show_size else ""
        if s:
            parts.append(f"~{s}")
        options.append((" • ".join(parts), video_spec(height)))

    mp3 = "Somente áudio — MP3 (convertido)"
    m4a = "Somente áudio — M4A (original, sem conversão)"
    s = human_size(audio_size) if show_size else ""
    if s:
        m4a += f" • ~{s}"
    options.append((mp3, MP3_SPEC))
    options.append((m4a, M4A_SPEC))
    return options


# --------------------------------------------------------------------------
# Threads
# --------------------------------------------------------------------------
class Cancelled(yt_dlp.utils.DownloadCancelled):
    """Herda de DownloadCancelled para o yt-dlp nunca a engolir (ignoreerrors)."""


class ErrorLog:
    """Logger mínimo: silencia tudo e guarda só os erros."""

    def __init__(self):
        self.errors: list[str] = []

    def debug(self, msg):
        pass

    def info(self, msg):
        pass

    def warning(self, msg):
        pass

    def error(self, msg):
        self.errors.append(str(msg).removeprefix("ERROR: "))


def probe_playlist(url: str) -> dict | None:
    """Lê só a lista da playlist (rápido, sem formatos). None se for vídeo único."""
    opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": False,
        "extract_flat": "in_playlist",
        "skip_download": True,
        "js_runtimes": JS_RUNTIMES,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    if info and info.get("_type") == "playlist":
        info["entries"] = [e for e in (info.get("entries") or []) if e]
        return info
    return None


class AnalyzeWorker(QThread):
    """Consulta os formatos do vídeo (ou do 1.º vídeo da playlist) sem baixar nada."""

    ready = Signal(str, object)  # título, lista de (rótulo, spec)
    failed = Signal(str)

    def __init__(self, url: str, playlist: bool = False):
        super().__init__()
        self.url = url
        self.playlist = playlist

    def run(self):
        opts = {
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "skip_download": True,
            "ignore_no_formats_error": True,
            "js_runtimes": JS_RUNTIMES,
        }
        try:
            url = self.url
            title_prefix = ""
            pl = probe_playlist(url) if self.playlist else None
            if pl:
                entries = pl["entries"]
                if not entries:
                    raise RuntimeError("A playlist está vazia ou é privada.")
                first = entries[0]
                url = first.get("webpage_url") or first.get("url") or url
                if not url.startswith("http") and first.get("id"):
                    url = f"https://www.youtube.com/watch?v={first['id']}"
                title_prefix = (
                    f"Playlist: {pl.get('title', '')} ({len(entries)} vídeos)\n"
                    "Resoluções lidas do 1.º vídeo; nos outros, se a escolhida não "
                    "existir, baixa a mais próxima abaixo dela.\n"
                )
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=False)
            self.ready.emit(
                title_prefix or info.get("title", "vídeo"),
                build_format_options(info, show_size=not pl),
            )
        except Exception as e:
            self.failed.emit(str(e))


class DownloadWorker(QThread):
    """Roda o download numa thread separada para não congelar a janela."""

    progress = Signal(int)
    status = Signal(str)
    done = Signal(str, object)  # mensagem final, lista de erros
    failed = Signal(str)

    def __init__(self, url: str, folder: str, spec: dict, playlist: bool = False):
        super().__init__()
        self.url = url
        self.folder = folder
        self.spec = copy.deepcopy(spec)
        self.playlist = playlist
        self._cancel = False
        self._is_playlist = False
        self._total = 0
        self._frac: dict[int, float] = {}  # progresso máximo por vídeo

    def cancel(self):
        self._cancel = True

    def _hook(self, d):
        if self._cancel:
            raise Cancelled()
        info = d.get("info_dict") or {}
        idx = info.get("playlist_index") or 1
        n = info.get("n_entries") or self._total or 1
        prefix = f"[{idx}/{n}] " if self._is_playlist else ""

        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            if total:
                frac = d["downloaded_bytes"] / total
                if self._is_playlist:
                    # nunca recua dentro do mesmo vídeo (vídeo e áudio são 2 downloads)
                    frac = max(frac, self._frac.get(idx, 0))
                    self._frac[idx] = frac
                    self.progress.emit(int(((idx - 1) + frac) * 100 / n))
                else:
                    self.progress.emit(int(frac * 100))
            speed = (d.get("_speed_str") or "").strip()
            eta = (d.get("_eta_str") or "").strip()
            name = info.get("title") or ""
            name = (
                f"{name[:40]}… — " if len(name) > 40 else (f"{name} — " if name else "")
            )
            self.status.emit(f"{prefix}{name}{speed}  ETA {eta}")
        elif d["status"] == "finished":
            if self._is_playlist:
                self.progress.emit(int(idx * 100 / n))
            else:
                self.progress.emit(100)
            self.status.emit(f"{prefix}Processando arquivo (ffmpeg)...")

    def run(self):
        log = ErrorLog()
        title = "vídeo"
        try:
            if self.playlist:
                self.status.emit("Lendo a playlist...")
                pl = probe_playlist(self.url)
                if pl:
                    self._is_playlist = True
                    self._total = len(pl["entries"])
                    title = pl.get("title") or "playlist"
                    if not self._total:
                        raise RuntimeError("A playlist está vazia ou é privada.")

            if self._is_playlist:
                tmpl = str(
                    Path(self.folder)
                    / "%(playlist_title)s"
                    / "%(playlist_index)03d - %(title)s [%(id)s].%(ext)s"
                )
            else:
                tmpl = str(Path(self.folder) / "%(title)s [%(id)s].%(ext)s")

            opts = {
                "outtmpl": tmpl,
                "progress_hooks": [self._hook],
                "noplaylist": not self._is_playlist,
                "quiet": True,
                "no_warnings": True,
                "js_runtimes": JS_RUNTIMES,
            }
            if self._is_playlist:
                # um vídeo privado/removido não deve parar a playlist toda
                opts["ignoreerrors"] = "only_download"
                opts["logger"] = log
            opts.update(self.spec)

            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(self.url, download=True) or {}
                if not self._is_playlist:
                    title = info.get("title", "vídeo")

            if self._is_playlist:
                ok = max(self._total - len(log.errors), 0)
                msg = f"Playlist «{title}»: {ok} de {self._total} vídeos"
            else:
                msg = title
            self.done.emit(msg, log.errors)
        except Exception as e:
            if self._cancel:
                self.failed.emit("Download cancelado.")
            else:
                self.failed.emit(str(e))


# --------------------------------------------------------------------------
# Controladores da interface (a aparência está nos arquivos .ui)
# --------------------------------------------------------------------------
class ChooseFormatDialog(QDialog):
    """Pop-up com o select dos formatos encontrados na análise."""

    def __init__(self, title: str, options, parent=None):
        super().__init__(parent)
        self.ui = Ui_ChooseFormatDialog()
        self.ui.setupUi(self)

        short = title if len(title) <= 70 else title[:67] + "..."
        self.ui.titleLabel.setText(
            f"<b>{html.escape(short)}</b><br>Escolha o formato para baixar:"
        )

        for text, spec in options:
            self.ui.combo.addItem(text, spec)

        ok = self.ui.buttonBox.button(QDialogButtonBox.StandardButton.Ok)
        cancel = self.ui.buttonBox.button(QDialogButtonBox.StandardButton.Cancel)
        ok.setText("Escolher")
        cancel.setText("Cancelar")

    def chosen(self):
        return self.ui.combo.currentText(), self.ui.combo.currentData()


def circular_pixmap(path: Path, size: int, ratio: float = 1.0) -> QPixmap | None:
    """Carrega a imagem e devolve um recorte circular nítido (suporta HiDPI)."""
    src = QPixmap(str(path))
    if src.isNull():
        return None
    px = int(size * ratio)
    src = src.scaled(
        px,
        px,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )
    out = QPixmap(px, px)
    out.fill(Qt.GlobalColor.transparent)
    painter = QPainter(out)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    clip = QPainterPath()
    clip.addEllipse(0, 0, px, px)
    painter.setClipPath(clip)
    painter.drawPixmap(0, 0, src)
    painter.end()
    out.setDevicePixelRatio(ratio)
    return out


class AboutAppDialog(QDialog):
    """Janela 'Sobre o app'. Textos e ícone vêm dos recursos do projeto."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_AboutAppDialog()
        self.ui.setupUi(self)
        self.ui.versionLabel.setText(f"Versão {APP_VERSION}  •  yt-dlp {YTDLP_VERSION}")
        self.ui.buttonBox.button(QDialogButtonBox.StandardButton.Close).setText(
            "Fechar"
        )
        icon = QPixmap(str(APP_ICON_PATH))
        if not icon.isNull():
            ratio = self.devicePixelRatioF()
            size = 96
            icon = icon.scaled(
                int(size * ratio),
                int(size * ratio),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            icon.setDevicePixelRatio(ratio)
            self.ui.iconLabel.setPixmap(icon)
            self.ui.iconLabel.setFixedSize(size, size)
            self.ui.verticalLayout.setAlignment(
                self.ui.iconLabel, Qt.AlignmentFlag.AlignHCenter
            )
            self.setWindowIcon(QIcon(str(APP_ICON_PATH)))
        else:
            self.ui.iconLabel.hide()
        for lbl in (
            self.ui.titleLabel,
            self.ui.versionLabel,
            self.ui.descriptionLabel,
            self.ui.techLabel,
            self.ui.noticeLabel,
        ):
            lbl.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
            lbl.setWordWrap(True)
        self.ui.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ui.versionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resize(480, 460)


class AboutMeDialog(QDialog):
    """Janela 'Sobre mim'. Textos e links estão no .ui; aqui só a foto."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_AboutMeDialog()
        self.ui.setupUi(self)

        photo = circular_pixmap(PHOTO_PATH, 150, self.devicePixelRatioF())
        if photo:
            self.ui.photoLabel.setPixmap(photo)
            self.ui.photoLabel.setFixedSize(150, 150)
            self.ui.photoLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
            # centraliza a foto no layout
            self.ui.verticalLayout.setAlignment(
                self.ui.photoLabel, Qt.AlignmentFlag.AlignHCenter
            )
        else:
            self.ui.photoLabel.hide()  # sem a imagem, a janela continua válida

        self.ui.buttonBox.button(QDialogButtonBox.StandardButton.Close).setText(
            "Fechar"
        )
        for lbl in (self.ui.nameLabel, self.ui.rolesLabel, self.ui.linksLabel):
            lbl.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
            lbl.setWordWrap(True)
        self.ui.nameLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.adjustSize()
        self.resize(max(self.width(), 520), self.sizeHint().height())
        self.setMinimumWidth(420)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.worker: DownloadWorker | None = None
        self.analyzer: AnalyzeWorker | None = None
        self.chosen: tuple[str, dict] | None = None  # (rótulo, spec)
        self._busy = False
        self._can_cancel = True

        # Valores iniciais que dependem de dados em tempo de execução
        self.ui.folderInput.setText(str(Path.home() / "Downloads"))
        self.ui.modeBox.addItems(list(PRESETS) + [DYNAMIC])

        # Sinais dos widgets
        self.ui.urlInput.textChanged.connect(self.on_url_changed)
        self.ui.playlistCheck.toggled.connect(self.on_url_changed)
        self.ui.folderBtn.clicked.connect(self.choose_folder)
        self.ui.modeBox.currentTextChanged.connect(self.refresh_ui)
        self.ui.downloadBtn.clicked.connect(self.on_main_button)
        self.ui.reanalyzeBtn.clicked.connect(self.start_analysis)
        self.ui.cancelBtn.clicked.connect(self.cancel_download)

        # Sinais do menu
        self.ui.actionChooseFolder.triggered.connect(self.choose_folder)
        self.ui.actionOpenFolder.triggered.connect(self.open_folder)
        self.ui.actionQuit.triggered.connect(self.close)
        self.ui.actionPasteUrl.triggered.connect(self.paste_url)
        self.ui.actionClearUrl.triggered.connect(self.ui.urlInput.clear)
        self.ui.actionStart.triggered.connect(self.on_main_button)
        self.ui.actionReanalyze.triggered.connect(self.start_analysis)
        self.ui.actionCancel.triggered.connect(self.cancel_download)
        self.ui.actionAboutApp.triggered.connect(self.show_about_app)
        self.ui.actionAboutMe.triggered.connect(self.show_about_me)
        self.ui.actionAboutQt.triggered.connect(QApplication.aboutQt)

        self.set_busy(False)
        self.refresh_ui()

    # ---- menu ----------------------------------------------------------
    def open_folder(self):
        folder = self.ui.folderInput.text().strip()
        if Path(folder).is_dir():
            QDesktopServices.openUrl(QUrl.fromLocalFile(folder))
        else:
            QMessageBox.warning(self, "Pasta inválida", "A pasta não existe.")

    def paste_url(self):
        self.ui.urlInput.setText(QApplication.clipboard().text().strip())

    def show_about_app(self):
        AboutAppDialog(self).exec()

    def show_about_me(self):
        AboutMeDialog(self).exec()

    # ---- estado da interface ------------------------------------------
    def is_dynamic(self) -> bool:
        return self.ui.modeBox.currentText() == DYNAMIC

    def refresh_ui(self, *_):
        dynamic = self.is_dynamic()
        waiting = dynamic and self.chosen is None
        self.ui.downloadBtn.setText("Analisar" if waiting else "Baixar")
        self.ui.reanalyzeBtn.setVisible(dynamic and self.chosen is not None)

        if waiting:
            self.ui.statusLabel.setText(
                "Clique em Analisar para ver os formatos disponíveis."
            )
        elif dynamic:
            self.ui.statusLabel.setText(f"Formato escolhido: {self.chosen[0]}")
        else:
            self.ui.statusLabel.setText("Pronto.")

    def on_url_changed(self, *_):
        # Link de playlist pura: marca a opção sozinho (o utilizador pode desmarcar).
        url = self.ui.urlInput.text()
        if (
            "/playlist" in url
            and "list=" in url
            and not self.ui.playlistCheck.isChecked()
        ):
            self.ui.playlistCheck.blockSignals(True)
            self.ui.playlistCheck.setChecked(True)
            self.ui.playlistCheck.blockSignals(False)
        # A escolha pertence ao que foi analisado: outra URL/modo exige nova análise.
        self.chosen = None
        self.refresh_ui()

    def set_busy(self, busy: bool, can_cancel: bool = True):
        self.ui.downloadBtn.setEnabled(not busy)
        self.ui.reanalyzeBtn.setEnabled(not busy)
        self.ui.cancelBtn.setEnabled(busy and can_cancel)
        self.ui.urlInput.setEnabled(not busy)
        self.ui.playlistCheck.setEnabled(not busy)
        self.ui.modeBox.setEnabled(not busy)
        self.ui.folderBtn.setEnabled(not busy)
        # ações do menu acompanham os botões
        self.ui.actionStart.setEnabled(not busy)
        self.ui.actionReanalyze.setEnabled(not busy)
        self.ui.actionCancel.setEnabled(busy and can_cancel)
        self.ui.actionPasteUrl.setEnabled(not busy)
        self.ui.actionClearUrl.setEnabled(not busy)
        self.ui.actionChooseFolder.setEnabled(not busy)

    def choose_folder(self):
        folder = QFileDialog.getExistingDirectory(
            self, "Escolher pasta", self.ui.folderInput.text()
        )
        if folder:
            self.ui.folderInput.setText(folder)

    def valid_url(self) -> str | None:
        url = self.ui.urlInput.text().strip()
        if not url.startswith(("http://", "https://")):
            QMessageBox.warning(self, "URL inválida", "Cole uma URL válida.")
            return None
        return url

    # ---- botão principal: Analisar ou Baixar -----------------------------
    def on_main_button(self):
        if self.is_dynamic() and self.chosen is None:
            self.start_analysis()
        else:
            self.start_download()

    # ---- análise -----------------------------------------------------------
    def start_analysis(self):
        url = self.valid_url()
        if not url:
            return
        self.chosen = None
        self.set_busy(True, can_cancel=False)
        self.ui.bar.setRange(0, 0)  # barra indeterminada
        self.ui.statusLabel.setText("Analisando formatos...")

        self.analyzer = AnalyzeWorker(url, self.ui.playlistCheck.isChecked())
        self.analyzer.ready.connect(self.on_analyzed)
        self.analyzer.failed.connect(self.on_analyze_failed)
        self.analyzer.start()

    def on_analyzed(self, title: str, options):
        self.ui.bar.setRange(0, 100)
        self.ui.bar.setValue(0)
        self.set_busy(False)

        dialog = ChooseFormatDialog(title, options, self)
        if dialog.exec():
            self.chosen = dialog.chosen()
        self.refresh_ui()

    def on_analyze_failed(self, msg: str):
        self.ui.bar.setRange(0, 100)
        self.ui.bar.setValue(0)
        self.set_busy(False)
        self.refresh_ui()
        QMessageBox.critical(self, "Erro ao analisar", msg)

    # ---- download ----------------------------------------------------------
    def start_download(self):
        url = self.valid_url()
        if not url:
            return
        folder = self.ui.folderInput.text().strip()
        if not Path(folder).is_dir():
            QMessageBox.warning(self, "Pasta inválida", "A pasta não existe.")
            return

        if self.is_dynamic():
            spec = self.chosen[1]
        else:
            spec = PRESETS[self.ui.modeBox.currentText()]

        self.ui.bar.setValue(0)
        self.ui.statusLabel.setText("Iniciando...")
        self.set_busy(True)

        self.worker = DownloadWorker(
            url, folder, spec, self.ui.playlistCheck.isChecked()
        )
        self.worker.progress.connect(self.ui.bar.setValue)
        self.worker.status.connect(self.ui.statusLabel.setText)
        self.worker.done.connect(self.on_done)
        self.worker.failed.connect(self.on_failed)
        self.worker.start()

    def cancel_download(self):
        if self.worker:
            self.worker.cancel()
            self.ui.statusLabel.setText("Cancelando...")

    def on_done(self, title: str, errors):
        self.set_busy(False)
        self.ui.reanalyzeBtn.setVisible(self.is_dynamic() and self.chosen is not None)
        self.ui.statusLabel.setText(f"Concluído: {title}")
        if errors:
            shown = "\n\n".join(e[:200] for e in errors[:5])
            more = f"\n\n... e mais {len(errors) - 5}." if len(errors) > 5 else ""
            QMessageBox.warning(
                self,
                "Alguns vídeos falharam",
                f"{len(errors)} vídeo(s) não foram baixados:\n\n{shown}{more}",
            )

    def on_failed(self, msg: str):
        self.set_busy(False)
        self.ui.bar.setValue(0)
        self.ui.statusLabel.setText("Falhou.")
        QMessageBox.critical(self, "Erro", msg)

    def closeEvent(self, event):
        # evita fechar a janela com threads ainda rodando
        if self.worker and self.worker.isRunning():
            self.worker.cancel()
            self.worker.wait(5000)
        if self.analyzer and self.analyzer.isRunning():
            self.analyzer.wait(5000)
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
