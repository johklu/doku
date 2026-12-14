"""Umschlag „Leahs Udoku“: drei Entwürfe für die Vorderseite (A4 mit 3 mm Beschnitt).

Aufruf:  python3 umschlag/entwuerfe.py      -> umschlag/entwurf_a.html, _b.html, _c.html
Die Bilder (Symbole, Portraits, „Opfer“) kommen aus demselben Code wie im Buch.
"""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL))
from krimi.druck import _font_faces, objekt_svg  # noqa: E402
from krimi.katalog import KATALOG  # noqa: E402
from krimi.portraets import lade_bibliothek, portraet_svg  # noqa: E402

TITEL = "Leahs Udoku"
UNTERTITEL = "27 Kriminalfälle zum Mitknobeln"
TINTE = "#231d17"
ROT = "#b3261e"
BIB = lade_bibliothek()

GRUND_CSS = """
@page { size: 216mm 303mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.umschlag { width: 216mm; height: 303mm; position: relative; overflow: hidden; }
.portraet .l { stroke: #231d17; stroke-width: 1.8; stroke-linejoin: round; stroke-linecap: round; }
.portraet .brille rect, .portraet .brille path { stroke: #1d1d1d; stroke-width: 1.8; }
.obj path, .obj rect, .obj circle { fill: none; stroke: #231d17; stroke-width: 5;
  stroke-linejoin: round; stroke-linecap: round; }
.obj .f { fill: #ffffff; fill-opacity: .85; }
.obj .k { fill: #231d17; fill-opacity: .85; }
.obj .w { stroke: #f4efe6; stroke-width: 4; fill: none; }
.obj .n { stroke-width: 2.4; stroke-opacity: .8; }
"""


def laenderstempel(text: str, kurz: str, form: str, farbe: str, uid: str) -> str:
    """Ein Einreisestempel als SVG (mm-Einheiten): rund, oval oder eckig."""
    schrift = 'font-family="Special Elite" text-anchor="middle"'
    if form == "rund":
        return (f'<svg viewBox="0 0 40 40" width="34mm" height="34mm"><g fill="none" stroke="{farbe}">'
                f'<circle cx="20" cy="20" r="18.5" stroke-width="1.3"/><circle cx="20" cy="20" r="12" stroke-width=".7"/></g>'
                f'<defs><path id="{uid}" d="M5.5 20A14.5 14.5 0 1 1 34.5 20A14.5 14.5 0 1 1 5.5 20"/></defs>'
                f'<text {schrift} font-size="4.6" fill="{farbe}" letter-spacing=".6">'
                f'<textPath href="#{uid}" startOffset="25%">{text}</textPath></text>'
                f'<text x="20" y="18.4" {schrift} font-size="7.5" fill="{farbe}">{kurz}</text>'
                f'<text x="20" y="25" {schrift} font-size="3.4" fill="{farbe}">20.12.2026</text></svg>')
    if form == "oval":
        return (f'<svg viewBox="0 0 52 32" width="46mm" height="28mm"><g fill="none" stroke="{farbe}">'
                f'<ellipse cx="26" cy="16" rx="24.5" ry="14.5" stroke-width="1.3"/>'
                f'<ellipse cx="26" cy="16" rx="21" ry="11" stroke-width=".6"/></g>'
                f'<text x="26" y="14.2" {schrift} font-size="5.4" fill="{farbe}" letter-spacing=".4">{text}</text>'
                f'<text x="26" y="21.6" {schrift} font-size="4.4" fill="{farbe}">{kurz} · 20.12.2026</text></svg>')
    return (f'<svg viewBox="0 0 54 26" width="48mm" height="23mm"><g fill="none" stroke="{farbe}">'
            f'<rect x=".8" y=".8" width="52.4" height="24.4" rx="2.5" stroke-width="1.3"/>'
            f'<path d="M4 9.5H50M4 18.5H50" stroke-width=".6"/></g>'
            f'<text x="27" y="7.6" {schrift} font-size="4.4" fill="{farbe}">{kurz}</text>'
            f'<text x="27" y="16.2" {schrift} font-size="6" fill="{farbe}" letter-spacing=".5">{text}</text>'
            f'<text x="27" y="23.4" {schrift} font-size="3.6" fill="{farbe}">20.12.2026</text></svg>')


