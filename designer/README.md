# designer

Arquivos de interface do Qt Designer (`.ui`). Eles definem o layout das janelas/diálogos e são a "fonte" visual da UI.

Arquivos:
- `main_window.ui` — janela principal
- `choose_format_dialog.ui` — diálogo de escolha de formato
- `about_app_dialog.ui` — diálogo "Sobre o app"
- `about_me_dialog.ui` — diálogo "Sobre mim"

Após editar um `.ui`, regenere o `.py` correspondente em `src/`:

```bash
pyside6-uic designer/main_window.ui -o src/ui_main_window.py
pyside6-uic designer/choose_format_dialog.ui -o src/ui_choose_format_dialog.py
pyside6-uic designer/about_app_dialog.ui -o src/ui_about_app_dialog.py
pyside6-uic designer/about_me_dialog.ui -o src/ui_about_me_dialog.py
```
