@echo off
cd /d "%~dp0"
echo Preparando plantilla desde Descargas...
python extraer-assets-presentacion.py
if errorlevel 1 (
  echo.
  echo ERROR. Instale PyMuPDF: pip install pymupdf
  pause
  exit /b 1
)
echo.
echo Listo. Abra index.html en el navegador.
pause