def packpapier_streifen() -> str:
    """Feine senkrechte Streifen des Aktendeckels als deckende SVG-Rechtecke (druckfest)."""
    rechtecke = "".join(f'<rect x="{x * 1.852:.3f}" width=".529" height="303"/>' for x in range(117))
    return (f'<svg class="streifen" viewBox="0 0 216 303" preserveAspectRatio="none">'
            f'<g fill="#d3b375">{rechtecke}</g></svg>')


def seite(name: str, css: str, inhalt: str) -> Path:
    html = (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{TITEL}</title>'
            f"<style>{_font_faces()}{GRUND_CSS}{css}</style></head>"
            f'<body><div class="umschlag">{inhalt}</div></body></html>')
    pfad = WURZEL / "umschlag" / f"{name}.html"
    pfad.write_text(html, encoding="utf-8")
    return pfad


def opfer(bild: str, uid: str, hg: str = "#f6efe2") -> str:
    return portraet_svg({"bild": bild}, bild, uid, hg, TINTE, opfer=True)


def person(name: str, uid: str, hg: str, **extra) -> str:
    a = dict(BIB.get(name, {}))
    a.update(extra)
    return portraet_svg(a, name, uid, hg, TINTE)


# ---------------------------------------------------------------------------
# A: Ermittlungsakte
# ---------------------------------------------------------------------------

# Einreisestempel: (Land, Kürzel, Form, Farbe, links mm, oben mm, Drehung)
LAENDER = [("DEUTSCHLAND", "D", "rund", "#2b4a8f", 52, 236, -14),
           ("ITALIA", "I", "eckig", "#2f6b45", 146, 266, 7),
           ("CRNA GORA", "MNE", "oval", "#6b3f8c", 160, 232, -9),
           ("ÖSTERREICH", "A", "rund", "#7a4a1e", 112, 3, 12),
           ("SCHWEIZ", "CH", "eckig", "#1f6f7a", 4, 172, 9)]


