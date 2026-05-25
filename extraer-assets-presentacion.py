#!/usr/bin/env python3
"""
Prepara plantilla.pdf (vectorial, nítida) sin cliente ni fecha de ejemplo.
Genera config.js con posiciones para pdf-lib.
"""
import base64
from pathlib import Path

try:
    import fitz
except ImportError:
    raise SystemExit("Instale PyMuPDF: pip install pymupdf")

DIR = Path(__file__).resolve().parent
PDF_DEFAULT = Path(r"C:\Users\User\Downloads\CARTA_DE_PRESENTACION 4 pag-1.pdf")
PDF = PDF_DEFAULT if PDF_DEFAULT.is_file() else DIR / "CARTA_DE_PRESENTACION 4 pag-1.pdf"
OUT_PDF = DIR / "plantilla.pdf"
OUT_JS = DIR / "config.js"
OUT_EMBED = DIR / "plantilla-embed.js"

# Rectángulos de redacción (puntos PDF, origen arriba-izquierda)
# Hospital 2 de Mayo: línea completa ancha para nombres largos
CLIENTE_RECT = fitz.Rect(52, 285, 560, 312)
# Lima, Mayo del 2026
FECHA_RECT = fitz.Rect(392, 252, 548, 278)


def find_line_rect(page: fitz.Page, needle: str) -> fitz.Rect | None:
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if needle in txt:
                return fitz.Rect(l["bbox"])
    return None


def main():
    if not PDF.is_file():
        raise SystemExit(f"No se encontró el PDF:\n  {PDF}")

    doc = fitz.open(PDF)
    if len(doc) < 4:
        raise SystemExit("Se esperan 4 páginas en el PDF.")

    p1 = doc[0]
    cliente_bb = find_line_rect(p1, "Hospital 2 de Mayo") or CLIENTE_RECT
    fecha_bb = find_line_rect(p1, "Lima, Mayo del 2026") or FECHA_RECT

    # Redactar solo el ejemplo (no tocar "Hospital de Ventanilla" del cuerpo)
    r_cliente = fitz.Rect(
        min(CLIENTE_RECT.x0, cliente_bb.x0 - 4),
        min(CLIENTE_RECT.y0, cliente_bb.y0 - 3),
        max(CLIENTE_RECT.x1, cliente_bb.x1 + 200),
        max(CLIENTE_RECT.y1, cliente_bb.y1 + 3),
    )
    r_fecha = fitz.Rect(
        min(FECHA_RECT.x0, fecha_bb.x0 - 4),
        min(FECHA_RECT.y0, fecha_bb.y0 - 3),
        max(FECHA_RECT.x1, fecha_bb.x1 + 4),
        max(FECHA_RECT.y1, fecha_bb.y1 + 3),
    )

    p1.add_redact_annot(r_cliente, fill=(1, 1, 1))
    p1.add_redact_annot(r_fecha, fill=(1, 1, 1))
    p1.apply_redactions()

    # guardar sin clean=True: algunos PDF evitan errores xref al redactar
    doc.save(OUT_PDF, garbage=4, deflate=True)
    ph1 = p1.rect.height
    pw1 = p1.rect.width
    doc.close()

    lines = [
        "// Generado por extraer-assets-presentacion.py — no editar a mano",
        f"// Fuente: {PDF.name}",
        f"var PLANTILLA_PDF = 'plantilla.pdf';",
        f"var PAGE1_W_PT = {pw1};",
        f"var PAGE1_H_PT = {ph1};",
        f"var CLIENTE_X_PT = {cliente_bb.x0};",
        f"var CLIENTE_BASELINE_TOP_PT = {cliente_bb.y1};",
        f"var CLIENTE_SIZE_PT = 14;",
        f"var FECHA_RIGHT_PT = {fecha_bb.x1};",
        f"var FECHA_BASELINE_TOP_PT = {fecha_bb.y1};",
        f"var FECHA_SIZE_PT = 13.2;",
    ]
    OUT_JS.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Para abrir index.html con doble clic (file://) sin servidor
    b64 = base64.b64encode(OUT_PDF.read_bytes()).decode("ascii")
    OUT_EMBED.write_text(
        "// Generado por extraer-assets-presentacion.py — plantilla embebida\n"
        "var PLANTILLA_B64 = '" + b64 + "';\n",
        encoding="utf-8",
    )

    mb = OUT_PDF.stat().st_size / (1024 * 1024)
    emb_mb = OUT_EMBED.stat().st_size / (1024 * 1024)
    print("OK:", OUT_PDF, f"({mb:.1f} MB)")
    print("OK:", OUT_JS)
    print("OK:", OUT_EMBED, f"({emb_mb:.1f} MB) — para abrir index.html directo")
    if mb > 15:
        print("Nota: plantilla.pdf es grande (imágenes del catálogo). Sigue siendo vectorial y nítida.")


if __name__ == "__main__":
    main()
