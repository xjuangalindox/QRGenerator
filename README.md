# QR Generator

Aplicación de escritorio desarrollada en Python y Tkinter para generar códigos QR personalizados.

## Características

- Generación de QR a partir de URL.
- Personalización de colores:
  - Fondo
  - Borde
  - Centro
- Inserción de logo PNG en el centro.
- Vista previa en tiempo real.
- Exportación a PNG.

## Tecnologías

- Python 3
- Tkinter
- qrcode
- Pillow

## Instalación
Instalador
```bash
pip install pyinstaller
```

QR Generator
```bash
pyinstaller --onefile --windowed --icon=assets/codigo-qr.ico --name=QRGenerator main.py
```

Eliminar archivos por generación de .exe
```bash
rm -rf build
rm -rf dist
rm -f main.spec
```