def entwurf_a() -> Path:
    # (Bild, Name, links mm, oben mm, Drehung, Breite mm)
    fotos = [("hopptimist", "Hopptimist", 14, 114, -6, 46), ("oachkatzl", "Oachkatzl", 156, 112, 5, 46),
             ("oliven", "Oliven", 8, 194, 4, 46), ("schaf", "Ovca", 162, 190, -4, 46),
             ("opferkerze", "Opferkerze", 86, 228, -3, 46)]
    leah = (78, 128, 2, 60)

    def polaroid(svg, name, x, y, w, breite, klasse=""):
        balken = round(8 + len(name) * 2.6, 1)
        return (f'<div class="polaroid {klasse}" style="left:{x}mm;top:{y}mm;width:{breite}mm;'
                f'transform:rotate({w}deg)"><div class="bild">{svg}</div>'
                f'<div class="unter"><span class="balken" style="width:{balken}mm"></span></div>'
                f'<div class="pin" style="left:{breite / 2 - 3}mm"></div></div>')

    teile = [polaroid(opfer(bild, f"a{i}", "#efe6d6"), name, x, y, w, br)
             for i, (bild, name, x, y, w, br) in enumerate(fotos)]
    lx, ly, lw, lb = leah
    teile.append(polaroid(person("Leah", "aL", "#efe6d6", oberteil="pullover", oberteil_farbe="#2f5d9e"),
                          "Leah", lx, ly, lw, lb, "leah")
                 + f'<div class="pin" style="left:{lx + lb / 2 - 3}mm;top:{ly + 63.5}mm"></div>')
    # roter Faden: von Leah zu allen Opfern (zur unteren Kerze vom unteren Pin aus)
    oben = (lx + lb / 2, ly + 0.5)
    unten = (lx + lb / 2, ly + 66.5)
    faeden = []
    for i, (_, _, x, y, _, br) in enumerate(fotos):
        start = unten if i == 4 else oben
        faeden.append(f'<line x1="{start[0]}" y1="{start[1]}" x2="{x + br / 2}" y2="{y + 0.5}"/>')
    css = """
.umschlag { background: #d8b878; font-family: "Crimson Pro", serif; color: #231d17; }
.streifen { position: absolute; inset: 0; width: 216mm; height: 303mm; }
.reiter { position: absolute; left: 22mm; top: -6mm; width: 74mm; height: 22mm; background: #ceac6a;
  border-radius: 0 0 4mm 4mm; box-shadow: 0 .6mm 0 rgba(0,0,0,.12); }
.reiter span { position: absolute; left: 8mm; bottom: 4.5mm; font: 12pt "Special Elite";
  letter-spacing: .14em; }
.schild { position: absolute; left: 22mm; right: 22mm; top: 30mm; background: #fbf7ee;
  border: .5mm solid #231d17; padding: 7mm 9mm 6mm; box-shadow: 1.2mm 1.2mm 0 rgba(35,29,23,.25); }
.schild .klein { font: 11pt "Special Elite"; letter-spacing: .3em; color: #b3261e; }
.schild h1 { font: 400 44pt/1.02 "Special Elite"; margin: 2mm 0 3mm; letter-spacing: .01em; }
.schild h1 span { display: block; }
.schild .unter { font: italic 15pt "Crimson Pro"; }
.linien { position: absolute; left: 9mm; right: 9mm; bottom: 4.2mm; height: 3mm;
  border-bottom: .3mm solid #231d17; }
.land { position: absolute; z-index: 4; opacity: .8; mix-blend-mode: multiply; }
.land svg { display: block; }
.aktenzeichen { position: absolute; left: 14mm; top: 276mm; z-index: 3; background: #fbf7ee;
  border: .4mm solid #231d17; padding: 2mm 4mm; font: 11pt/1.45 "Special Elite"; letter-spacing: .08em;
  transform: rotate(-1.5deg); box-shadow: .8mm .8mm 0 rgba(35,29,23,.2); }
.stempel { position: absolute; right: 3mm; top: 33mm; transform: rotate(-11deg); z-index: 5;
  border: 2mm solid #b3261e; color: #b3261e; padding: 2.5mm 7mm; font: 34pt "Special Elite";
  letter-spacing: .14em; border-radius: 2mm; white-space: nowrap; }
.polaroid { position: absolute; background: #fffdf8; padding: 3.5mm 3.5mm 3mm;
  box-shadow: .8mm 1.2mm 2mm rgba(0,0,0,.25); }
.polaroid .bild { background: #efe6d6; }
.polaroid svg { display: block; width: 100%; height: auto; }
.polaroid svg > g[clip-path] { filter: brightness(0); }   /* nur der Umriss bleibt */
.polaroid .unter { text-align: center; margin-top: 2.5mm; height: 6mm; }
.balken { display: inline-block; height: 4.6mm; background: #141210; transform: rotate(-1.2deg);
  border-radius: .4mm; }
.polaroid.leah .bild { filter: grayscale(1) contrast(.9); }
.polaroid.leah svg > g[clip-path] { filter: none; }
.polaroid.leah { z-index: 1; }
.pin { position: absolute; top: -2.5mm; width: 6mm; height: 6mm; border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #ff6b5e, #b3261e 60%, #7a1712);
  box-shadow: .3mm .5mm .6mm rgba(0,0,0,.35); z-index: 3; }
svg.faden { position: absolute; inset: 0; width: 216mm; height: 303mm; z-index: 2; pointer-events: none; }
.fuss { position: absolute; left: 22mm; right: 22mm; bottom: 15mm; display: flex;
  justify-content: space-between; font: 11pt "Special Elite"; letter-spacing: .12em; }
"""
    inhalt = (packpapier_streifen() + f'<div class="reiter"><span>AKTE L. 26</span></div>'
              f'<div class="schild"><div class="klein">ERMITTLUNGSAKTE</div><h1><span>LEAHS</span><span>WEIHNACHTS-UDOKU</span></h1>'
              f'<div class="unter">26 ungelöste internationale Kriminalfälle</div></div>'
              f'<div class="stempel">STRENG GEHEIM</div>'
              + "".join(f'<div class="land" style="left:{x}mm;top:{y}mm;transform:rotate({w}deg)">'
                        f'{laenderstempel(t, k, form, farbe, f"ls{i}")}</div>'
                        for i, (t, k, form, farbe, x, y, w) in enumerate(LAENDER))
              + '<div class="aktenzeichen">AZ: 26/2026<br>EINGANG: 20.12.2026</div>'

              + "".join(teile)
              + f'<svg class="faden" viewBox="0 0 216 303"><g stroke="#b3261e" stroke-width=".7" '
                f'stroke-opacity=".9">{"".join(faeden)}</g></svg>')
    return seite("entwurf_a", css, inhalt)


