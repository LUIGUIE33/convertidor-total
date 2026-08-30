# Convertidor Total

Aplicación de escritorio (Python + Tkinter) para convertir archivos de **audio/video e imágenes** y **comprimir imágenes** en lote, con una interfaz gráfica sencilla en español.

## Funcionalidades

- **🎵 Audio/Video**: Convierte archivos de audio y video a MP3, WAV, AAC, FLAC, M4A, OGG, AVI, MOV y WMV, con selección de bitrate (128 a 320 kbps). Usa FFmpeg.
- **🖼️ Imágenes**: Convierte imágenes por lotes de una carpeta a JPG, PNG, WEBP o BMP.
- **📦 Comprimir**: Comprime todas las imágenes de una carpeta (calidad 50–90%) y guarda el resultado en `comprimidas_optimizadas`, mostrando el porcentaje de reducción de tamaño.

## Requisitos

- Python 3.8+
- Bibliotecas: `Pillow`
- **FFmpeg** (solo para convertir audio/video), disponible en su sistema o carpeta incluida en el PATH.

## Uso desde código

```
pip install Pillow
python convertidor_total.py
```

## Ejecutable

`Convertidor Total.exe` es una versión compilada (PyInstaller) que no requiere Python instalado.

> Nota: En Windows 11 con Smart App Control activo, el .exe debe estar firmado con un certificado digital para abrirse. En otras versiones de Windows se abre directamente.