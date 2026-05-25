# Cartas de presentación – Gráfica Silvestre

Generador web para la **carta de presentación de 4 páginas** en PDF **vectorial** (misma nitidez que el archivo original).

## Uso local

Abra la carpeta con un servidor local (necesario para cargar `plantilla.pdf`):

```bash
cd "carta de presentacion"
python -m http.server 8080
```

Luego en el navegador: `http://localhost:8080`

1. Escriba el **nombre del cliente**.
2. La **fecha** se completa sola (`Lima, Mayo del 2026`, hora Perú).
3. Pulse **Generar PDF (4 páginas)**.

> En GitHub Pages funciona directo. Si abre `index.html` con doble clic (`file://`), el navegador no cargará la plantilla.

## Primera vez: preparar plantilla

PDF en Descargas: `CARTA_DE_PRESENTACION 4 pag-1.pdf`

```bash
pip install pymupdf
python extraer-assets-presentacion.py
```

Crea:

- **`plantilla.pdf`** — sus 4 páginas sin el cliente ni la fecha de ejemplo (Hospital 2 de Mayo, etc.)
- **`config.js`** — posiciones del texto nuevo

## Publicar en GitHub Pages

Suba: `index.html`, `config.js`, `plantilla.pdf`, `extraer-assets-presentacion.py`, `LEEME.txt`

> `plantilla.pdf` pesa unos MB (fotos del catálogo en alta calidad). GitHub lo acepta; la descarga es una sola vez por sesión.

## Archivos

| Archivo | Descripción |
|---------|-------------|
| `index.html` | Formulario + generador (pdf-lib) |
| `plantilla.pdf` | Plantilla vectorial (generada por el script) |
| `config.js` | Coordenadas del cliente y la fecha |
| `extraer-assets-presentacion.py` | Regenera plantilla desde su PDF |