# ---------------------------------------------------------------------------
# B: Tatort von oben
# ---------------------------------------------------------------------------

def entwurf_b() -> Path:
    plan = ["AAABBBB",
            "AAABBBB",
            "CCDDDBB",
            "CCDDDEE",
            "CCDDDEE",
            "FFFDDEE",
            "FFFGGGG"]
    farben = {"A": "#f3d3cd", "B": "#f0e0ae", "C": "#cde5bf", "D": "#d3e0ee",
              "E": "#e2d4ef", "F": "#f6dcc0", "G": "#c9d8c5"}
    objekte = {(0, 0): "Wb", (0, 5): "Kö", (1, 1): "So", (2, 6): "Rr", (3, 0): "Sm",
               (5, 6): "Bf", (6, 0): "Pf", (6, 4): "Ba", (5, 1): "Ti", (1, 4): "Sz", (4, 6): "Sd"}
    n, z, rand = 7, 100, 56
    breite = rand + n * z + 12
    t = [f'<svg class="plan" viewBox="0 0 {breite} {breite}" xmlns="http://www.w3.org/2000/svg">']
    for r in range(n):
        for c in range(n):
            t.append(f'<rect x="{rand + c * z}" y="{rand + r * z}" width="{z}" height="{z}" '
                     f'fill="{farben[plan[r][c]]}"/>')
    for i in range(n + 1):
        t.append(f'<path d="M{rand + i * z} {rand}V{rand + n * z}M{rand} {rand + i * z}H{rand + n * z}" '
                 f'stroke="{TINTE}" stroke-opacity=".22" stroke-width="1.6"/>')
    for r in range(n):
        for c in range(n):
            if c + 1 < n and plan[r][c] != plan[r][c + 1]:
                x = rand + (c + 1) * z
                t.append(f'<path d="M{x} {rand + r * z}V{rand + (r + 1) * z}" stroke="{TINTE}" '
                         f'stroke-width="7" stroke-linecap="round"/>')
            if r + 1 < n and plan[r][c] != plan[r + 1][c]:
                y = rand + (r + 1) * z
                t.append(f'<path d="M{rand + c * z} {y}H{rand + (c + 1) * z}" stroke="{TINTE}" '
                         f'stroke-width="7" stroke-linecap="round"/>')
    for (r, c), k in objekte.items():
        o = KATALOG[k]
        if o.icon2 and k in ("So", "Ti"):
            t.append(objekt_svg(o, rand + c * z, rand + r * z, "h"))
        else:
            t.append(objekt_svg(o, rand + c * z, rand + r * z, None))
    # Kreideumriss eines Hopptimisten über drei Felder
    t.append(f'<g transform="translate({rand + 3 * z + 8} {rand + 2 * z + 10})" fill="none" stroke="#fffdf6" '
             f'stroke-width="7" stroke-dasharray="18 9" stroke-linecap="round" stroke-linejoin="round">'
             '<circle cx="92" cy="40" r="34"/>'
             '<path d="M70 70C50 82 44 120 50 160C54 190 70 205 92 205C114 205 130 190 134 160'
             'C140 120 134 82 114 70"/>'
             '<path d="M52 110C30 104 14 92 8 76M132 110C154 104 170 92 176 76"/>'
             '<path d="M70 200L62 262L36 270M114 200L122 262L148 270"/></g>')
    # Opfer-Markierung und Spurennummern
    for nr, (r, c) in enumerate([(1, 3), (4, 1), (2, 5)], 1):
        cx, cy = rand + c * z + 50, rand + r * z + 50
        t.append(f'<g transform="translate({cx} {cy})"><path d="M-26 24L0 -26L26 24Z" fill="#f2c230" '
                 f'stroke="{TINTE}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<text y="17" text-anchor="middle" font-family="Special Elite" font-size="34" '
                 f'fill="{TINTE}">{nr}</text></g>')
    for i in range(n):
        t.append(f'<text x="{rand + i * z + 50}" y="40" class="koord">{"ABCDEFG"[i]}</text>')
        t.append(f'<text x="28" y="{rand + i * z + 61}" class="koord">{i + 1}</text>')
    t.append(f'<rect x="{rand}" y="{rand}" width="{n * z}" height="{n * z}" fill="none" '
             f'stroke="{TINTE}" stroke-width="9"/></svg>')
    plan_svg = "".join(t)
    leiste = "".join(f'<div class="o">{opfer(b, f"b{i}", "#fbf7ee")}</div>' for i, b in enumerate(
        ["hopptimist", "oliven", "ovomaltine", "oachkatzl", "osterei", "orangenpunsch"]))
    css = """
.umschlag { background: #fbf7ee; color: #231d17; font-family: "Crimson Pro", serif; }
.kopf { position: absolute; left: 0; right: 0; top: 0; height: 74mm; background: #231d17;
  color: #fbf7ee; padding: 17mm 21mm 0; }
.kopf .klein { font: 12pt "Special Elite"; letter-spacing: .32em; color: #f2c230; }
.kopf h1 { font: 400 58pt/1 "Special Elite"; margin: 3mm 0 0; }
.kopf .unter { font: italic 15pt "Crimson Pro"; margin-top: 3mm; color: #e9dfcc; }
.band { position: absolute; left: 0; right: 0; top: 74mm; height: 9mm;
  background: repeating-linear-gradient(-45deg, #f2c230 0 7mm, #231d17 7mm 14mm); }
.plan { position: absolute; left: 25mm; top: 96mm; width: 166mm; height: 166mm; }
.plan .koord { font-family: "Special Elite"; font-size: 30px; fill: #231d17; text-anchor: middle; }
.leiste { position: absolute; left: 21mm; right: 21mm; bottom: 13mm; display: flex;
  justify-content: space-between; }
.leiste .o { width: 22mm; height: 22mm; }
.leiste svg { width: 100%; height: 100%; }
"""
    inhalt = (f'<div class="kopf"><div class="klein">TATORT · BITTE NICHT BETRETEN</div>'
              f'<h1>{TITEL}</h1><div class="unter">{UNTERTITEL}</div></div><div class="band"></div>'
              f'{plan_svg}<div class="leiste">{leiste}</div>')
    return seite("entwurf_b", css, inhalt)


