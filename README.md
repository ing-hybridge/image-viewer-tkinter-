# Tkinter Image Viewer (Responsive + Effects)

Un visor de imágenes en **Tkinter** con:
- Abrir carpeta y recorrer imágenes (PNG, JPG, JPEG, GIF, BMP, WEBP)
- Siguiente / Anterior
- Zoom + / Zoom - / Reset
- Rotar izquierda/derecha
- Ajuste a ventana (fit)
- Efectos básicos: Ninguno, Blanco y Negro, Sepia, Invertir
- Atajos de teclado (← →, + -, R, L, F, O)
- Layout responsive con `grid`

## Requisitos
- Python 3.8+
- Pillow (PIL)

Instalación:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Ejecutar
```bash
python main.py
```

## Estructura
```
image_viewer/
├─ main.py
├─ requirements.txt
├─ README.md
└─ viewer/
   ├─ __init__.py
   ├─ app.py
   ├─ ui.py
   ├─ image_loader.py
   └─ effects.py
```