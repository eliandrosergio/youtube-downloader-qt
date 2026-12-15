# assets

Recursos estáticos usados pelo aplicativo.

- `eliandro.jpg` — foto exibida na janela **"Sobre mim"** (opcional; se ausente, a janela funciona normalmente).
- `icons/` — pasta com o ícone do aplicativo: `icon.png` é exibido na janela **"Sobre o app"** e usado como ícone da janela; `icon-16.png` a `icon-2048p.png` são versões do mesmo ícone em outros tamanhos. Também é opcional: sem o arquivo, a janela funciona normalmente.

Os caminhos são resolvidos por `yt_downloader.py` a partir da raiz do projeto: `assets/eliandro.jpg` e `assets/icons/icon.png`.