# ---------------------------------------------------------------------------
# C: Gegenüberstellung
# ---------------------------------------------------------------------------

def entwurf_c() -> Path:
    leute = [("Leah", {"oberteil": "pullover", "oberteil_farbe": "#2f5d9e"}),
             ("Johann", {"oberteil": "jacke", "oberteil_farbe": "#b5452f"}),
             ("Carli", {"oberteil": "pullover", "oberteil_farbe": "#c27a54"}),
             ("Maxi", {"oberteil": "pullover", "oberteil_farbe": "#2f6b45"}),
             ("Lari", {"oberteil": "cardigan", "oberteil_farbe": "#8b1e3f", "oberteil_farbe2": "#efe6d4"})]
    reihe = "".join(
        f'<div class="v"><div class="kopfbild">{person(n, f"c{i}", "#3a332d", **k)}</div>'
        f'<div class="tafel">{i + 1}</div></div>' for i, (n, k) in enumerate(leute))
    skala = "".join(f'<div class="mark" style="bottom:{y}mm"><span>{h}</span></div>'
                    for y, h in [(0, "150"), (14, "160"), (28, "170"), (42, "180"), (56, "190"), (70, "200")])
    css = """
.umschlag { background: #1f1b18; color: #f4ecdc; font-family: "Crimson Pro", serif; }
.umschlag::before { content: ""; position: absolute; inset: 0; opacity: .07;
  background: linear-gradient(#f4ecdc 1px, transparent 1px) 0 0 / 12mm 12mm,
              linear-gradient(90deg, #f4ecdc 1px, transparent 1px) 0 0 / 12mm 12mm; }
.titel { position: absolute; left: 21mm; right: 21mm; top: 22mm; }
.titel .klein { font: 12pt "Special Elite"; letter-spacing: .32em; color: #e2564b; }
.titel h1 { font: 400 112pt/.9 "Special Elite"; margin: 5mm 0 0; }
.titel h1 span { display: block; font-size: 52pt; letter-spacing: .08em; color: #e9dfcc; }
.titel .unter { font: italic 16pt "Crimson Pro"; margin-top: 5mm; color: #d8cdb8; }
.wand { position: absolute; left: 0; right: 0; top: 122mm; height: 118mm; background: #e9e2d3; }
.skala { position: absolute; left: 0; right: 0; bottom: 18mm; height: 72mm; }
.mark { position: absolute; left: 0; right: 0; border-top: .45mm solid rgba(35,29,23,.55); }
.mark span { position: absolute; right: 6mm; top: -5.5mm; font: 9pt "Special Elite"; color: #231d17; }
.reihe { position: absolute; left: 12mm; right: 18mm; bottom: 8mm; display: flex;
  justify-content: space-between; align-items: flex-end; }
.v { width: 36mm; text-align: center; }
.kopfbild svg { width: 36mm; height: 36mm; display: block; }
.tafel { margin: 3mm auto 0; width: 13mm; height: 10mm; background: #231d17; color: #f4ecdc;
  font: 15pt/10mm "Special Elite"; }
.boden { position: absolute; left: 0; right: 0; top: 240mm; bottom: 0; background: #2a2420; }
.frage { position: absolute; left: 21mm; right: 21mm; top: 252mm; display: flex;
  align-items: center; justify-content: space-between; }
.frage .wer { font: 30pt "Special Elite"; color: #e2564b; }
.frage .opfer { display: flex; gap: 3mm; }
.frage .opfer svg { width: 17mm; height: 17mm; }
"""
    opfer_reihe = "".join(opfer(b, f"co{i}", "#f4ecdc") for i, b in enumerate(
        ["hopptimist", "ovomaltine", "oachkatzl", "obstler"]))
    inhalt = (f'<div class="titel"><div class="klein">GEGENÜBERSTELLUNG</div>'
              f'<h1><span>LEAHS</span>UDOKU</h1><div class="unter">{UNTERTITEL}</div></div>'
              f'<div class="wand"><div class="skala">{skala}</div><div class="reihe">{reihe}</div></div>'
              f'<div class="boden"></div>'
              f'<div class="frage"><div class="wer">Wer war’s?</div><div class="opfer">{opfer_reihe}</div></div>')
    return seite("entwurf_c", css, inhalt)

