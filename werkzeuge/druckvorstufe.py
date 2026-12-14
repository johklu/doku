"""Druckvorstufe: PDF mit 3 mm Beschnitt (Überfüller) und Schnittmarken versehen.

Aufruf:
  python3 werkzeuge/druckvorstufe.py kern     ausgabe/buch.pdf          ziel.pdf
  python3 werkzeuge/druckvorstufe.py umschlag umschlag_komplett.pdf ziel.pdf --ruecken 6.1

kern:     Seiten liegen im Endformat (ohne Beschnitt) vor; der Beschnitt wird weiß ergänzt.
umschlag: die Seite enthält schon 3 mm Beschnitt rundum; zusätzlich Falzmarken am Rücken.
"""
import argparse
import io

from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import RectangleObject
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

BESCHNITT = 3 * mm
RAND = 10 * mm            # Platz für die Marken außerhalb des Beschnitts
MARKE = 6 * mm            # Länge der Schnittmarken


def marken(breite, hoehe, endb, endh, falz_x=()):
    """Einseitiges PDF (Größe breite × hoehe pt) mit Schnitt- und Falzmarken."""
    puffer = io.BytesIO()
    c = canvas.Canvas(puffer, pagesize=(breite, hoehe))
    c.setLineWidth(0.25)
    c.setStrokeColorRGB(0, 0, 0)
    x0, y0 = RAND + BESCHNITT, RAND + BESCHNITT          # linke untere Ecke des Endformats
    x1, y1 = x0 + endb, y0 + endh
    a = BESCHNITT                                        # Marken beginnen außerhalb des Beschnitts
    for x in (x0, x1):
        for y, richtung in ((y0, -1), (y1, 1)):
            c.line(x, y + richtung * a, x, y + richtung * (a + MARKE))      # senkrecht
    for y in (y0, y1):
        for x, richtung in ((x0, -1), (x1, 1)):
            c.line(x + richtung * a, y, x + richtung * (a + MARKE), y)      # waagrecht
    c.setDash(2, 1.5)
    for fx in falz_x:                                    # Falzmarken (gestrichelt) am Rücken
        c.line(x0 + fx, y0 - a, x0 + fx, y0 - a - MARKE)
        c.line(x0 + fx, y1 + a, x0 + fx, y1 + a + MARKE)
    c.showPage()
    c.save()
    puffer.seek(0)
    return PdfReader(puffer).pages[0]


def bearbeite(art, quelle, ziel, ruecken=0.0):
    r = PdfReader(quelle)
    w = PdfWriter()
    for seite in r.pages:
        pb, ph = float(seite.mediabox.width), float(seite.mediabox.height)
        if art == "kern":
            endb, endh, versatz = pb, ph, RAND + BESCHNITT
            falz = ()
        else:
            endb, endh, versatz = pb - 2 * BESCHNITT, ph - 2 * BESCHNITT, RAND
            haelfte = (endb - ruecken * mm) / 2
            falz = (haelfte, haelfte + ruecken * mm)
        breite, hoehe = endb + 2 * (BESCHNITT + RAND), endh + 2 * (BESCHNITT + RAND)
        neu = w.add_blank_page(breite, hoehe)
        neu.merge_transformed_page(seite, Transformation().translate(versatz, versatz))
        neu.merge_page(marken(breite, hoehe, endb, endh, falz))
        trim = (RAND + BESCHNITT, RAND + BESCHNITT, RAND + BESCHNITT + endb, RAND + BESCHNITT + endh)
        neu.trimbox = RectangleObject(trim)
        neu.bleedbox = RectangleObject((trim[0] - BESCHNITT, trim[1] - BESCHNITT,
                                        trim[2] + BESCHNITT, trim[3] + BESCHNITT))
    for seite in w.pages:
        seite.compress_content_streams()
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    with open(ziel, "wb") as f:
        w.write(f)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("art", choices=["kern", "umschlag"])
    ap.add_argument("quelle")
    ap.add_argument("ziel")
    ap.add_argument("--ruecken", type=float, default=0.0, help="Rückenbreite in mm (nur umschlag)")
    a = ap.parse_args()
    bearbeite(a.art, a.quelle, a.ziel, a.ruecken)
    print("Fertig:", a.ziel)
