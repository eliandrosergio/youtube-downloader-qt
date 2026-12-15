# YouTube Downloader Qt

Aplicativo desktop simples para baixar vídeos e playlists do YouTube, feito com Python, PySide6 (Qt) e [yt-dlp](https://github.com/yt-dlp/yt-dlp), com escolha de formatos/qualidade e extração de áudio (MP3/M4A).

## Recursos

- Download de vídeo único ou **playlist inteira** (opção dedicada)
- Presets de qualidade (Melhor, 4K/2160p, 1440p, 1080p, 720p, 480p, 360p, 240p)
- Extração de áudio em **MP3** (convertido) ou **M4A** (original)
- Modo **"Escolher ao analisar"**: consulta os formatos reais do vídeo/playlist e deixa você escolher (com tamanho aproximado)
- Barra de progresso, status em tempo real e cancelamento do download
- Escolha da pasta de destino (padrão: `~/Downloads`)
- Interface em português

## Requisitos

- Python 3.10+
- [ffmpeg](https://ffmpeg.org/) instalado e disponível no `PATH` (necessário para mesclar áudio/vídeo e converter para MP3)
- Um runtime JavaScript (recomendado pelo yt-dlp para o YouTube): [Deno](https://deno.com/) ou [Node.js](https://nodejs.org/)

### Dependências Python

```bash
pip install PySide6 yt-dlp
```

## Como executar

Na raiz do projeto:

```bash
python yt_downloader.py
```

## Como usar

1. Cole a URL do vídeo ou da playlist.
2. (Opcional) Marque **"Baixar a playlist inteira"** se o link for de uma playlist.
3. Escolha a pasta de destino.
4. Selecione um formato fixo **ou** escolha **"Escolher ao analisar"** para ver os formatos disponíveis.
5. Clique em **Baixar** (ou **Analisar**, no modo dinâmico).

Os arquivos são salvos com o nome do vídeo e o ID. Em playlists, é criada uma subpasta com o nome da playlist e os arquivos são numerados.

## Estrutura do projeto

```
yt_downloader.py      # Ponto de entrada (lógica e controle)
assets/               # Recursos (imagens)
designer/             # Arquivos .ui (Qt Designer)
src/                  # Código de UI gerado a partir dos .ui
```

Para regenerar a UI após editar os arquivos `.ui`:

```bash
pyside6-uic designer/main_window.ui -o src/ui_main_window.py
pyside6-uic designer/choose_format_dialog.ui -o src/ui_choose_format_dialog.py
pyside6-uic designer/about_app_dialog.ui -o src/ui_about_app_dialog.py
pyside6-uic designer/about_me_dialog.ui -o src/ui_about_me_dialog.py
```

## Observações

- O tamanho exibido na análise é aproximado e, no caso de playlists, é calculado com base no primeiro vídeo.
- Use apenas para conteúdo que você tem o direito de baixar e respeite os termos de uso do YouTube.

## Licença

Este projeto está licenciado sob a licença [MIT](LICENSE).

## Autor

**Eliandro Sérgio** — [GitHub](https://github.com/eliandrosergio/akcit-minicurso-introducao-ao-python) | [Portfólio](https://eliandro.ngolabyte.ao) | [eliandrosergio42@gmail.com](mailto:eliandrosergio42@gmail.com)