# ---------------------------------------------------------------------------
# Rückseite: Lagekarte (zu Entwurf A)
# ---------------------------------------------------------------------------

# Ort: (Beschriftung, Versatz x, Versatz y, Drehung) relativ zum Pin, in mm
ORTE = {"koeln": ("KÖLN", -27, 7, -3), "berlin": ("BERLIN", 5, -11, 2),
        "wien": ("WIEN", 7, 4, -2), "graubuenden": ("GRAUBÜNDEN", -40, 6, 3),
        "suedtirol": ("SÜDTIROL", -14, 6, -2), "kolasin": ("KOLAŠIN", -10, 7, 2),
        "salzburg": ("SALZBURG", -14, -11, 2)}
ZIELE = ("koeln", "wien")


def rueckseite() -> Path:
    import json
    k = json.loads((WURZEL / "umschlag" / "europa.json").read_text(encoding="utf-8"))
    B, H = k["breite"], k["hoehe"]
    faeden, pins, schilder = [], [], []
    orte = k["orte"]
    paare = [(a, z) for z in ZIELE for a in orte if a not in ZIELE] + [ZIELE]
    for a, z in paare:
        (x, y), (zx, zy) = orte[a], orte[z]
        # leicht durchhängender Faden
        mx, my = (x + zx) / 2, (y + zy) / 2 + 0.07 * abs(x - zx) + 3
        faeden.append(f'<path d="M{x} {y}Q{mx:.2f} {my:.2f} {zx} {zy}"/>')
    for name, (x, y) in orte.items():
        r = 3.2 if name in ZIELE else 2.3
        pins.append(f'<circle class="pin-schatten" cx="{x + .5}" cy="{y + .8}" r="{r}"/>'
                    f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#pinv)"/>')
        text, dx, dy, w = ORTE[name]
        schilder.append(f'<div class="ort{" ziel" if name in ZIELE else ""}" '
                        f'style="left:{x + dx}mm;top:{y + dy}mm;transform:rotate({w}deg)">{text}</div>')
    kreis = "".join(f'<ellipse cx="{orte[z][0]}" cy="{orte[z][1]}" rx="9" ry="7.5" fill="none" '
                    f'stroke="#b3261e" stroke-width=".9" transform="rotate({w} {orte[z][0]} {orte[z][1]})" '
                    f'stroke-dasharray="40 2 9 1.5"/>' for z, w in zip(ZIELE, (-12, 8)))
    karte = (f'<svg class="karte" viewBox="0 0 {B} {H}" width="{B}mm" height="{H}mm">'
             f'<defs><radialGradient id="pinv" cx=".35" cy=".35" r=".7">'
             f'<stop offset="0" stop-color="#ff6b5e"/><stop offset=".6" stop-color="#b3261e"/>'
             f'<stop offset="1" stop-color="#7a1712"/></radialGradient>'
             f'<pattern id="wellen" width="6" height="3" patternUnits="userSpaceOnUse">'
             f'<path d="M0 1.5q1.5-1 3 0t3 0" fill="none" stroke="#7c9497" stroke-width=".18" '
             f'stroke-opacity=".5"/></pattern></defs>'
             f'<rect width="{B}" height="{H}" fill="#cbd8d3"/><rect width="{B}" height="{H}" fill="url(#wellen)"/>'
             f'<path d="{k["raster"]}" fill="none" stroke="#5d6b6a" stroke-width=".2" stroke-opacity=".35" '
             f'stroke-dasharray="1.2 1"/>'
             f'<path d="{k["land"]}" fill="#f1e8d2" stroke="#6b5d4b" stroke-width=".3"/>'
             f'<path d="{k["besucht"]}" fill="#e6cf9a" stroke="#6b5d4b" stroke-width=".3"/>'
             f'<path d="{k["grenzen"]}" fill="none" stroke="#6b5d4b" stroke-width=".35" '
             f'stroke-dasharray="1.6 .8"/>'
             f'{kreis}'
             f'<g fill="none" stroke="#b3261e" stroke-width=".7" stroke-linecap="round">{"".join(faeden)}</g>'
             f'<g>{"".join(pins)}</g></svg>')
    css = """
.umschlag { background: #d8b878; font-family: "Crimson Pro", serif; color: #231d17; }
.streifen { position: absolute; inset: 0; width: 216mm; height: 303mm; }
.reiter { position: absolute; right: 22mm; top: -6mm; width: 74mm; height: 22mm; background: #ceac6a;
  border-radius: 0 0 4mm 4mm; box-shadow: 0 .6mm 0 rgba(0,0,0,.12); }
.reiter span { position: absolute; left: 8mm; bottom: 4.5mm; font: 12pt "Special Elite"; letter-spacing: .14em; }
.blatt { position: absolute; left: 16mm; top: 30mm; width: 184mm; background: #fbf7ee;
  border: .4mm solid #231d17; padding: 5mm 6mm 6mm; transform: rotate(-1.2deg);
  box-shadow: 1.2mm 1.4mm 0 rgba(35,29,23,.22); }
.kopf { display: flex; justify-content: space-between; align-items: baseline;
  font: 11pt "Special Elite"; letter-spacing: .18em; border-bottom: .3mm solid #231d17;
  padding-bottom: 2mm; margin-bottom: 4mm; }
.kopf b { font-weight: 400; color: #b3261e; letter-spacing: .3em; }
.kartenrahmen { position: relative; width: 172mm; height: 196mm; border: .35mm solid #231d17; overflow: hidden; }
.karte { display: block; }
.pin-schatten { fill: rgba(0,0,0,.28); }
.ort { position: absolute; background: #fffdf8; border: .3mm solid #231d17; padding: .6mm 2mm .3mm;
  font: 9pt "Special Elite"; letter-spacing: .12em; white-space: nowrap;
  box-shadow: .4mm .5mm 0 rgba(35,29,23,.25); }
.ort.ziel { background: #b3261e; color: #fffdf8; border-color: #7a1712; font-size: 11pt; }
.klammer { position: absolute; left: 30mm; top: -9mm; width: 9mm; height: 26mm; z-index: 3;
  border: 1.1mm solid #8d8f93; border-radius: 4.5mm; border-bottom-color: #8d8f93; }
.klammer::after { content: ""; position: absolute; left: 1.2mm; right: 1.2mm; top: 3mm; height: 14mm;
  border: 1.1mm solid #a9abaf; border-top: none; border-radius: 0 0 3mm 3mm; }
.aktenzeichen { position: absolute; left: 14mm; top: 276mm; background: #fbf7ee;
  border: .4mm solid #231d17; padding: 2mm 4mm; font: 11pt/1.45 "Special Elite"; letter-spacing: .08em;
  transform: rotate(-1.5deg); box-shadow: .8mm .8mm 0 rgba(35,29,23,.2); }
.vertraulich { position: absolute; left: 112mm; top: 238mm; transform: rotate(-9deg); z-index: 5;
  border: 1.2mm solid #b3261e; color: #b3261e; padding: 1.5mm 4mm; font: 17pt "Special Elite";
  letter-spacing: .14em; border-radius: 1.5mm; white-space: nowrap; }
"""
    inhalt = (packpapier_streifen() + '<div class="reiter"><span>AKTE L. 26</span></div>'
              '<div class="blatt"><div class="klammer"></div>'
              '<div class="kopf"><span>ANLAGE 1</span><b>LAGEKARTE</b><span>BLATT 1/1</span></div>'
              f'<div class="kartenrahmen">{karte}{"".join(schilder)}</div></div>'
              '<div class="vertraulich">VERTRAULICH</div>'
              '<div class="aktenzeichen">AZ: 26/2026<br>EINGANG: 20.12.2026</div>')
    return seite("rueckseite", css, inhalt)

# ---------------------------------------------------------------------------
# Buchrücken und kompletter Umschlag (Rückseite | Rücken | Vorderseite)
# ---------------------------------------------------------------------------

# Rückenbreite in mm: hängt von Seitenzahl, Papier und Bindung ab. Die Druckerei
# nennt den genauen Wert, dann hier eintragen und neu erzeugen.
RUECKEN_MM = 6.1   # 40 Blatt IQ Premium 120 g (15,25 mm je 100 Blatt)


def umschlag_komplett() -> Path:
    r = RUECKEN_MM
    breite = 213 + r + 213          # Beschnitt nur außen, nicht am Rücken
    css = f"""
@page {{ size: {breite}mm 303mm; margin: 0; }}
.umschlag {{ width: {breite}mm; }}
.teil {{ position: absolute; top: 0; height: 303mm; overflow: hidden; }}
.teil iframe {{ position: absolute; top: 0; width: 216mm; height: 303mm; border: 0; }}
.ruecken {{ position: absolute; left: 213mm; top: 0; width: {r}mm; height: 303mm; overflow: hidden;
  background: #c9a663; box-shadow: inset .25mm 0 0 rgba(35,29,23,.25), inset -.25mm 0 0 rgba(35,29,23,.25); }}
.ruecken .spalte {{ position: absolute; left: 50%; top: 50%; width: 297mm; height: {r}mm;
  transform: translate(-50%, -50%) rotate(90deg); display: grid; grid-template-columns: 1fr auto 1fr;
  align-items: center;
  font-family: "Special Elite"; color: #231d17; }}
.ruecken .akte {{ justify-self: start; margin-left: 16mm; font-size: 7.5pt; letter-spacing: .16em; white-space: nowrap; }}
.ruecken .schild {{ background: #fbf7ee; border: .3mm solid #231d17;
  height: {min(r - 1.2, 4.8):.1f}mm; padding: 0 4mm; display: flex; align-items: center;
  font-size: {min(9.5, (r - 1.6) * 2.6):.1f}pt; letter-spacing: .12em; white-space: nowrap; }}
.ruecken .rot {{ justify-self: end; margin-right: 16mm; border: .35mm solid #b3261e; color: #b3261e;
  height: {min(r - 1.6, 4.2):.1f}mm; padding: 0 2.2mm; display: flex; align-items: center;
  font-size: 6.5pt; letter-spacing: .16em; border-radius: .6mm; white-space: nowrap; }}
"""
    inhalt = (f'<div class="teil" style="left:0;width:213mm"><iframe src="rueckseite.html"></iframe></div>'
              f'<div class="ruecken"><div class="spalte"><span class="akte">AKTE L. 26</span>'
              f'<span class="schild">LEAHS WEIHNACHTS-UDOKU</span><span class="rot">STRENG GEHEIM</span>'
              f'</div></div>'
              f'<div class="teil" style="left:{213 + r}mm;width:213mm">'
              f'<iframe src="entwurf_a.html" style="left:-3mm"></iframe></div>')
    return seite("umschlag_komplett", css, inhalt)


if __name__ == "__main__":
    for f in (entwurf_a, entwurf_b, entwurf_c, rueckseite, umschlag_komplett):
        print(f())
