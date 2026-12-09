"""Kleine gezeichnete Portraits für die Personen eines Falls.

Bewusst OHNE Gesicht: nur Hautfarbe, Frisur und Haarfarbe, wenn nötig Bart und
ein Accessoire (Brille, Cap, Skihelm mit Skibrille). Ist das "Opfer" keine
Person, gibt es stattdessen ein kleines Bild des Gegenstands (Oliven, Objektiv,
Dose ...).

Das Aussehen steht in faelle/aussehen.toml (gilt für alle Fälle, damit z. B.
Leah überall gleich aussieht) und kann in einer Fall-Datei pro Person mit
`aussehen = { ... }` überschrieben werden. Mit `portraets = "ski"` in der
Fall-Datei tragen alle Verdächtigen bunte Helme und Skibrillen.

Alle Zeichnungen liegen in einem 100 x 100 großen Feld (runde Plakette).
"""

from __future__ import annotations

import hashlib
import math
import tomllib
from pathlib import Path

AUSSEHEN_DATEI = Path(__file__).resolve().parent.parent / "faelle" / "aussehen.toml"

HAUT = {  # Füllung, Schatten
    "hell": ("#f6d4ba", "#e3b393"),
    "mittel": ("#d9a47c", "#bf8a62"),
    "dunkel": ("#8c5736", "#6f4027"),
}
HAARE = {
    "blond": "#edc95f",
    "dunkelblond": "#c09552",
    "rotblond": "#d8914a",
    "rot": "#b7492b",
    "rotbraun": "#8e3f24",
    "braun": "#7d4f2c",
    "dunkel": "#3f2b1f",
    "schwarz": "#211d1c",
    "grau": "#a7a7a7",
    "weiss": "#eeeeee",
}
FARBEN = {
    "rot": "#d7322b", "blau": "#2468c9", "gruen": "#2f9a4f", "grün": "#2f9a4f",
    "gelb": "#f2c230", "orange": "#ef8a22", "lila": "#7d4fc9", "pink": "#e0559a",
    "tuerkis": "#13a3a3", "türkis": "#13a3a3", "weiss": "#f4f4f4", "weiß": "#f4f4f4",
    "schwarz": "#2e3034", "grau": "#8b9097", "silber": "#c5cad0", "bronze": "#b07a3c",
    "hellgrau": "#c2c6cb", "dunkelgrau": "#5a5e64", "beige": "#dcc7a1",
    "lachs": "#f4a089", "dunkelblau": "#26386b", "navy": "#2c3a55",
}
# Oberteile für kleidung = "bunt" (der Reihe nach vergeben)
BUNT = ["#2a9d8f", "#e9a23b", "#8e5cc6", "#e4572e", "#3a86ff", "#ff6f91", "#43aa8b", "#c0392b"]
# Helmfarben für Ski-Fälle, in dieser Reihenfolge vergeben
HELMFARBEN = ["#e63946", "#2468c9", "#f2c230", "#2f9a4f", "#7d4fc9", "#13a3a3",
              "#e0559a", "#f4f4f4", "#ef8a22", "#8d6e63"]
KLEIDUNG = "#7b8594"
# Buchstabenfarben für aufdruck_farbe = "bunt" (der Reihe nach)
# Pullifarben für kleidung = "pulli" (Weihnachtspullis, der Reihe nach)
PULLI = ["#b3262d", "#2f6b45", "#26386b", "#7a1f3d", "#c4861d", "#3f7fb0", "#5b3b8c"]
AUFDRUCK_BUNT = ["#ff5a4f", "#ffd23f", "#45d483", "#4cc9f0", "#ff9f1c", "#ff70a6"]


def lade_bibliothek(pfad: Path = AUSSEHEN_DATEI) -> dict:
    if not pfad.exists():
        return {}
    return tomllib.loads(pfad.read_text(encoding="utf-8"))


def _farbe(wert: str | None, tabelle: dict, standard: str) -> str:
    if not wert:
        return standard
    return wert if wert.startswith("#") else tabelle.get(wert, standard)


def mische(farbe: str, mit: str, anteil: float) -> str:
    """farbe zu `anteil` (0..1) mit der Farbe `mit` mischen."""
    a = [int(farbe.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(mit.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x * (1 - anteil) + y * anteil):02x}" for x, y in zip(a, b))


def _variante(name: str, anzahl: int) -> int:
    return int(hashlib.md5(name.encode()).hexdigest(), 16) % anzahl


# ---------------------------------------------------------------------------
# Bausteine (Koordinaten im 100er-Feld; Kopf: Mitte 50/47, Breite 33, Höhe 39)
# ---------------------------------------------------------------------------

def _pfad(d: str, fill: str, linie: bool = True, extra: str = "") -> str:
    k = ' class="l"' if linie else ""
    return f'<path d="{d}" fill="{fill}"{k}{extra}/>'


SCHULTER = "M5 114C7 90 25 79.8 40 78.5L60 78.5C75 79.8 93 90 95 114Z"


def _oberteil(art: str, farbe: str | None, farbe2: str | None, uid: str,
              krawatte: str = "lang", saum: str | None = None, haut: str | None = None,
              aufdruck: str | None = None, aufdruck_farbe: str | None = None,
              muster: str | None = None) -> tuple[str, str]:
    """Kleidung am Oberkörper. Liefert (unter dem Hals, über dem Hals): Kragen und
    Krawatte müssen nach dem Hals gezeichnet werden."""
    clip = f"ok{uid}"
    if art == "trikot":                  # rot-weiß gestreiftes Trikot
        rot = farbe or "#d42a2a"
        weiss = farbe2 or "#ffffff"
        streifen = "".join(f'<rect x="{x}" y="70" width="4.6" height="46" fill="{rot}"/>'
                           for x in range(3, 98, 9))
        unten = (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + _pfad(SCHULTER, weiss, linie=False)
                 + f'<g clip-path="url(#{clip})">{streifen}</g>'
                 + _pfad(SCHULTER, "none")
                 + f'<path d="M41.2 79.4Q50 88.6 58.8 79.4" fill="none" stroke="{rot}" '
                   f'stroke-width="3.2" stroke-linecap="round"/>')
        return unten, ""
    if art == "anzug":
        jacke = farbe or "#2c3a55"
        revers = mische(jacke, "#ffffff", 0.14)
        unten = (_pfad(SCHULTER, jacke)
                 + _pfad("M42.6 78.9L50 96.5L57.4 78.9Z", "#f8f8f6")
                 + _pfad("M42.4 78.9L37.6 85.6L41.8 87.6L39.2 90.4L49.2 99.2L50 96.5Z", revers)
                 + _pfad("M57.6 78.9L62.4 85.6L58.2 87.6L60.8 90.4L50.8 99.2L50 96.5Z", revers))
        binder = farbe2 or ("#1c1c1f" if krawatte == "fliege" else "#b3262e")
        oben = (_pfad("M43.3 78.4L49.4 82.4L44.6 85.4Z", "#f8f8f6")
                + _pfad("M56.7 78.4L50.6 82.4L55.4 85.4Z", "#f8f8f6"))
        if krawatte == "fliege":
            oben += (_pfad("M43.6 80.6L50 84L43.6 87.4Z", binder)
                     + _pfad("M56.4 80.6L50 84L56.4 87.4Z", binder)
                     + f'<circle cx="50" cy="84" r="1.9" fill="{binder}" class="l"/>')
        else:
            oben += (_pfad("M48.9 85.3L51.1 85.3L52.4 95.4L50 98.6L47.6 95.4Z", binder)
                     + _pfad("M48.3 82.1L51.7 82.1L51.2 85.4L48.8 85.4Z", mische(binder, "#000000", 0.2)))
        return unten, oben
    if art == "weste":                   # weißes Hemd mit bunter Weste und Goldknöpfen
        weste = farbe or "#c0392b"
        knoepfe = "".join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="#e7b73c" class="l"/>'
                          for y in (95, 102, 109) for x in (44.2, 55.8))
        unten = (_pfad(SCHULTER, farbe2 or "#fbfbf8")
                 + _pfad("M24 84C30 81 36 79.6 41 79.2L46.8 95L46.8 114L26 114Z", weste)
                 + _pfad("M76 84C70 81 64 79.6 59 79.2L53.2 95L53.2 114L74 114Z", weste)
                 + knoepfe)
        oben = (_pfad("M43.3 78.4L49.4 82.4L44.6 85.4Z", "#fbfbf8")
                + _pfad("M56.7 78.4L50.6 82.4L55.4 85.4Z", "#fbfbf8"))
        return unten, oben
    if art == "mieder":                  # weiße Bluse mit schwarzem, rot geschnürtem Mieder
        mieder = farbe or "#26262a"
        unten = (_pfad(SCHULTER, farbe2 or "#fbfbf8")
                 + _pfad("M35 88C40 90 60 90 65 88L67 114L33 114Z", mieder)
                 + '<path d="M45 93L55 97L45 101L55 105L45 109L55 113" fill="none" '
                   'stroke="#d7322b" stroke-width="1.5" stroke-linecap="round"/>')
        oben = "".join(f'<circle cx="{x}" cy="81.6" r="3.1" fill="#ffffff" class="l"/>'
                       for x in (41.5, 47.2, 52.8, 58.5))
        return unten, oben
    if art == "kittel":                  # weißer Laborkittel über hellblauem Hemd
        weiss = farbe or "#f7f7f4"
        unten = (_pfad(SCHULTER, weiss)
                 + _pfad("M43 78.9L50 93.5L57 78.9Z", farbe2 or "#b9d3ee")
                 + _pfad("M43 78.9L36.4 86.2L40.8 88.6L37.6 91.8L48.4 101.5L50 93.5Z", "#ffffff")
                 + _pfad("M57 78.9L63.6 86.2L59.2 88.6L62.4 91.8L51.6 101.5L50 93.5Z", "#ffffff")
                 + _pfad("M58.5 92.5L67.5 92.5L67 99.5L59 99.5Z", "#ffffff")
                 + '<path d="M61.2 89.4L61.2 93.6" stroke="#2468c9" stroke-width="1.8" '
                   'stroke-linecap="round"/>')
        return unten, ""
    if art in ("parka", "parka_glatt"):  # Winterparka: Kapuze (mit Fellrand oder glatt), Knopfleiste, Taschen
        grund = farbe or "#2e3034"
        glatt = art == "parka_glatt"
        fell = grund if glatt else (farbe2 or "#cbbba3")
        naht = mische(grund, "#ffffff", 0.32) if _helligkeit(grund) < 0.25 else mische(grund, "#000000", 0.3)
        punkte = [(50 + 22 * math.cos(math.radians(a)), 81 + 13.5 * math.sin(math.radians(a)))
                  for a in range(180, 361, 15)]
        d = f"M{punkte[0][0]:.1f} 90L{punkte[0][0]:.1f} {punkte[0][1]:.1f}"
        for (x1, y1), (x2, y2) in zip(punkte, punkte[1:]):
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            nx, ny = mx - 50, (my - 81) * 22 / 13.5
            n = math.hypot(nx, ny) or 1
            beule = 0.6 if glatt else 3.4
            d += f"Q{mx + beule * nx / n:.1f} {my + beule * ny / n:.1f} {x2:.1f} {y2:.1f}"
        d += f"L{punkte[-1][0]:.1f} 90Z"
        fell_dunkel = mische(fell, "#000000", 0.22)
        zotteln = (f'<path d="M33.6 74.6l2.6 2.4M37.8 71.4l1.8 2.8M62.2 71.4l-1.8 2.8M66.4 74.6l-2.6 2.4" '
                   f'fill="none" stroke="{fell_dunkel}" stroke-width="1.2" stroke-linecap="round"/>')
        if glatt:                        # nur eine Naht entlang der Kapuze
            zotteln = (f'<path d="M32.6 79C34 74.6 40 71 50 70.4C60 71 66 74.6 67.4 79" fill="none" '
                       f'stroke="{naht}" stroke-width="1.2" stroke-linecap="round"/>')
        taschen = "".join(_pfad(f"M{x} 89.4L{x + 9} 89.4L{x + 9} 92.8Q{x + 4.5} 94.2 {x} 92.8Z", grund)
                          + f'<circle cx="{x + 4.5}" cy="91.9" r=".9" fill="{naht}"/>'
                          for x in (33.4, 57.6))
        unten = (_pfad(d, fell) + zotteln
                 + _pfad(SCHULTER, grund)
                 + f'<path d="M47.4 84.6L47.4 114M52.6 84.6L52.6 114" stroke="{naht}" stroke-width="1.2"/>'
                 + "".join(f'<circle cx="50" cy="{y}" r="1.25" fill="{naht}"/>' for y in (89.6, 96.4))
                 + taschen)
        oben = (_pfad("M41.4 73.2C40.8 76.8 40.9 79.8 41.6 81.6Q50 85.8 58.4 81.6"
                      "C59.1 79.8 59.2 76.8 58.6 73.2Q50 77 41.4 73.2Z", grund)
                + f'<path d="M50 77L50 84.8" stroke="{naht}" stroke-width="1.4"/>')
        return unten, oben
    if art == "mantel":                  # Wollmantel mit breitem Revers über einem Rollkragenpulli
        grund = farbe or "#7a4f2e"
        innen = farbe2 or "#efe7d8"
        dunkel = mische(grund, "#000000", 0.32)
        revers = mische(grund, "#ffffff", 0.12)
        unten = (_pfad(SCHULTER, grund)
                 + _pfad("M42.6 78.9L50 93L57.4 78.9Z", innen)
                 + _pfad("M42.4 78.6L34.4 86.6L39.8 88.8L35.8 92.6L48.6 99.4L50 93Z", revers)
                 + _pfad("M57.6 78.6L65.6 86.6L60.2 88.8L64.2 92.6L51.4 99.4L50 93Z", revers)
                 + "".join(f'<circle cx="{x}" cy="97" r="1.9" fill="{dunkel}" class="l"/>'
                           for x in (41.6, 58.4)))
        rippen = mische(innen, "#000000", 0.18)
        oben = (_pfad("M42.2 72.4Q50 76.4 57.8 72.4L58.4 80.4Q50 85.2 41.6 80.4Z", innen)
                + f'<path d="M45.4 75L45.2 82.4M50 76L50 83.6M54.6 75L54.8 82.4" fill="none" '
                  f'stroke="{rippen}" stroke-width="1" stroke-linecap="round"/>')
        return unten, oben
    if art == "jacke":                   # Skijacke mit hohem Kragen und Reißverschluss
        grund = farbe or "#d7322b"
        naht = mische(grund, "#000000", 0.3) if grund.lower() not in ("#2e3034", "#2b2b2b") else "#6a6d72"
        unten = _pfad(SCHULTER, grund)
        if farbe2:                       # zweifarbig: Schulterpasse in der zweiten Farbe
            unten += (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                      f'<g clip-path="url(#{clip})"><path d="M0 70L100 70L100 88.5'
                      f'C80 85.5 66 89 50 89C34 89 20 85.5 0 88.5Z" fill="{farbe2}"/></g>'
                      + _pfad(SCHULTER, "none")
                      + '<path d="M14 88.6C30 85.8 40 89 50 89C60 89 70 85.8 86 88.6" fill="none" class="l"/>')
        if saum:                         # andersfarbiger Streifen am unteren Rand der Jacke
            unten += (f'<defs><clipPath id="s{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                      f'<g clip-path="url(#s{clip})"><path d="M0 91.8C20 89.2 35 90.6 50 90.6'
                      f'C65 90.6 80 89.2 100 91.8L100 116L0 116Z" fill="{saum}"/>'
                      '<path d="M0 91.8C20 89.2 35 90.6 50 90.6C65 90.6 80 89.2 100 91.8" fill="none" class="l"/>'
                      '</g>' + _pfad(SCHULTER, "none"))
        unten += (f'<path d="M50 84L50 114" stroke="{naht}" stroke-width="1.6"/>'
                  f'<rect x="48.6" y="86.5" width="2.8" height="4.2" rx="1" fill="{naht}"/>')
        kragen = farbe2 or grund
        oben = (_pfad("M41.4 73.2C40.8 76.8 40.9 79.8 41.6 81.6Q50 85.8 58.4 81.6"
                      "C59.1 79.8 59.2 76.8 58.6 73.2Q50 77 41.4 73.2Z", kragen)
                + f'<path d="M50 77L50 84.8" stroke="{naht}" stroke-width="1.4"/>')
        return unten, oben
    if art == "hemd":                    # Hemd mit spitzem Kragen und Knopfleiste
        grund = farbe or "#fbfbf8"
        naht = mische(grund, "#000000", 0.32)
        knoepfe = "".join(f'<circle cx="50" cy="{y}" r="1.35" fill="{naht}"/>'
                          for y in (92.5, 100, 107.5))
        unten = (_pfad(SCHULTER, grund)
                 + f'<path d="M50 84.5L50 114" stroke="{naht}" stroke-width="1.2"/>'
                 + knoepfe)
        oben = (_pfad("M42.4 77.2L49.6 83.4L44.6 88.6Z", grund)
                + _pfad("M57.6 77.2L50.4 83.4L55.4 88.6Z", grund))
        return unten, oben
    if art == "hemd_offen":              # offenes, buntes Hemd über weißem T-Shirt
        grund = farbe or "#1f8fa8"
        tshirt = farbe2 or "#fbfbf8"
        links = "M5 114C7 90 25 79.8 40 78.5L42.6 79.4L44.4 96L43.4 114Z"
        rechts = "M95 114C93 90 75 79.8 60 78.5L57.4 79.4L55.6 96L56.6 114Z"
        punkte = "".join(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
            for x, y, r, c in [(14, 104, 2.6, "#f2c14e"), (22, 95, 2.2, "#e8473a"), (31, 88, 2.4, "#ffffff"),
                               (36, 101, 2.6, "#e8473a"), (27, 108, 2.2, "#ffffff"), (39, 92, 2, "#f2c14e"),
                               (86, 104, 2.6, "#e8473a"), (78, 95, 2.2, "#f2c14e"), (69, 88, 2.4, "#ffffff"),
                               (64, 101, 2.6, "#f2c14e"), (73, 108, 2.2, "#e8473a"), (61, 92, 2, "#ffffff"),
                               (20, 86, 1.8, "#7bd389"), (80, 86, 1.8, "#7bd389"), (33, 111, 1.8, "#7bd389"),
                               (67, 111, 1.8, "#7bd389")])
        stoff, muster_svg, defs_extra = grund, punkte, ""
        if muster == "uni":
            muster_svg = ""
        elif muster == "streifen":       # weißer Stoff mit Längsstreifen in oberteil_farbe
            muster_svg, stoff = "", f"url(#hs{uid})"
            defs_extra = (f'<pattern id="hs{uid}" width="4.4" height="10" patternUnits="userSpaceOnUse">'
                          f'<rect width="4.4" height="10" fill="#fbfbf8"/>'
                          f'<rect width="1.9" height="10" fill="{grund}"/></pattern>')
        ausschnitt = "#b9b9b4" if _helligkeit(tshirt) > 0.6 else mische(tshirt, "#ffffff", 0.22)
        unten = (_pfad(SCHULTER, tshirt)
                 + f'<path d="M44.6 79.6Q50 85.6 55.4 79.6" fill="none" stroke="{ausschnitt}" '
                   f'stroke-width="1.4"/>'
                 + f'<defs>{defs_extra}<clipPath id="{clip}"><path d="{links}"/><path d="{rechts}"/></clipPath></defs>'
                 + _pfad(links, stoff, linie=False) + _pfad(rechts, stoff, linie=False)
                 + f'<g clip-path="url(#{clip})">{muster_svg}</g>'
                 + _pfad(links, "none") + _pfad(rechts, "none"))
        oben = (_pfad("M40.6 77.6L45.4 88.6L36 85.4Z", stoff)
                + _pfad("M59.4 77.6L54.6 88.6L64 85.4Z", stoff))
        return unten, oben
    if art == "blumen":                  # Oberteil mit Blumenmuster und tiefem V-Ausschnitt
        grund = farbe or "#e0607e"
        blatt = "#5f9b4c"
        bluete = farbe2 or "#fff6ee"
        mitte = "#f2c14e"
        teile = []
        for i, (x, y, r) in enumerate([(13, 101, 3.4), (22, 91.5, 3), (30.5, 103, 3.4), (37.5, 92.5, 2.6),
                                       (87, 101, 3.4), (78, 91.5, 3), (69.5, 103, 3.4), (62.5, 92.5, 2.6),
                                       (18, 111, 2.8), (82, 111, 2.8), (43, 110, 2.6), (57, 110, 2.6),
                                       (29.5, 84.8, 2.2), (70.5, 84.8, 2.2)]):
            teile.append(f'<ellipse cx="{x + r * .9:.1f}" cy="{y + r * .75:.1f}" rx="{r * .62:.2f}" '
                         f'ry="{r * .3:.2f}" fill="{blatt}" transform="rotate({35 if i % 2 else -35} '
                         f'{x + r * .9:.1f} {y + r * .75:.1f})"/>')
            for k in range(5):
                w = math.radians(72 * k + 18 * i)
                teile.append(f'<circle cx="{x + math.cos(w) * r * .62:.2f}" cy="{y + math.sin(w) * r * .62:.2f}" '
                             f'r="{r * .5:.2f}" fill="{bluete}"/>')
            teile.append(f'<circle cx="{x}" cy="{y}" r="{r * .36:.2f}" fill="{mitte}"/>')
        haut_v = haut or "#f6d4ba"
        unten = (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + _pfad(SCHULTER, grund)
                 + f'<g clip-path="url(#{clip})">{"".join(teile)}</g>'
                 + _pfad("M40.2 78.8C43.4 86 46.6 92 50 98.6C53.4 92 56.6 86 59.8 78.8Z", haut_v)
                 + _pfad(SCHULTER, "none"))
        return unten, ""
    if art == "pulli":                   # Weihnachtspulli mit Norwegerband auf der Brust
        grund = farbe or "#b3262d"
        band = farbe2 or "#fbf7ef"
        dunkel = mische(grund, "#000000", 0.25)
        baeume = "".join(f'<path d="M{x - 2.5:.1f} 95.1L{x:.1f} 89.4L{x + 2.5:.1f} 95.1Z" fill="{grund}"/>'
                         f'<circle cx="{x + 3.75:.1f}" cy="92.3" r="0.9" fill="{grund}"/>'
                         for x in range(4, 100, 8))
        schnee = "".join(f'<circle cx="{x}" cy="84.6" r="1.05" fill="{band}"/>'
                         for x in (12, 19, 26, 33, 67, 74, 81, 88))
        unten = (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + _pfad(SCHULTER, grund, linie=False)
                 + f'<g clip-path="url(#{clip})">'
                 + f'<rect x="0" y="87.8" width="100" height="8.8" fill="{band}"/>'
                 + f'<path d="M0 87.8L100 87.8M0 96.6L100 96.6" stroke="{dunkel}" stroke-width=".9"/>'
                 + baeume + schnee + '</g>'
                 + _pfad(SCHULTER, "none"))
        oben = (f'<path d="M42.2 78.6Q50 87.6 57.8 78.6" fill="none" stroke="{dunkel}" '
                f'stroke-width="3.6" stroke-linecap="round"/>')
        return unten, oben
    if art == "pulli_hemd":              # Pulli mit Rundhals, darunter ein Hemd mit Kragen
        grund = farbe or "#3f7d4e"
        hemd = farbe2 or "#fbfbf8"
        dunkel = mische(grund, "#000000", 0.25)
        unten = (_pfad(SCHULTER, grund)
                 + _pfad("M42 78.8L58 78.8L56.6 84.6Q50 87.4 43.4 84.6Z", hemd, linie=False))
        oben = (f'<path d="M40.6 79.4Q50 91.4 59.4 79.4" fill="none" stroke="{dunkel}" '
                f'stroke-width="3.2" stroke-linecap="round"/>'
                + _pfad("M42.2 76.6L49.6 83L43.2 88.2L39.8 81.2Z", hemd)
                + _pfad("M57.8 76.6L50.4 83L56.8 88.2L60.2 81.2Z", hemd))
        return unten, oben
    if art == "pullover":                # schlichter Pullover mit Rundhals und Rippbündchen
        grund = farbe or "#8b9097"
        dunkel = mische(grund, "#000000", 0.22)
        unten = (_pfad(SCHULTER, grund)
                 + f'<path d="M24 92C25.6 98 26.4 106 26.6 114M76 92C74.4 98 73.6 106 73.4 114" '
                   f'fill="none" stroke="{dunkel}" stroke-width="1.2" stroke-linecap="round"/>')
        oben = (f'<path d="M41.4 79.4Q50 88.8 58.6 79.4" fill="none" stroke="{dunkel}" '
                f'stroke-width="3.2" stroke-linecap="round"/>')
        return unten, oben
    if art == "pulli_streifen":          # Pullover mit einem weißen und einem roten Querstreifen
        grund = farbe or "#2a9d8f"
        dunkel = mische(grund, "#000000", 0.22)
        rot = farbe2 or "#d7322b"
        unten = (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + _pfad(SCHULTER, grund, linie=False)
                 + f'<g clip-path="url(#{clip})">'
                 + '<rect x="0" y="89.6" width="100" height="4.4" fill="#fbfbf8"/>'
                 + f'<rect x="0" y="94" width="100" height="4.4" fill="{rot}"/>'
                 + '</g>'
                 + _pfad(SCHULTER, "none"))
        oben = (f'<path d="M41.4 79.4Q50 88.8 58.6 79.4" fill="none" stroke="{dunkel}" '
                f'stroke-width="3.2" stroke-linecap="round"/>')
        return unten, oben
    if art == "cardigan":                # offene Strickjacke mit Knöpfen über einem hellen Shirt
        grund = farbe or "#d8c3a0"
        shirt = farbe2 or "#fbfbf8"
        dunkel = mische(grund, "#000000", 0.25)
        links = "M5 114C7 90 25 79.8 40 78.5L42.4 79.2C43.4 90 44.8 102 45.6 114Z"
        rechts = "M95 114C93 90 75 79.8 60 78.5L57.6 79.2C56.6 90 55.2 102 54.4 114Z"
        knoepfe = "".join(f'<circle cx="{x:.1f}" cy="{y}" r="1.5" fill="#8a6a45" class="l"/>'
                          for x, y in ((42, 86.4), (42.7, 93.2), (43.4, 100)))
        unten = (_pfad(SCHULTER, shirt)
                 + '<path d="M43.4 79.6Q50 86.4 56.6 79.6" fill="none" stroke="#c9c9c3" stroke-width="1.3"/>'
                 + _pfad(links, grund) + _pfad(rechts, grund)
                 + f'<path d="M41.4 80.4C42.4 91 43.6 102.4 44.4 113.6M58.6 80.4C57.6 91 56.4 102.4 55.6 113.6" '
                   f'fill="none" stroke="{dunkel}" stroke-width="1.1"/>'
                 + f'<path d="M24 92C25.6 98 26.4 106 26.6 114M76 92C74.4 98 73.6 106 73.4 114" '
                   f'fill="none" stroke="{dunkel}" stroke-width="1.1" stroke-linecap="round"/>'
                 + knoepfe)
        return unten, ""
    if art == "pullunder":               # ärmelloser Pullunder mit V-Ausschnitt über einer Bluse
        grund = farbe or "#c2c6cb"
        hemd = farbe2 or "#fbfbf8"
        dunkel = mische(grund, "#000000", 0.22)
        koerper = ("M23.6 114C24.2 102 26 94 29.2 88.4C32.2 84.2 35.8 81 39.6 78.8L42.4 78.8"
                   "L50 95.6L57.6 78.8L60.4 78.8C64.2 81 67.8 84.2 70.8 88.4C74 94 75.8 102 76.4 114Z")
        unten = (_pfad(SCHULTER, hemd)
                 + _pfad(koerper, grund)
                 + f'<path d="M43.8 80.2L50 92.4L56.2 80.2" fill="none" stroke="{dunkel}" '
                   f'stroke-width="2.2" stroke-linejoin="round"/>'
                 + f'<path d="M29.6 91.6C32.4 87.4 35.6 84.4 39.4 82M70.4 91.6C67.6 87.4 64.4 84.4 60.6 82" '
                   f'fill="none" stroke="{dunkel}" stroke-width="1.6" stroke-linecap="round"/>'
                 + f'<path d="M50 85L50 92" stroke="#c9c9c3" stroke-width="1"/>')
        oben = (_pfad("M42.2 76.6L49.6 83L43.2 88.2L39.8 81.2Z", hemd)
                + _pfad("M57.8 76.6L50.4 83L56.8 88.2L60.2 81.2Z", hemd))
        return unten, oben
    if art == "top":                     # ärmelloses Top mit schmalen Trägern, Schultern frei
        grund = farbe or "#8b9097"
        haut_t = haut or "#f6d4ba"
        koerper = ("M27 114C27.6 102 29 94 31.6 88.6C33.6 85.2 36.6 82.6 38.8 79.4"
                   "L42.6 79.4C43 84 45.8 88.4 50 88.4C54.2 88.4 57 84 57.4 79.4"
                   "L61.2 79.4C63.4 82.6 66.4 85.2 68.4 88.6C71 94 72.4 102 73 114Z")
        unten = (_pfad(SCHULTER, haut_t)
                 + _pfad(koerper, grund)
                 + f'<path d="M43.4 81.6C44.6 85.4 47 87.4 50 87.4C53 87.4 55.4 85.4 56.6 81.6" fill="none" '
                   f'stroke="{mische(grund, "#000000", 0.25)}" stroke-width="1.2"/>')
        return unten, ""
    if art == "sport":                   # Sport-Tanktop mit breiten Trägern und farbigem Rand
        grund = farbe or "#2a9d8f"
        rand = farbe2 or "#f4f4f4"
        haut_t = haut or "#f6d4ba"
        koerper = ("M25.4 114C26 101 28 93.4 31.4 88.6C33.8 85.4 35.6 82.4 36.4 79L44 79"
                   "C44.6 84 46.8 87.2 50 87.2C53.2 87.2 55.4 84 56 79L63.6 79"
                   "C64.4 82.4 66.2 85.4 68.6 88.6C72 93.4 74 101 74.6 114Z")
        unten = (_pfad(SCHULTER, haut_t)
                 + _pfad(koerper, grund)
                 + f'<path d="M44.9 80.2C45.6 84.4 47.6 86.1 50 86.1C52.4 86.1 54.4 84.4 55.1 80.2'
                   f'M37.6 80C36.8 83.2 35 86.2 32.6 89.4C29.2 94 27.4 101 26.8 114'
                   f'M62.4 80C63.2 83.2 65 86.2 67.4 89.4C70.8 94 72.6 101 73.2 114" fill="none" '
                   f'stroke="{rand}" stroke-width="1.7" stroke-linecap="round"/>')
        return unten, ""
    if art == "jacke_offen":             # offene Jacke mit Neon-Kanten über einem dunklen Shirt
        jacke = farbe or "#232327"
        neon = farbe2 or "#c6f31c"
        shirt = mische(jacke, "#000000", 0.45)
        links = "M5 114C7 90 25 79.8 40 78.5L42.8 79.4L44.4 114Z"
        rechts = "M95 114C93 90 75 79.8 60 78.5L57.2 79.4L55.6 114Z"
        unten = (_pfad(SCHULTER, shirt)
                 + f'<path d="M44.2 79.6Q50 85.4 55.8 79.6" fill="none" stroke="{mische(shirt, "#ffffff", 0.25)}" '
                   f'stroke-width="1.2"/>'
                 + f'<defs><clipPath id="{clip}"><path d="{links}"/><path d="{rechts}"/></clipPath></defs>'
                 + _pfad(links, jacke, linie=False) + _pfad(rechts, jacke, linie=False)
                 + f'<g clip-path="url(#{clip})">'
                   f'<path d="M0 90.5C20 87.5 34 91 50 91C66 91 80 87.5 100 90.5" fill="none" stroke="{neon}" '
                   f'stroke-width="2.2"/>'
                   f'<path d="M9 114L17.5 92M91 114L82.5 92" fill="none" stroke="{neon}" stroke-width="2.2"/></g>'
                 + f'<path d="M42.8 79.8L44.2 113.6M57.2 79.8L55.8 113.6" fill="none" stroke="{neon}" '
                   f'stroke-width="1.5"/>'
                 + _pfad(links, "none") + _pfad(rechts, "none"))
        oben = (_pfad("M40.4 76.6L43.4 79.2L42.4 85L37.2 82.6Z", jacke)
                + _pfad("M59.6 76.6L56.6 79.2L57.6 85L62.8 82.6Z", jacke)
                + f'<path d="M40.8 77.2L37.8 82.4M59.2 77.2L62.2 82.4" stroke="{neon}" stroke-width="1.1" '
                  f'stroke-linecap="round"/>')
        return unten, oben
    if art == "netz":                    # Netzoberteil über einem Sport-BH, Haut scheint durch
        netz = farbe or "#d42a2a"
        bh = farbe2 or "#8b8f96"
        haut_t = haut or "#f6d4ba"
        bh_form = ("M29.6 114C29.8 104 30.8 96 33 90.4C34.8 86.4 37.4 82.4 38.8 79.6L43.4 79.6"
                   "C44.4 85.4 46.8 88.2 50 88.2C53.2 88.2 55.6 85.4 56.6 79.6L61.2 79.6"
                   "C62.6 82.4 65.2 86.4 67 90.4C69.2 96 70.2 104 70.4 114Z")
        linien = "".join(f'<path d="M{x} 70L{x + 46} 116M{x + 46} 70L{x} 116" fill="none"/>'
                         for x in range(-46, 104, 4))
        unten = (_pfad(SCHULTER, haut_t)
                 + _pfad(bh_form, bh)
                 + _pfad("M30 106.5C42 104.6 58 104.6 70 106.5L70.4 114L29.6 114Z", mische(bh, "#000000", 0.2))
                 + f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + f'<g clip-path="url(#{clip})" stroke="{netz}" stroke-width="0.75" stroke-opacity=".95">{linien}</g>'
                 + _pfad(SCHULTER, "none")
                 + f'<path d="M41.5 79.2Q50 87.6 58.5 79.2" fill="none" stroke="{netz}" stroke-width="2.4" '
                   f'stroke-linecap="round"/>')
        return unten, ""
    if art == "sakko_aermellos":         # ärmelloses Sakko mit Revers und tiefem V, Schultern frei
        sakko = farbe or "#fbfbf8"
        haut_t = haut or "#f6d4ba"
        revers = mische(sakko, "#000000", 0.07)
        naht = mische(sakko, "#000000", 0.28)
        koerper = ("M27.4 114C27.8 101 29.4 93 31.8 88C33.8 84 36.6 81 40 79.2L43 79L50 101L57 79L60 79.2"
                   "C63.4 81 66.2 84 68.2 88C70.6 93 72.2 101 72.6 114Z")
        unten = (_pfad(SCHULTER, haut_t)
                 + _pfad(koerper, sakko)
                 + _pfad("M43 79L38.4 85.8L42.2 87.8L39.8 90.8L49.2 102.4L50 101Z", revers)
                 + _pfad("M57 79L61.6 85.8L57.8 87.8L60.2 90.8L50.8 102.4L50 101Z", revers)
                 + f'<path d="M50 102L50 114" stroke="{naht}" stroke-width="1.1"/>'
                 + "".join(f'<circle cx="50" cy="{y}" r="1.45" fill="{naht}"/>' for y in (105.5, 111.5)))
        return unten, ""
    if art == "ringel":                  # quer gestreiftes Shirt (Bretagne-Streifen)
        streifen_farbe = farbe or "#2468c9"
        grund = farbe2 or "#fbfbf8"
        streifen = "".join(f'<rect x="0" y="{y:.1f}" width="100" height="2.5" fill="{streifen_farbe}"/>'
                           for y in (83.6, 88.6, 93.6, 98.6, 103.6, 108.6))
        unten = (f'<defs><clipPath id="{clip}"><path d="{SCHULTER}"/></clipPath></defs>'
                 + _pfad(SCHULTER, grund, linie=False)
                 + f'<g clip-path="url(#{clip})">{streifen}</g>'
                 + _pfad(SCHULTER, "none")
                 + f'<path d="M41.5 79.2Q50 87.6 58.5 79.2" fill="none" stroke="{streifen_farbe}" '
                   f'stroke-width="2.4" stroke-linecap="round"/>')
        return unten, ""
    # einfaches Shirt
    grund = farbe or KLEIDUNG
    shirt = (_pfad(SCHULTER, grund)
             + f'<path d="M41.5 79.2Q50 87.6 58.5 79.2" fill="none" '
               f'stroke="{mische(grund, "#000000", 0.3)}" stroke-width="1.6"/>')
    if aufdruck:                         # Buchstaben auf der Brust
        if aufdruck_farbe == "bunt":     # jeder Buchstabe in einer anderen Farbe
            inhalt = "".join(f'<tspan fill="{AUFDRUCK_BUNT[i % len(AUFDRUCK_BUNT)]}">{b}</tspan>'
                             for i, b in enumerate(aufdruck))
            schrift = "#ffffff"
        else:
            hell = _helligkeit(grund) < 0.55
            schrift = _farbe(aufdruck_farbe, FARBEN, "#ffffff" if hell else "#1d1b18")
            inhalt = aufdruck
        shirt += (f'<text x="50" y="96.4" text-anchor="middle" font-family="Arial Black, Arial, '
                  f'Helvetica, sans-serif" font-weight="900" font-size="8.6" fill="{schrift}" '
                  f'textLength="{min(24, 6.2 * len(aufdruck)):.1f}" lengthAdjust="spacingAndGlyphs">'
                  f'{inhalt}</text>')
    return shirt, ""


def _helligkeit(farbe: str) -> float:
    """Wahrgenommene Helligkeit 0..1 einer Hex-Farbe."""
    f = farbe.lstrip("#")
    r, g, b = (int(f[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.299 * r + 0.587 * g + 0.114 * b


def _hals(schatten: str) -> str:
    return _pfad("M43.5 62L43.5 80Q50 84.5 56.5 80L56.5 62Z", schatten)


def _kopf(haut: str) -> str:
    return (f'<ellipse cx="33.8" cy="49.5" rx="3.3" ry="5.2" fill="{haut}" class="l"/>'
            f'<ellipse cx="66.2" cy="49.5" rx="3.3" ry="5.2" fill="{haut}" class="l"/>'
            f'<ellipse cx="50" cy="47" rx="16.5" ry="19.5" fill="{haut}" class="l"/>')


def _haare_hinten(frisur: str, farbe: str) -> str:
    """Haare HINTER Kopf und Schultern (Volumen langer Frisuren)."""
    if frisur == "lang":         # eine Fläche hinter Kopf und Hals, läuft hinter den Schultern weiter
        return _pfad("M25.5 104C22.5 76 23.5 40 50 25.4C76.5 40 77.5 76 74.5 104Z", farbe)
    if frisur == "wellen_lang":  # lange, wellige Haare bis über die Schultern
        links = [(35.6, 30.4), (29.6, 39), (26.4, 49.6), (25.6, 61), (24.8, 72.6), (25.6, 84), (25, 96)]
        rechts = [(75, 96), (74.4, 84), (75.2, 72.6), (74.4, 61), (73.6, 49.6), (70.4, 39), (64.4, 30.4)]
        d = ("M50 25.4L35.6 30.4" + _welle(links, (50, 62), 3.4) + "L25.4 104L74.6 104L75 96"
             + _welle(rechts, (50, 62), 3.4) + "Z")
        dunkler = mische(farbe, "#000000", 0.25)
        striche = "".join(f'<path d="{s}" fill="none" stroke="{dunkler}" stroke-width="1.2" stroke-linecap="round"/>'
                          for s in ("M30.6 64C28.4 68 31.4 72 29.4 76.4C27.6 80.4 30.4 84 28.8 88",
                                    "M69.4 64C71.6 68 68.6 72 70.6 76.4C72.4 80.4 69.6 84 71.2 88"))
        return _pfad(d, farbe) + striche
    if frisur == "pixie_lang":   # längerer Pixie: reicht hinten bis knapp unters Kinn
        return _pfad("M30.4 70.4C26.4 54 28 33 50 25.6C72 33 73.6 54 69.6 70.4"
                     "C66.2 72.4 63.4 71 62.6 67.6L37.4 67.6C36.6 71 33.8 72.4 30.4 70.4Z", farbe)
    if frisur == "bob_kurz":     # Bob, endet etwa auf Kinnhöhe
        return _pfad("M29.8 60.4C26.6 48 28 30.6 50 25C72 30.6 73.4 48 70.2 60.4"
                     "C66 62.8 62.6 61.2 62 57.4L38 57.4C37.4 61.2 34 62.8 29.8 60.4Z", farbe)
    if frisur == "bob":
        return _pfad("M29.5 66.5C26 52 27.5 31 50 25C72.5 31 74 52 70.5 66.5"
                     "C66 69 62.5 67 62 63L38 63C37.5 67 34 69 29.5 66.5Z", farbe)
    if frisur == "mittellang":   # endet knapp über den Schultern, auch hinter dem Hals
        return _pfad("M29.2 75.5C25.8 57 27.4 32 50 25.5C72.6 32 74.2 57 70.8 75.5"
                     "C63.5 78.8 36.5 78.8 29.2 75.5Z", farbe)
    if frisur == "mittellang_kurz":   # wie mittellang, endet aber etwas höher
        return _pfad("M29.4 69.4C26.2 53.4 27.6 32 50 25.5C72.4 32 73.8 53.4 70.6 69.4"
                     "C63.5 72.6 36.5 72.6 29.4 69.4Z", farbe)
    if frisur == "locken_lang":  # lockige Mähne bis auf die Schultern
        rand = [(27.6, 76), (25.4, 68.4), (24.6, 60.4), (25.2, 52.2), (27, 44.2), (30.2, 37), (34.6, 31),
                (72.4, 76), (74.6, 68.4), (75.4, 60.4), (74.8, 52.2), (73, 44.2), (69.8, 37), (65.4, 31),
                (33.6, 80), (66.4, 80)]
        teile = [f'<circle cx="{x}" cy="{y}" r="6" fill="{farbe}" class="l"/>' for x, y in rand]
        teile.append(_pfad("M28.6 77C26.4 58 27.6 34 50 27C72.4 34 73.6 58 71.4 77"
                           "C64 82 36 82 28.6 77Z", farbe, linie=False))
        return "".join(teile)
    if frisur == "locken_kinn":  # Locken bis etwa zum Kinn, hinten kürzer als locken_mittel
        def y(v):
            return round(31 + (v - 31) * 0.8, 1)
        rand = [(31, 72), (28.4, 65.4), (27.2, 58.2), (27.4, 50.8), (29, 43.6), (31.8, 37), (36, 31.4),
                (69, 72), (71.6, 65.4), (72.8, 58.2), (72.6, 50.8), (71, 43.6), (68.2, 37), (64, 31.4),
                (37.4, 74.4), (62.6, 74.4)]
        teile = [f'<circle cx="{px}" cy="{y(py)}" r="5.4" fill="{farbe}" class="l"/>' for px, py in rand]
        teile.append(_pfad(f"M30.6 {y(72)}C28.4 {y(55)} 29.6 {y(34)} 50 {y(28)}C70.4 {y(34)} 71.6 {y(55)} "
                           f"69.4 {y(72)}C63.5 {y(76.6)} 36.5 {y(76.6)} 30.6 {y(72)}Z", farbe, linie=False))
        return "".join(teile)
    if frisur == "locken_mittel":  # Locken bis knapp unters Kinn, über den Schultern
        rand = [(31, 72), (28.4, 65.4), (27.2, 58.2), (27.4, 50.8), (29, 43.6), (31.8, 37), (36, 31.4),
                (69, 72), (71.6, 65.4), (72.8, 58.2), (72.6, 50.8), (71, 43.6), (68.2, 37), (64, 31.4),
                (37.4, 74.4), (62.6, 74.4)]
        teile = [f'<circle cx="{x}" cy="{y}" r="5.4" fill="{farbe}" class="l"/>' for x, y in rand]
        teile.append(_pfad("M30.6 72C28.4 55 29.6 34 50 28C70.4 34 71.6 55 69.4 72"
                           "C63.5 76.6 36.5 76.6 30.6 72Z", farbe, linie=False))
        return "".join(teile)
    if frisur == "mittelscheitel":
        return _pfad("M31 60C28.5 47 30 32 50 26C70 32 71.5 47 69 60"
                     "C66 61.5 63.5 60 63 57L37 57C36.5 60 34 61.5 31 60Z", farbe)
    return ""


def _haare_vorne(frisur: str, farbe: str, name: str) -> str:
    """Haare VOR dem Kopf: Ansatz, Pony, Seitensträhnen."""
    dunkler = mische(farbe, "#000000", 0.25)
    if frisur == "kurz":
        v = _variante(name, 3)
        if v == 0:      # Seitenscheitel links
            d = ("M33.2 50C31 35 38.5 26.5 50.5 26.5C62.5 26.5 69.5 35 66.8 50"
                 "C65.8 44 64 40.5 60.5 38.6C55 36.8 46.5 37.8 40.6 35.6C37.6 38.6 35 43 33.2 50Z")
            strich = "M40.6 35.6C43.5 32.5 47.5 30.5 52 29.6"
        elif v == 1:    # Seitenscheitel rechts
            d = ("M66.8 50C69 35 61.5 26.5 49.5 26.5C37.5 26.5 30.5 35 33.2 50"
                 "C34.2 44 36 40.5 39.5 38.6C45 36.8 53.5 37.8 59.4 35.6C62.4 38.6 65 43 66.8 50Z")
            strich = "M59.4 35.6C56.5 32.5 52.5 30.5 48 29.6"
        else:           # kurz, leicht hochgestellt
            d = ("M33.2 50C31 34 37.5 24.5 50 24C62.5 24.5 69 34 66.8 50"
                 "C65.5 43.5 63 39.5 58.5 38C53 36.4 47 36.4 41.5 38C37 39.5 34.5 43.5 33.2 50Z")
            strich = "M43 30.5C46.5 28.5 53.5 28.5 57 30.5"
        return _pfad(d, farbe) + f'<path d="{strich}" fill="none" stroke="{dunkler}" stroke-width="1.4" stroke-linecap="round"/>'
    if frisur in ("zopf", "zoepfe", "pferdeschwanz", "dutt", "manbun"):
        return (_pfad("M33.2 49C31 35 38 26.3 50 26.3C62 26.3 69 35 66.8 49"
                      "C65 41.5 59.5 36.8 50 36.4C40.5 36.8 35 41.5 33.2 49Z", farbe)
                + f'<path d="M50 26.8C49 30 48.4 33 48.3 36.3" fill="none" stroke="{dunkler}" '
                  f'stroke-width="1.3" stroke-linecap="round"/>')
    if frisur == "bob_kurz":
        return (_pfad("M33.6 45C33.4 33 40.5 27 50 27C59.5 27 66.6 33 66.4 45"
                      "C60 41.8 40 41.8 33.6 45Z", farbe)
                + _pfad("M33.7 42C29.6 47.4 29.4 54.6 32.2 58.8L37.8 57.6C36.4 53.2 36.2 48.4 37.4 43.5Z", farbe)
                + _pfad("M66.3 42C70.4 47.4 70.6 54.6 67.8 58.8L62.2 57.6C63.6 53.2 63.8 48.4 62.6 43.5Z", farbe))
    if frisur == "bob":
        return (_pfad("M33.6 45C33.4 33 40.5 27 50 27C59.5 27 66.6 33 66.4 45"
                      "C60 41.8 40 41.8 33.6 45Z", farbe)
                + _pfad("M33.7 42C31.5 51 31.6 59 33.2 64.5L38 63.4C36.4 57 36.2 50 37.4 43.5Z", farbe)
                + _pfad("M66.3 42C68.5 51 68.4 59 66.8 64.5L62 63.4C63.6 57 63.8 50 62.6 43.5Z", farbe))
    if frisur in ("lang", "wellen_lang"):   # Mittelscheitel, nur der Haaransatz liegt vorn
        return (_pfad("M33.4 48C31.6 35 38.5 26.3 50 26.3C61.5 26.3 68.4 35 66.6 48"
                      "C64.6 41 58.6 37.2 51.2 36.8C50.6 34.2 50.2 31.6 50 29.6"
                      "C49.8 31.6 49.4 34.2 48.8 36.8C41.4 37.2 35.4 41 33.4 48Z", farbe))
    if frisur == "pixie":        # kurzer Damenschnitt: seitlicher Pony, weiche Spitzen über den Ohren
        return (_pfad("M34.6 59.4C29 52 28.6 39.6 34 32.4C38.2 26.8 44 24.4 50.4 24.4"
                      "C58.6 24.6 65 29 68 35.6C70.8 42 70.4 50.6 66.6 58.2"
                      "C65.6 54.6 64.8 51.4 64.6 48.2C64.2 44.6 62.6 41.8 60 40.4"
                      "C57.4 43.6 52 45.4 46.6 45.6C42.6 45.8 39.6 46.6 38.2 49"
                      "C37 52 36.4 55.4 34.6 59.4Z", farbe)
                + f'<path d="M60.4 29.4C57.4 35.4 51.6 40.2 44 42.6" fill="none" stroke="{dunkler}" '
                  f'stroke-width="1.3" stroke-linecap="round"/>'
                + f'<path d="M32.8 44.6C32.4 48.6 32.8 52.4 34 55.6M67.2 44.6C67.6 48.6 67.2 52.4 66 55.6" '
                  f'fill="none" stroke="{dunkler}" stroke-width="1.1" stroke-linecap="round"/>')
    if frisur == "pixie_lang":   # wie pixie, die Seiten reichen bis knapp unters Kinn
        return (_pfad("M33.4 70.4C27.8 58 28 40 34 32.4C38.2 26.8 44 24.4 50.4 24.4"
                      "C58.6 24.6 65 29 68 35.6C71.6 44 71.6 58 66.6 70.4"
                      "C65 63.6 64.4 57 64.6 50.6C64.2 45 62.6 41.8 60 40.4"
                      "C57.4 43.6 52 45.4 46.6 45.6C42.6 45.8 39.6 46.6 38.2 49"
                      "C36.4 55.4 35.8 63 33.4 70.4Z", farbe)
                + f'<path d="M60.4 29.4C57.4 35.4 51.6 40.2 44 42.6" fill="none" stroke="{dunkler}" '
                  f'stroke-width="1.3" stroke-linecap="round"/>'
                + f'<path d="M32 48C31.4 54.6 32 61 33.8 66M68 48C68.6 54.6 68 61 66.2 66" '
                  f'fill="none" stroke="{dunkler}" stroke-width="1.1" stroke-linecap="round"/>')
    if frisur == "foehn":        # Seitenscheitel, Pony in einer großen Welle zur Seite gefönt
        heller = mische(farbe, "#ffffff", 0.25)
        teile = (_pfad("M27.6 62.4C23.4 49 24.6 28.6 50 20.8C75.4 28.6 76.6 49 72.4 62.4"
                       "C70.6 64.8 66.6 65.2 64.2 62.8C63.4 57 63.8 52 64.2 48.6"
                       "C60.6 42.4 55.6 38.6 49.4 37.6C44.4 36.8 39.8 38.6 37.2 41.4"
                       "C35.6 43.4 35.2 45.6 35.6 47.6C36.2 52.4 36.6 57.6 35.8 62.8"
                       "C33.4 65.2 29.4 64.8 27.6 62.4Z", farbe)
                 + f'<path d="M41.6 23.6C40.6 26.2 40.2 28.6 40.4 31" fill="none" stroke="{dunkler}" '
                   f'stroke-width="1.4" stroke-linecap="round"/>'
                 + f'<path d="M44.6 27.4C51.4 25.6 59.4 27.8 64.2 33.4" fill="none" stroke="{heller}" '
                   f'stroke-width="2" stroke-linecap="round"/>'
                 + f'<path d="M30 52.6C29.6 56 30.2 58.8 31.6 61" fill="none" stroke="{dunkler}" '
                   f'stroke-width="1.2" stroke-linecap="round"/>'
                 + f'<path d="M70 52.6C70.4 56 69.8 58.8 68.4 61" fill="none" stroke="{dunkler}" '
                   f'stroke-width="1.2" stroke-linecap="round"/>')
        if _variante(name, 2):   # Scheitel auf der anderen Seite
            teile = f'<g transform="translate(100 0) scale(-1 1)">{teile}</g>'
        return teile
    if frisur == "licht":        # lichtes Haar: Kranz über den Ohren, oben nur ein paar Strähnen
        strich = mische(farbe, "#000000", 0.12)
        return ('<ellipse cx="45" cy="33.2" rx="5" ry="2.3" fill="#ffffff" fill-opacity=".5" '
                'transform="rotate(-22 45 33.2)"/>'
                + _pfad("M33 56.4C30.2 50 30.4 43 33.8 36.6C35.8 38.6 37 41 37.4 43.6"
                        "C36.4 47.4 36 51.6 36.8 55.4Z", farbe)
                + _pfad("M67 56.4C69.8 50 69.6 43 66.2 36.6C64.2 38.6 63 41 62.6 43.6"
                        "C63.6 47.4 64 51.6 63.2 55.4Z", farbe)
                + "".join(f'<path d="{d}" fill="none" stroke="{strich}" stroke-width="2" '
                          f'stroke-linecap="round"/>'
                          for d in ("M37.4 36.6C42 31.2 50 29.6 57.4 31.6",
                                    "M39.6 39.4C44.8 34.8 52.4 33.8 60.8 36",
                                    "M44 29.4C49 27.6 54.6 27.8 59.6 30.4")))
    if frisur == "licht":        # lichtes Haar: Kranz über den Ohren, oben nur ein paar Strähnen
        return ('<ellipse cx="45" cy="33.2" rx="5" ry="2.3" fill="#ffffff" fill-opacity=".5" '
                'transform="rotate(-22 45 33.2)"/>'
                + _pfad("M33.4 54.2C31.6 48.6 31.8 42.6 34.6 37.4C36 39.6 36.8 41.4 37.2 43.6"
                        "C36.4 46.8 36 50.4 36.6 53.8Z", farbe)
                + _pfad("M66.6 54.2C68.4 48.6 68.2 42.6 65.4 37.4C64 39.6 63.2 41.4 62.8 43.6"
                        "C63.6 46.8 64 50.4 63.4 53.8Z", farbe)
                + "".join(f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="1.5" '
                          f'stroke-linecap="round"/>'
                          for d in ("M37.6 36.4C42 31.4 50 29.6 57.6 31.4",
                                    "M39.4 39.2C44.6 34.6 52.2 33.4 60.6 35.6",
                                    "M43.4 29.6C48.4 27.6 54.4 27.8 59.4 30.2")))
    if frisur in ("mittellang", "mittellang_kurz"):   # Seitenscheitel, ohne Strähnen im Gesicht
        return (_pfad("M33.3 49C31.3 35.5 38.5 26.3 50 26.3C61.5 26.3 68.7 35.5 66.7 49"
                      "C65.6 43 62 38.6 56.5 37.4C50.5 36.6 44 38.6 39.6 36"
                      "C36.6 39.5 34.4 43.5 33.3 49Z", farbe))
    if frisur == "mittelscheitel":
        return (_pfad("M50 27.2C41.5 26.6 34 32 32.6 50.5C34.6 44.6 38 40.2 42.6 38.2"
                      "C46.4 36.4 49.2 33 50 28.8Z", farbe)
                + _pfad("M50 27.2C58.5 26.6 66 32 67.4 50.5C65.4 44.6 62 40.2 57.4 38.2"
                        "C53.6 36.4 50.8 33 50 28.8Z", farbe)
                + _pfad("M32.8 48C31.6 52.5 31.8 56.5 33 59.5L37 58.5C36 55.5 36 52 36.8 49Z", farbe)
                + _pfad("M67.2 48C68.4 52.5 68.2 56.5 67 59.5L63 58.5C64 55.5 64 52 63.2 49Z", farbe))
    if frisur == "mittel_mann":  # Seitenscheitel, Pony schräg, über den Ohren fransig
        return (_pfad("M30.8 57.6C28.8 47.6 29.4 37.6 34.6 31.2C38.8 26.2 44.4 24.6 50.6 24.8"
                      "C57 24.6 62.6 26.4 66.2 31.6C70.8 38 71.2 47.6 69.2 57.6"
                      "L67.2 55.4L65.8 58.2L64.6 54.6C65.2 51.6 65 48.6 64.2 46.4"
                      "C63.2 42.6 60.8 40.6 57.6 40C51.8 39.2 45.4 40.4 40.2 36.8"
                      "C37.4 40 35.8 43.6 35.6 47.4C35.2 49.8 35.2 52.2 35.4 54.6"
                      "L34.2 58.2L32.8 55.4Z", farbe)
                + f'<path d="M40.4 36.8C43.4 33 47.6 30.4 52.6 29.2" fill="none" stroke="{dunkler}" '
                  f'stroke-width="1.3" stroke-linecap="round"/>')
    if frisur == "locken_mann":  # mittellange Locken, über die Ohren, gewellter Rand
        return _locken_mann(farbe)
    if frisur in ("locken", "locken_lang", "locken_mittel", "locken_kinn"):
        punkte = [(34.8, 44), (35.6, 37.2), (39.6, 31.4), (45, 27.8), (50.6, 26.6),
                  (56.2, 27.8), (61.2, 31.4), (64.6, 37.2), (65.4, 44)]
        teile = [_pfad("M34 47C33 34 40 27.5 50 27.5C60 27.5 67 34 66 47"
                       "C63 41 58 38.5 50 38.2C42 38.5 37 41 34 47Z", farbe)]
        teile += [f'<circle cx="{x}" cy="{y}" r="4.6" fill="{farbe}" class="l"/>' for x, y in punkte]
        teile += [f'<circle cx="{x}" cy="{y + 4.2}" r="3.6" fill="{farbe}"/>'
                  for x, y in punkte[2:-2]]
        return "".join(teile)
    if frisur == "struwwel":     # wilde, abstehende Haare
        d = ("M33.2 50L28.6 44.6L31.4 39.4L25.6 34L32.8 31.4L30.4 24.2L38.6 25.8L39.4 17.8"
             "L45.8 23.4L50 14.8L54.2 23.4L60.6 17.8L61.4 25.8L69.6 24.2L67.2 31.4L74.4 34"
             "L68.6 39.4L71.4 44.6L66.8 50C65.6 44 62.8 40 58 38.2C53 36.6 47 36.6 42 38.2"
             "C37.2 40 34.4 44 33.2 50Z")
        return _pfad(d, farbe)
    if frisur == "glatze":
        return ('<ellipse cx="44.5" cy="33.5" rx="5.2" ry="2.4" fill="#ffffff" '
                'fill-opacity=".55" transform="rotate(-22 44.5 33.5)"/>')
    return ""


def _welle(punkte: list[tuple[float, float]], mitte: tuple[float, float], b: float) -> str:
    """Pfadstück durch die Punkte; jeder Abschnitt wölbt sich um b von der Mitte weg."""
    d = ""
    for (x1, y1), (x2, y2) in zip(punkte, punkte[1:]):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = mx - mitte[0], my - mitte[1]
        laenge = math.hypot(nx, ny) or 1
        d += f"Q{mx + nx / laenge * b:.1f} {my + ny / laenge * b:.1f} {x2:.1f} {y2:.1f}"
    return d


def _locken_mann(farbe: str, unten: float = 55.0) -> str:
    """Mittellange Locken für Männer: gewellte Außenkontur bis über die Ohren,
    gewellter Pony, ein paar dunklere Lockenbögen."""
    cx, cy, rx, ry, n = 50, 46.5, 19.0, 22.0, 13
    t0 = math.pi - math.asin((unten - cy) / ry)
    t1 = 2 * math.pi + math.asin((unten - cy) / ry)
    aussen = [(cx + rx * math.cos(t0 + (t1 - t0) * i / n), cy + ry * math.sin(t0 + (t1 - t0) * i / n))
              for i in range(n + 1)]
    xr, xl = 63.8, 36.2
    pony = [(xr - 0.6, 43.6), (58.6, 40.8), (53.6, 41.6), (48.4, 40.8), (43.2, 41.8), (xl + 0.6, 43.6)]
    d = (f"M{aussen[0][0]:.1f} {aussen[0][1]:.1f}" + _welle(aussen, (cx, cy), 3.4)
         + f"Q{xr + 2:.1f} {unten + 1.6:.1f} {xr:.1f} {unten - 0.6:.1f}"
         + f"C{xr + 0.8:.1f} 51 {xr + 0.8:.1f} 47 {xr - 0.6:.1f} 43.6"
         + _welle(pony, (50, 30), 2.4)
         + f"C{xl - 0.8:.1f} 47 {xl - 0.8:.1f} 51 {xl:.1f} {unten - 0.6:.1f}"
         + f"Q{xl - 2:.1f} {unten + 1.6:.1f} {aussen[0][0]:.1f} {aussen[0][1]:.1f}Z")
    dunkler = mische(farbe, "#000000", 0.3)
    boegen = "".join(
        f'<path d="M{x} {y}c{1.6 * r} -2.2 {4.2 * r} -1.6 {4.4 * r} 0.6" fill="none" '
        f'stroke="{dunkler}" stroke-width="1.2" stroke-linecap="round"/>'
        for x, y, r in [(39.5, 33.5, 1), (47, 30.5, 1), (55, 31.2, 1), (60.5, 35.5, 1),
                        (33.4, 41.5, 1), (66.6, 41.5, -1), (32.8, 49, 1), (67.2, 49, -1)])
    return _pfad(d, farbe) + boegen


def _pferdeschwanz(farbe: str) -> str:
    """Kurzer, voller Pferdeschwanz, der hinten seitlich aus dem Kopf schaut."""
    dunkler = mische(farbe, "#000000", 0.22)
    return (_pfad("M61 31.5C67.5 27.6 75.6 30 78.2 37.4C80.6 44.6 77.6 52.4 71.6 56.6"
                  "C73.2 50.6 72.4 45.2 68.8 41.6C66.6 39.4 63.6 38 61 37.4Z", farbe)
            + f'<path d="M69.4 34.2C74 37 75.8 42.4 74.4 48.4" fill="none" stroke="{dunkler}" '
              f'stroke-width="1.3" stroke-linecap="round"/>'
            + '<rect x="62.4" y="30.4" width="4.6" height="7.6" rx="1.8" fill="#d7322b" class="l" '
              'transform="rotate(-30 64.7 34.2)"/>')


def _dutt(farbe: str) -> str:
    """Dutt oben auf dem Kopf (wird vor dem Haaransatz gezeichnet)."""
    dunkler = mische(farbe, "#000000", 0.22)
    return (f'<circle cx="50" cy="25.4" r="6.9" fill="{farbe}" class="l"/>'
            + f'<path d="M44.6 24.4C46.7 21.2 52.2 20.5 55.2 23M45.4 28.2C48.4 29.8 52.8 29.3 55.4 27" '
              f'fill="none" stroke="{dunkler}" stroke-width="1.3" stroke-linecap="round"/>'
            + '<path d="M44.8 29.4C47.9 31 52.1 31 55.2 29.4L54.7 31.9C51.9 33.2 48.1 33.2 45.3 31.9Z" '
              'fill="#d7322b" class="l"/>')


def _manbun(farbe: str) -> str:
    """Kleiner Männerdutt oben auf dem Hinterkopf, mit dunklem Haargummi."""
    dunkler = mische(farbe, "#000000", 0.25)
    return (f'<ellipse cx="50" cy="24.6" rx="6.2" ry="5.4" fill="{farbe}" class="l"/>'
            + f'<path d="M45.4 23.6C47.4 21 52.4 20.6 54.8 22.8" fill="none" stroke="{dunkler}" '
              f'stroke-width="1.2" stroke-linecap="round"/>'
            + '<path d="M45.6 28.2C48.4 29.6 51.6 29.6 54.4 28.2L54 30.4C51.4 31.4 48.6 31.4 46 30.4Z" '
              'fill="#3a3330" class="l"/>')


def _zopf(farbe: str) -> str:
    """Geflochtener Zopf, der über die rechte Schulter nach vorn fällt."""
    dunkler = mische(farbe, "#000000", 0.22)
    glieder = [(62.2, 61.5, 4.6, 5.4), (63.4, 69.5, 4.4, 5.2), (64.2, 77.3, 4.2, 5),
               (64.8, 84.8, 4, 4.8)]
    teile = []
    for x, y, rx, ry in glieder:
        teile.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{farbe}" class="l"/>')
        teile.append(f'<path d="M{x - rx + 1.2} {y - 1}Q{x} {y + 2.6} {x + rx - 1.2} {y - 1}" '
                     f'fill="none" stroke="{dunkler}" stroke-width="1.1" stroke-linecap="round"/>')
    # Haargummi und Spitze
    teile.append('<rect x="61.4" y="88.6" width="7" height="2.8" rx="1.2" fill="#d7322b" class="l"/>')
    teile.append(_pfad("M62.4 91.5C62 94.5 63.4 97.5 65 98.5C66.6 97.5 67.8 94.5 67.4 91.5Z", farbe))
    return "".join(teile)


def _zoepfe(farbe: str) -> str:
    """Zwei Zöpfe, die links und rechts über die Schultern fallen."""
    rechts = _zopf(farbe)
    links = f'<g transform="translate(100 0) scale(-1 1)">{rechts}</g>'
    return links + rechts


def _halstuch(farbe: str) -> str:
    """Halstuch, vorne geknotet (wird über dem Hals gezeichnet)."""
    dunkler = mische(farbe, "#000000", 0.25)
    return (_pfad("M41.6 76.6Q50 82.6 58.4 76.6L59 81.4Q50 88 41 81.4Z", farbe)
            + _pfad("M41.8 81.8L58.2 81.8L50 95Z", farbe)
            + _pfad("M48.2 83.6L43.6 91.6L46.8 92.4Z", dunkler)
            + _pfad("M51.8 83.6L56.4 91.6L53.2 92.4Z", dunkler)
            + f'<circle cx="50" cy="83.6" r="2.6" fill="{dunkler}" class="l"/>')


def _zipfelmuetze(farbe: str) -> str:
    """Zipfelmütze mit weißem Rand, der Zipfel hängt zur Seite, mit Bommel."""
    return (_pfad("M33.4 43C33 31 40.6 24.6 50 24.4C59 24.4 65.4 29 67.4 36.4C73.6 39.4 78 46 78.6 56"
                  "L74.4 56.4C73.4 50 71 45.6 67 43Z", farbe)
            + _pfad("M33.2 41.6C40 38.2 60 38.2 66.8 41.6L67 46C60 42.6 40 42.6 33 46Z", "#fbfbf8")
            + '<circle cx="76.6" cy="59.4" r="4.4" fill="#fbfbf8" class="l"/>')


def _muetze(farbe: str, bommel: bool = False) -> str:
    """Strickmütze mit umgeschlagenem Rand, auf Wunsch mit Bommel."""
    dunkler = mische(farbe, "#000000", 0.2)
    teile = ""
    if bommel:
        teile += (f'<circle cx="50" cy="19.6" r="4.6" fill="{farbe}" class="l"/>'
                  f'<path d="M47.6 18.4l1.2 1M51.4 17.4l.5 1.4M52.6 20.8l-1.2.5" fill="none" '
                  f'stroke="{dunkler}" stroke-width="1" stroke-linecap="round"/>')
    teile += (_pfad("M32.6 40C31.6 27.5 40 22 50 22C60 22 68.4 27.5 67.4 40Z", farbe)
              + f'<path d="M50 24.4L50 34.2M41.6 25.4C40 28.4 39.2 31.4 38.8 35M58.4 25.4C60 28.4 60.8 31.4 61.2 35" '
                f'fill="none" stroke="{dunkler}" stroke-width="1" stroke-linecap="round"/>'
              + _pfad("M31 36.6C40 33.6 60 33.6 69 36.6L69.4 43.2C60 40.2 40 40.2 30.6 43.2Z", farbe))
    rippen = ""
    for x in range(34, 67, 4):
        oben = 34.35 + 2.25 * ((x - 50) / 19) ** 2 + 1
        unten = 40.95 + 2.25 * ((x - 50) / 19.4) ** 2 - 1
        rippen += f"M{x} {oben:.1f}L{x} {unten:.1f}"
    return teile + (f'<path d="{rippen}" fill="none" stroke="{dunkler}" stroke-width="1.1" '
                    f'stroke-linecap="round"/>')


def _baskenmuetze(farbe: str) -> str:
    """Baskenmütze, tief und leicht zur Seite hängend aufgesetzt, mit kleinem Stiel oben."""
    dunkler = mische(farbe, "#000000", 0.35)
    heller = mische(farbe, "#ffffff", 0.22)
    return ('<g transform="rotate(7 50 33)">'
            + _pfad("M28.4 35.6C27 27.4 38 22.4 51 22.4C65 22.4 76.6 27.6 75.2 35.2"
                    "C74.2 39.8 66 41.8 50.6 41.8C36 41.8 29.2 40 28.4 35.6Z", farbe)
            + f'<path d="M36 28.2C42 25.4 52 24.6 60.6 25.8" fill="none" stroke="{heller}" '
              f'stroke-width="1.6" stroke-linecap="round"/>'
            + f'<path d="M34.4 38.6C41 40.8 61 40.8 69.6 38.4" fill="none" stroke="{dunkler}" '
              f'stroke-width="1.3" stroke-linecap="round"/>'
            + f'<path d="M51 22.8L51.6 18.4" stroke="{dunkler}" stroke-width="2.4" stroke-linecap="round"/>'
            + '</g>')


def _schiebermuetze(farbe: str) -> str:
    """Schiebermütze: flache Tweedmütze, vorne über den kurzen Schirm gezogen."""
    dunkler = mische(farbe, "#000000", 0.32)
    heller = mische(farbe, "#ffffff", 0.16)
    tupfen = "".join(f'<circle cx="{x}" cy="{y}" r=".75" fill="{mische(farbe, "#ffffff", 0.32)}"/>'
                     for x, y in ((38, 31), (44.6, 29.4), (51.4, 29.2), (58, 29.8), (64, 31.6), (33.6, 34.6),
                                  (66.4, 34.8)))
    return (_pfad("M27 39.6C26 33.6 31.6 28.4 48 27.8C65 27.6 74.2 32 73.2 39.6Z", farbe)
            + tupfen
            + _pfad("M27.6 39.8C29.6 35.4 40 33.4 50.6 33.3C61.4 33.4 71 35.4 72.6 39.8Z", heller)
            + _pfad("M31.6 39.4C39 37.6 61 37.6 68.4 39.4C68.6 42.4 63 43.8 50 43.5"
                    "C37 43.8 31.4 42.4 31.6 39.4Z", dunkler))


def _kopftuch(farbe: str, bunt: bool = False) -> str:
    """Um den Kopf gewickeltes Tuch, hinten rechts geknotet, mit Pünktchen.
    bunt: rotes Tuch mit großen Tupfen in vielen Farben."""
    if bunt:
        farbe = "#e4572e"
        farben = ["#f2c230", "#2a9d8f", "#3a86ff", "#ffffff", "#8e5cc6", "#43aa8b", "#f2c230"]
        punkte = "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="{farben[i]}"/>'
                         for i, (x, y) in enumerate(((40, 33.4), (47, 29.6), (54, 29.6), (61, 33.4),
                                                     (43.5, 38.6), (50.5, 35), (57.5, 38.6))))
        punkte += ('<circle cx="72.6" cy="40" r="1.4" fill="#f2c230"/>'
                   '<circle cx="72.4" cy="47.2" r="1.4" fill="#3a86ff"/>')
    else:
        punkte = "".join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#ffffff" fill-opacity=".85"/>'
                         for x, y in ((40, 33), (47, 29.5), (54, 29.5), (61, 33), (43.5, 38.4),
                                      (50.5, 35), (57.5, 38.4)))
    return (_pfad("M66.6 40.2L77 35.4L75.8 42.4Z", farbe)
            + _pfad("M66.8 42L76 48.6L70.8 50.2Z", farbe)
            + _pfad("M32.6 46.6C31.4 31 40 25.4 50 25.4C60 25.4 68.6 31 67.4 46.6"
                    "C60.4 41.8 39.6 41.8 32.6 46.6Z", farbe)
            + punkte)


def _zylinder(farbe: str = "#1d1d21", band: str = "#8b1e2b") -> str:
    """Zylinderhut."""
    return (_pfad("M38.4 32L39.6 16.6C39.6 14.6 60.4 14.6 60.4 16.6L61.6 32Z", farbe)
            + _pfad("M38.9 26.4L61.1 26.4L61.5 31.2L38.5 31.2Z", band)
            + f'<ellipse cx="50" cy="32.4" rx="21" ry="4" fill="{farbe}" class="l"/>')


def _bart(art: str, farbe: str) -> str:
    if art in ("voll", "bart", "ja", True):
        return (_pfad("M33.6 47.5C33 60.5 40.2 68.7 50 68.7C59.8 68.7 67 60.5 66.4 47.5"
                      "C64.6 54 61.6 57.6 57 58.6C53.4 57.2 46.6 57.2 43 58.6"
                      "C38.4 57.6 35.4 54 33.6 47.5Z", farbe)
                + _pfad("M42.4 58.9C45.8 55.6 54.2 55.6 57.6 58.9C54.4 60.4 45.6 60.4 42.4 58.9Z",
                        mische(farbe, "#000000", 0.12)))
    if art in ("kinn_schnauz", "leicht"):
        return (_pfad("M43.6 58C46.8 55.9 53.2 55.9 56.4 58C53.4 59.4 46.6 59.4 43.6 58Z", farbe)
                + _pfad("M46.6 63.6C47.4 67.6 52.6 67.6 53.4 63.6C51.4 64.8 48.6 64.8 46.6 63.6Z",
                        farbe))
    return ""


def _brille(glas: str | None = None) -> str:
    fuellung = (f'fill="{glas}" fill-opacity=".62"' if glas else 'fill="#ffffff" fill-opacity=".4"')
    return ('<g class="brille">'
            f'<rect x="36.4" y="44.6" width="11.2" height="8.4" rx="2.8" {fuellung}/>'
            f'<rect x="52.4" y="44.6" width="11.2" height="8.4" rx="2.8" {fuellung}/>'
            '<path d="M47.6 47.6Q50 46 52.4 47.6M36.4 47.4L33.4 46.8M63.6 47.4L66.6 46.8" fill="none"/>'
            '</g>')


def _sonnenbrille(glas: str | None = None) -> str:
    """Sonnenbrille mit dunklen, leicht spiegelnden Gläsern."""
    g = glas or "#1c1c22"
    return ('<g class="brille">'
            f'<rect x="35.4" y="43.6" width="12.6" height="9.6" rx="3.6" fill="{g}"/>'
            f'<rect x="52" y="43.6" width="12.6" height="9.6" rx="3.6" fill="{g}"/>'
            '<path d="M48 46.8Q50 45.2 52 46.8M35.4 46.6L33.2 46M64.6 46.6L66.8 46" fill="none"/>'
            '</g>'
            '<path d="M38 46.4L41.4 45.4M54.6 46.4L58 45.4" stroke="#ffffff" stroke-opacity=".55" '
            'stroke-width="1.2" stroke-linecap="round"/>')


def _perlenkette() -> str:
    """Perlenkette, die vorne über dem Ausschnitt liegt."""
    perlen = []
    for i in range(13):
        t = i / 12
        x = (1 - t) ** 2 * 41.4 + 2 * (1 - t) * t * 50 + t ** 2 * 58.6
        y = (1 - t) ** 2 * 79.2 + 2 * (1 - t) * t * 96.4 + t ** 2 * 79.2
        perlen.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.25" fill="#f8f4ea" stroke="#a9a293" '
                      f'stroke-width=".5"/>')
    return "".join(perlen)


def _halsband(farbe: str = "#1d1d21") -> str:
    """Enges Halsband (Choker) mit kleinem Ring."""
    return (_pfad("M43.5 70.4Q50 73.2 56.5 70.4L56.5 73.6Q50 76.4 43.5 73.6Z", farbe)
            + '<circle cx="50" cy="76.4" r="1.3" fill="none" stroke="#b8bcc4" stroke-width=".9"/>')


def _blumenkranz() -> str:
    """Kranz aus bunten Blüten und Blättern quer über den Kopf."""
    import math
    farben = ["#e8473a", "#fbfbf8", "#f2c14e", "#b072d6", "#f39a2b", "#ef7fb0", "#5aa0e0"]
    teile = []
    punkte = []
    for i in range(9):
        w = math.radians(196 + i * 148 / 8)
        punkte.append((50 + 18.2 * math.cos(w), 35.6 + 8.4 * math.sin(w)))
    for i, (x, y) in enumerate(punkte[:-1]):          # Blätter zwischen den Blüten
        x2, y2 = punkte[i + 1]
        mx, my = (x + x2) / 2, (y + y2) / 2 - 1.6
        teile.append(f'<ellipse cx="{mx:.2f}" cy="{my:.2f}" rx="2.4" ry="1.1" fill="#5f9b4c" '
                     f'transform="rotate({-25 if i % 2 else 25} {mx:.2f} {my:.2f})"/>')
    for i, (x, y) in enumerate(punkte):
        c = farben[i % len(farben)]
        for k in range(5):
            w = math.radians(k * 72 - 90)
            teile.append(f'<circle cx="{x + 1.5 * math.cos(w):.2f}" cy="{y + 1.5 * math.sin(w):.2f}" '
                         f'r="1.35" fill="{c}" stroke="#3a3330" stroke-width=".35"/>')
        teile.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".9" fill="#f2c14e"/>')
    return "".join(teile)


REGENBOGEN = ["#e8473a", "#f39a2b", "#f2c14e", "#5fae5a", "#3b7dd8", "#8a55c9"]


def _regenbogen(x: float, y: float) -> str:
    """Kleiner aufgemalter Regenbogen auf der Wange (Mitte unten bei x/y)."""
    boegen = []
    for i, c in enumerate(REGENBOGEN[:5]):
        r = 3.7 - i * 0.62
        boegen.append(f'<path d="M{x - r:.2f} {y}A{r:.2f} {r:.2f} 0 0 1 {x + r:.2f} {y}" fill="none" '
                      f'stroke="{c}" stroke-width=".66"/>')
    return "".join(boegen)


def _prideflagge(x: float, y: float) -> str:
    """Kleine aufgemalte Regenbogenflagge auf der Wange (Mitte bei x/y)."""
    streifen = "".join(f'<rect x="{x - 3.4:.2f}" y="{y - 2.1 + i * 0.7:.2f}" width="6.8" height=".72" fill="{c}"/>'
                       for i, c in enumerate(REGENBOGEN))
    return f'<g transform="rotate(-8 {x} {y})">{streifen}</g>'


def _cap(farbe: str) -> str:
    dunkler = mische(farbe, "#000000", 0.25)
    return (_pfad("M32 44C31 30 39.5 23.5 50 23.5C60.5 23.5 69 30 68 44Z", farbe)
            + f'<path d="M50 23.8L50 43.5M40.5 26.5C42 32 42.5 38 42 43.5M59.5 26.5C58 32 57.5 38 58 43.5" '
              f'fill="none" stroke="{dunkler}" stroke-width="1.1"/>'
            + f'<circle cx="50" cy="24.2" r="1.8" fill="{dunkler}" class="l"/>'
            + _pfad("M29.5 44C38 40.4 62 40.4 70.5 44C70.6 47.6 64.6 49.8 50 49.4"
                    "C35.4 49.8 29.4 47.6 29.5 44Z", dunkler))


def _helm(farbe: str, uid: str, farbe2: str | None = None) -> str:
    dunkler = mische(farbe, "#000000", 0.28)
    heller = mische(farbe, "#ffffff", 0.45)
    streifen = (f'<path d="M45.2 23.1C47.4 22.7 52.6 22.7 54.8 23.1L55.8 43.5L44.2 43.5Z" '
                f'fill="{farbe2}"/>') if farbe2 else ""
    glas = f"pg{uid}"
    return (f'<defs><linearGradient id="{glas}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#ffd35c"/><stop offset=".45" stop-color="#f0782a"/>'
            f'<stop offset="1" stop-color="#7a3fb8"/></linearGradient></defs>'
            # Schale mit Ohrenschutz
            + _pfad("M30 54C28.5 34 37.5 22.5 50 22.5C62.5 22.5 71.5 34 70 54"
                    "C69 56.5 66 57 65 54.5C65 48 63 44.5 59 43.5L41 43.5C37 44.5 35 48 35 54.5"
                    "C34 57 31 56.5 30 54Z", farbe)
            + streifen
            + f'<path d="M37 29C41 26 46 25 50 25" fill="none" stroke="{heller}" stroke-width="2.4" '
              f'stroke-linecap="round"/>'
            + f'<path d="M45 24.5L45 31M50 23.8L50 30.6M55 24.5L55 31" fill="none" stroke="{dunkler}" '
              f'stroke-width="1.6" stroke-linecap="round"/>'
            # Brillenband und Skibrille
            + '<path d="M30.6 44.5L36 44.5L36 50.5L30.4 50.5Z" fill="#2b2b2b"/>'
            + '<path d="M69.4 44.5L64 44.5L64 50.5L69.6 50.5Z" fill="#2b2b2b"/>'
            + '<rect x="34" y="40.8" width="32" height="13" rx="6.2" fill="#262626" class="l"/>'
            + f'<rect x="36.2" y="42.8" width="27.6" height="9" rx="4.4" fill="url(#{glas})"/>'
            + '<path d="M39.5 45.2L44 45.2M41 49.6L51 44.6" stroke="#ffffff" stroke-opacity=".75" '
              'stroke-width="1.3" stroke-linecap="round" fill="none"/>')


# --- Gegenstände statt Personen -----------------------------------------------

def _bild_oliven(uid: str) -> str:
    teile = ['<path d="M24 30C38 35 56 34 78 22" fill="none" stroke="#6b4a2b" stroke-width="2.6" '
             'stroke-linecap="round"/>']
    for d, f in [("M40 33C42 24 50 19 58 19C54 27 48 32 40 33Z", "#7f9b57"),
                 ("M60 28C64 21 72 18 80 20C75 27 68 30 60 28Z", "#8aa863"),
                 ("M30 33C27 25 21 21 14 21C17 28 23 32 30 33Z", "#7f9b57")]:
        teile.append(_pfad(d, f))
    for cx, cy, rx, ry, rot, farbe in [(36, 55, 11, 14.5, -18, "#6f8f2a"),
                                       (59, 60, 11.5, 15, 14, "#82a332"),
                                       (47, 75, 10.5, 13.5, -4, "#3c3347")]:
        teile.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{farbe}" class="l" '
                     f'transform="rotate({rot} {cx} {cy})"/>')
        teile.append(f'<ellipse cx="{cx - 4}" cy="{cy - 5}" rx="2.6" ry="4.6" fill="#ffffff" '
                     f'fill-opacity=".45" transform="rotate({rot} {cx} {cy})"/>')
    teile.append('<path d="M36 41L37 33M59 45L58 31" stroke="#6b4a2b" stroke-width="1.8" '
                 'stroke-linecap="round" fill="none"/>')
    return "".join(teile)


def _bild_objektiv(uid: str) -> str:
    g = f"pg{uid}"
    riffel = "".join(
        f'<line x1="{50 + 31 * c:.1f}" y1="{52 + 31 * s:.1f}" x2="{50 + 35 * c:.1f}" '
        f'y2="{52 + 35 * s:.1f}" stroke="#5a5a5a" stroke-width="1.6"/>'
        for c, s in [(math.cos(a * math.pi / 18), math.sin(a * math.pi / 18)) for a in range(36)])
    return (f'<defs><radialGradient id="{g}" cx=".38" cy=".35" r=".75">'
            f'<stop offset="0" stop-color="#8fb8ff"/><stop offset=".45" stop-color="#3a4fa8"/>'
            f'<stop offset="1" stop-color="#140f2e"/></radialGradient></defs>'
            '<circle cx="50" cy="52" r="37" fill="#2b2b2b" class="l"/>'
            + riffel +
            '<circle cx="50" cy="52" r="29" fill="#3a3a3a" class="l"/>'
            '<circle cx="50" cy="52" r="23.5" fill="#1d1d1d"/>'
            f'<circle cx="50" cy="52" r="19.5" fill="url(#{g})" class="l"/>'
            '<path d="M38 45C40 38 46 34.5 52 34.5" fill="none" stroke="#ffffff" stroke-opacity=".8" '
            'stroke-width="2.6" stroke-linecap="round"/>'
            '<circle cx="58.5" cy="60" r="3" fill="#ffffff" fill-opacity=".55"/>'
            '<circle cx="50" cy="52" r="8" fill="none" stroke="#c9a7ff" stroke-opacity=".5" stroke-width="1.4"/>')


def _bild_dose(farbe: str, uid: str) -> str:
    dunkler = mische(farbe, "#000000", 0.22)
    heller = mische(farbe, "#ffffff", 0.35)
    return (_pfad("M29 30L29 80C29 86 71 86 71 80L71 30Z", farbe)
            + f'<path d="M33 34L33 78" stroke="{heller}" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
            + f'<path d="M66 33L66 79" stroke="{dunkler}" stroke-width="3" stroke-linecap="round" '
              f'stroke-opacity=".55" fill="none"/>'
            + _pfad("M29 46C29 50 71 50 71 46L71 62C71 66 29 66 29 62Z", "#fbf1dc")
            + f'<path d="M37 57C42 52 46 52 50 55.5C54 59 58 59 63 54" fill="none" '
              f'stroke="{dunkler}" stroke-width="2.4" stroke-linecap="round"/>'
            + '<ellipse cx="50" cy="30" rx="21" ry="6" fill="#d7dade" class="l"/>'
            + '<ellipse cx="50" cy="29.4" rx="16.5" ry="4" fill="#eef0f2"/>'
            + '<path d="M29 30L29 33.5C29 39 71 39 71 33.5L71 30" fill="none" class="l"/>')


def _bild_ovomaltine(uid: str) -> str:
    """Orange Ovomaltine-Dose mit weißem Deckel und schrägem blauem Schriftzug."""
    orange, dunkel, hell, blau = "#f39219", "#c96f0c", "#fbb25a", "#1f4e9c"
    return (_pfad("M23 29L23 78C23 86 77 86 77 78L77 29Z", orange)
            + f'<path d="M27.8 34L27.8 78.5" stroke="{hell}" stroke-width="3.6" stroke-linecap="round"/>'
            + f'<path d="M72.6 33L72.6 79.5" stroke="{dunkel}" stroke-width="3.2" stroke-linecap="round" '
              f'stroke-opacity=".6"/>'
            + _pfad("M23 29L23 34.5C23 41.5 77 41.5 77 34.5L77 29Z", "#fbfaf6")
            + '<ellipse cx="50" cy="29" rx="27" ry="7.2" fill="#ffffff" class="l"/>'
            + '<ellipse cx="50" cy="28.6" rx="21.4" ry="4.7" fill="#eceae4"/>'
            + f'<text x="50" y="63.5" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
              f'font-weight="900" font-style="italic" font-size="10.5" fill="{blau}" stroke="#ffffff" '
              f'stroke-width="1.4" paint-order="stroke" textLength="49" lengthAdjust="spacingAndGlyphs" '
              f'transform="rotate(-17 50 60)">OVOMALTINE</text>')


def _bild_obstler(uid: str) -> str:
    """Schnapsflasche mit Birne auf dem Etikett und ein gefülltes Stamperl."""
    glas, schnaps = "#eef6f1", "#f5e7ad"
    return (_pfad("M30 12.5L40 12.5L40 18.5L30 18.5Z", "#a8744a")
            + _pfad("M30.5 18L39.5 18L39.5 31C39.5 35 49 37.5 49 46L49 84C49 88.5 46 90.5 42 90.5"
                    "L28 90.5C24 90.5 21 88.5 21 84L21 46C21 37.5 30.5 35 30.5 31Z", glas)
            + _pfad("M21.6 54L48.4 54L48.4 84C48.4 88 45.6 89.9 42 89.9L28 89.9C24.4 89.9 21.6 88 21.6 84Z",
                    schnaps, linie=False)
            + _pfad("M23.5 58.5L46.5 58.5L46.5 77.5L23.5 77.5Z", "#fffaf0")
            + _pfad("M35 61.6C36.6 61.6 37.4 63.6 37.2 65.4C39.8 66.8 40.6 70.4 39 72.8"
                    "C37.4 75 32.6 75 31 72.8C29.4 70.4 30.2 66.8 32.8 65.4C32.6 63.6 33.4 61.6 35 61.6Z",
                    "#a9c23f")
            + '<path d="M35 61.8L35.8 59.4M35.8 60.4C37.4 59.2 39.2 59.4 40 60.2" fill="none" '
              'stroke="#4f7a2a" stroke-width="1.3" stroke-linecap="round"/>'
            + '<path d="M25.4 42L25.4 51M25.4 81L25.4 86" stroke="#ffffff" stroke-width="2.6" '
              'stroke-linecap="round" stroke-opacity=".9"/>'
            # Stamperl
            + _pfad("M56.5 60.5L80.5 60.5L77.2 90.5L59.8 90.5Z", glas)
            + _pfad("M57.4 67.5L79.6 67.5L77.2 90L59.8 90Z", schnaps, linie=False)
            + '<path d="M57.4 67.5L79.6 67.5" stroke="#d9c77e" stroke-width="1.2"/>'
            + '<path d="M60.4 64L62.4 86" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" '
              'stroke-opacity=".9"/>'
            + _pfad("M56.5 60.5L80.5 60.5L77.2 90.5L59.8 90.5Z", "none"))


def _bild_oel(uid: str) -> str:
    """Rotes Ölkännchen mit langer Tülle, Tropfen und Pfütze."""
    rot, hell, amber = "#c9372c", "#e0574a", "#d89a1c"
    return ('<g transform="translate(5 6) scale(0.88)">'
            '<ellipse cx="68" cy="88.5" rx="14" ry="4" fill="#d89a1c" fill-opacity=".55"/>'
            + '<path d="M26 61C13 61 13 81 26 81" fill="none" stroke="#3a3a3a" stroke-width="4.2" '
              'stroke-linecap="round"/>'
            + _pfad("M47 47L84.5 18.5L87.6 22.2L52.4 51.6Z", "#cfd3d8")
            + _pfad("M26 58L26 83C26 88.5 66 88.5 66 83L66 58Z", rot)
            + _pfad("M26 58C26 51.5 35 46 46 46C57 46 66 51.5 66 58C66 61.5 26 61.5 26 58Z", hell)
            + _pfad("M26 64.5L66 64.5L66 76.5L26 76.5Z", "#f2c14e")
            + '<text x="46" y="74.4" text-anchor="middle" font-family="Arial, sans-serif" '
              'font-weight="900" font-size="10.5" fill="#7a1f17">ÖL</text>'
            + '<ellipse cx="46" cy="45.6" rx="6.4" ry="2.8" fill="#9aa0a6" class="l"/>'
            + '<path d="M31 66L31 81" stroke="#ffffff" stroke-opacity=".45" stroke-width="2.6" '
              'stroke-linecap="round" fill="none"/>'
            + _pfad("M87.2 25.6C88.8 28.4 90.4 30.4 90.4 32.4C90.4 34.4 88.9 35.8 87.2 35.8"
                    "C85.5 35.8 84 34.4 84 32.4C84 30.4 85.6 28.4 87.2 25.6Z", amber)
            + '</g>')


def _bild_ottakringer(uid: str) -> str:
    """Braune Ottakringer-Bierflasche mit gelbem Etikett, großem O und Schriftzug."""
    glas, glanz, schatten = "#7b4a1c", "#b98245", "#4f2d0f"
    gelb, tinte = "#f3cd3c", "#1d1b18"
    return (_pfad("M44.6 14L55.4 14L55.4 33C55.4 40 66 43.5 66 52L66 86C66 89.4 63 91 59 91"
                  "L41 91C37 91 34 89.4 34 86L34 52C34 43.5 44.6 40 44.6 33Z", glas)
            + f'<path d="M38.2 50.5L38.2 53M38.2 84.5L38.2 87.5M47.6 15.8L47.6 18.6M47.6 30L47.6 36" '
              f'stroke="{glanz}" stroke-width="2.6" stroke-linecap="round"/>'
            + f'<path d="M62.4 50L62.4 53M62.4 84.5L62.4 87.5" stroke="{schatten}" stroke-width="2.2" '
              f'stroke-linecap="round" stroke-opacity=".7"/>'
            + _pfad("M44.6 20.5L55.4 20.5L55.4 27.5L44.6 27.5Z", gelb)
            + _pfad("M43.4 9.6L56.6 9.6L56.6 14.6L43.4 14.6Z", "#c3c8ce")
            + '<path d="M46 9.8L46 14.4M50 9.8L50 14.4M54 9.8L54 14.4" stroke="#8d939a" stroke-width="1.1"/>'
            + _pfad("M34 55L66 55L66 82.5L34 82.5Z", gelb)
            + f'<text x="50" y="62.8" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" '
              f'font-weight="700" font-style="italic" font-size="6.6" fill="{tinte}" textLength="28.5" '
              f'lengthAdjust="spacingAndGlyphs">Ottakringer</text>'
            + f'<circle cx="50" cy="72.2" r="5.9" fill="none" stroke="{tinte}" stroke-width="3.3"/>')


def _bild_hund(uid: str, fell: str = "#e3a94e", dunkel: str = "#c4872f", hell: str = "#f5d595",
               halsband: str = "#d7322b") -> str:
    """Kleiner Hund: Kopf mit Schlappohren, Schnauze, Nase, Halsband (Farben wählbar)."""
    nase = "#1d1b18"
    return (_pfad("M14 104C16 82 31 71 50 71C69 71 84 82 86 104Z", fell)
            + _pfad("M37 104C37 90 43 82 50 82C57 82 63 90 63 104Z", hell, linie=False)
            + _pfad("M31.5 70.5C41 76.5 59 76.5 68.5 70.5L67.8 77C58 83 42 83 32.2 77Z", halsband)
            + '<circle cx="50" cy="82.4" r="3.4" fill="#f2c14e" class="l"/>'
            + _pfad("M50 20C34.5 20 27 32 27 45.5C27 59 36 69.5 50 69.5C64 69.5 73 59 73 45.5"
                    "C73 32 65.5 20 50 20Z", fell)
            + _pfad("M33 27.5C24 28 18.5 37 19.2 49.5C19.8 59.4 24.6 65 29.4 63.4"
                    "C32.6 55 32 42 35.6 31.4Z", dunkel)
            + _pfad("M67 27.5C76 28 81.5 37 80.8 49.5C80.2 59.4 75.4 65 70.6 63.4"
                    "C67.4 55 68 42 64.4 31.4Z", dunkel)
            + _pfad("M38 55C38 47 43.5 43.5 50 43.5C56.5 43.5 62 47 62 55C62 62.5 56.5 66.5 50 66.5"
                    "C43.5 66.5 38 62.5 38 55Z", hell)
            + _pfad("M44.6 48.8C44.6 46.2 55.4 46.2 55.4 48.8C55.4 51.8 52.2 54.4 50 54.4"
                    "C47.8 54.4 44.6 51.8 44.6 48.8Z", nase)
            + '<ellipse cx="48.2" cy="48" rx="2" ry="1" fill="#ffffff" fill-opacity=".5"/>'
            + f'<path d="M50 54.4L50 58.2M50 58.2C48.2 60.6 45.2 60.8 43.6 58.6M50 58.2'
              f'C51.8 60.6 54.8 60.8 56.4 58.6" fill="none" stroke="{nase}" stroke-width="1.5" '
              f'stroke-linecap="round"/>'
            + _pfad("M47.4 59.6C47.4 64.4 52.6 64.4 52.6 59.6C51 60.6 49 60.6 47.4 59.6Z", "#ef8a9a"))


def _bild_hund_schwarz(uid: str) -> str:
    """Schwarzer Hund mit grauer Schnauze und blauem Halsband."""
    return _bild_hund(uid, fell="#2f2c2b", dunkel="#191716", hell="#6e6762", halsband="#2f6fb5")


def _bild_hund_beige(uid: str) -> str:
    """Hell-beiger Hund mit rotem Halsband."""
    return _bild_hund(uid, fell="#ead9b8", dunkel="#cdb68c", hell="#faf3e2", halsband="#c0392b")


def _bild_kuh(uid: str) -> str:
    """Kuh: weißer Kopf mit schwarzen Flecken, Hörnern, Schlappohren, rosa Maul, Glocke."""
    weiss, schwarz, rosa, horn = "#f8f5ef", "#262322", "#f2b3b5", "#efe3c4"
    hals = (_pfad("M14 104C16 84 31 74 50 74C69 74 84 84 86 104Z", weiss)
            + _pfad("M60 76C70 78 80 85 84 96C76 99 66 95 62 88C59 84 58 79 60 76Z", schwarz, linie=False)
            + _pfad("M31 75C40 80 60 80 69 75L68.4 80.4C59 85.4 41 85.4 31.6 80.4Z", "#8a4f2a")
            + _pfad("M44.4 82C44.4 79 55.6 79 55.6 82L57.4 93C57.4 95 42.6 95 42.6 93Z", "#e9b93d")
            + '<circle cx="50" cy="95.4" r="2" fill="#7a5a20" class="l"/>')
    hoerner = (_pfad("M36 31C31 29 26.5 24 26.2 16.6C29.6 21.4 34 23.2 39.4 24.4Z", horn)
               + _pfad("M64 31C69 29 73.5 24 73.8 16.6C70.4 21.4 66 23.2 60.6 24.4Z", horn))
    ohren = (_pfad("M33 38C25 35 15.5 36.5 12.8 41.6C16.8 46.6 26 47 33.4 44.6Z", weiss)
             + _pfad("M67 38C75 35 84.5 36.5 87.2 41.6C83.2 46.6 74 47 66.6 44.6Z", schwarz)
             + _pfad("M30 40C25 39.2 19.6 40 17.4 41.8C20.4 43.8 25.6 44 30.2 43Z", rosa, linie=False))
    kopf = _pfad("M50 22C38 22 31.5 29 31.5 40C31.5 50 34 56 35 62L65 62C66 56 68.5 50 68.5 40"
                 "C68.5 29 62 22 50 22Z", weiss)
    fleck = (_pfad("M54 23C61 23.4 67.6 28 68.4 37C68.6 42 66.6 47.6 63 49.6C58.6 51.6 55.4 47 56.6 42.4"
                   "C57.6 38.6 53.6 36.4 52.2 32.6C50.8 28.6 51.4 24.4 54 23Z", schwarz, linie=False)
             + _pfad("M50 22C47 22 44.6 22.4 42.6 23.4C45.4 26.4 49 26.6 52 24.6Z", schwarz, linie=False)
             + _pfad("M50 22C38 22 31.5 29 31.5 40C31.5 50 34 56 35 62L65 62C66 56 68.5 50 68.5 40"
                     "C68.5 29 62 22 50 22Z", "none"))
    augen = ('<ellipse cx="41.4" cy="44" rx="2.6" ry="3" fill="#1d1b18"/>'
             '<ellipse cx="58.6" cy="44" rx="3.8" ry="4.2" fill="#f8f5ef"/>'
             '<ellipse cx="58.6" cy="44" rx="2.6" ry="3" fill="#1d1b18"/>'
             '<circle cx="42.2" cy="43" r=".9" fill="#ffffff"/><circle cx="59.4" cy="43" r=".9" fill="#ffffff"/>')
    maul = (_pfad("M33 63C33 55.6 40 53.6 50 53.6C60 53.6 67 55.6 67 63C67 71.4 59.6 76 50 76"
                  "C40.4 76 33 71.4 33 63Z", rosa)
            + '<ellipse cx="43.4" cy="62.4" rx="2.6" ry="3.6" fill="#a8565c" transform="rotate(-14 43.4 62.4)"/>'
            + '<ellipse cx="56.6" cy="62.4" rx="2.6" ry="3.6" fill="#a8565c" transform="rotate(14 56.6 62.4)"/>'
            + '<path d="M43.6 70.4C47.6 72.4 52.4 72.4 56.4 70.4" fill="none" stroke="#a8565c" '
              'stroke-width="1.4" stroke-linecap="round"/>')
    schopf = "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{weiss}" class="l"/>'
                     for x, y in [(44.6, 24.4), (50, 22.6), (55.4, 24.4)])
    return hals + hoerner + ohren + kopf + fleck + schopf + augen + maul


def _bild_schaf(uid: str) -> str:
    """Schaf: wolliger Körper und Lockenkappe, helles Gesicht mit seitlichen Ohren."""
    wolle, schatten, gesicht, ohr = "#fbf8f1", "#e4ddcf", "#ecdcc4", "#d9c2a2"
    koerper = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{wolle}" class="l"/>'
                      for x, y, r in [(18, 96, 11), (30, 86, 11), (44, 81, 11), (56, 81, 11),
                                      (70, 86, 11), (82, 96, 11), (50, 96, 14), (32, 100, 11),
                                      (68, 100, 11)])
    koerper += _pfad("M22 104C24 92 34 86 50 86C66 86 76 92 78 104Z", wolle, linie=False)
    ohren = (_pfad("M35 44C28 40.6 19 41.4 15.6 45.4C19.4 50.6 28.4 51.6 35.4 49Z", ohr)
             + _pfad("M65 44C72 40.6 81 41.4 84.4 45.4C80.6 50.6 71.6 51.6 64.6 49Z", ohr)
             + _pfad("M32 45.4C27 44.4 21.6 45 19.8 46.2C22.4 48.4 27.4 48.8 32 48Z", "#f0b9b4", linie=False))
    kopf = _pfad("M50 30C40 30 34.6 37 34.6 47C34.6 59 41 74 50 74C59 74 65.4 59 65.4 47"
                 "C65.4 37 60 30 50 30Z", gesicht)
    kappe = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{wolle}" class="l"/>'
                    for x, y, r in [(36.4, 36, 6.4), (41, 28.4, 6.8), (50, 25, 7.2), (59, 28.4, 6.8),
                                    (63.6, 36, 6.4), (45.4, 35.4, 5.6), (54.6, 35.4, 5.6)])
    augen = ('<ellipse cx="43" cy="50" rx="2.4" ry="2.9" fill="#1d1b18"/>'
             '<ellipse cx="57" cy="50" rx="2.4" ry="2.9" fill="#1d1b18"/>'
             '<circle cx="43.8" cy="49" r=".9" fill="#ffffff"/><circle cx="57.8" cy="49" r=".9" fill="#ffffff"/>')
    nase = (_pfad("M46 61C46 59 54 59 54 61C54 63 51.6 64.6 50 64.6C48.4 64.6 46 63 46 61Z", "#8c5a4a")
            + '<path d="M50 64.6L50 67.4M50 67.4C48.4 69.4 46.2 69.4 45 68M50 67.4C51.6 69.4 53.8 69.4 55 68" '
              'fill="none" stroke="#8c5a4a" stroke-width="1.4" stroke-linecap="round"/>')
    flocke = _pfad("M80 22C83 19 88 20 88.6 24C91.4 24.6 91.4 29 88.4 29.6C87.6 32.6 82.6 32.6 82 29.6"
                   "C78.6 29.4 77.6 24.4 80 22Z", wolle, extra=' transform="translate(-9 5)"')
    return koerper + ohren + kopf + kappe + augen + nase + flocke


def _bild_oregano(uid: str) -> str:
    """Gewürzstreuer aus Glas mit getrocknetem Oregano, grünem Streudeckel und
    Etikett; leicht schräg gehalten, ein paar Flocken rieseln heraus wie Schnee."""
    glas, kraut, dunkel, hell = "#eef6f1", "#7d8c34", "#55631f", "#a7b552"
    deckel, deckel_dunkel, etikett = "#3f7d33", "#2c5c24", "#fbf7ea"
    krumen = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
        for x, y, r, c in [(36, 50, 1.4, dunkel), (45, 47.5, 1.2, hell), (57, 49, 1.5, dunkel),
                           (64, 46.8, 1.1, hell), (39, 79, 1.3, hell), (51, 81.5, 1.5, dunkel),
                           (62, 78.6, 1.2, hell), (34.5, 83.4, 1.1, dunkel), (66, 84, 1.3, dunkel)])
    flocken = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .58:.2f}" fill="{c}" stroke="{dunkel}" '
        f'stroke-width=".8" transform="rotate({w} {x} {y})"/>'
        for x, y, r, w, c in [(86, 31, 2.7, 30, kraut), (80.5, 40.5, 2.4, -40, hell),
                              (89, 44.5, 2.3, 65, kraut), (84, 52.5, 2.1, 10, hell),
                              (90.5, 58, 1.9, -25, kraut), (85.5, 65, 1.7, 50, hell)])
    streuer = (
        _pfad("M30 40C30 36 33 34.5 36 34.5L64 34.5C67 34.5 70 36 70 40L70 84C70 88.5 66.5 90.5 62 90.5"
              "L38 90.5C33.5 90.5 30 88.5 30 84Z", glas)
        + _pfad("M30.8 45C40 43 60 47 69.2 44.6L69.2 84C69.2 88 66 89.7 62 89.7L38 89.7C34 89.7 30.8 88 30.8 84Z",
                kraut, linie=False)
        + krumen
        + _pfad("M30.4 55L69.6 55L69.6 75L30.4 75Z", etikett)
        + f'<path d="M37.8 70.6C40.4 66.4 42.8 64 46 62.2" fill="none" stroke="{deckel_dunkel}" '
          f'stroke-width="1.3" stroke-linecap="round"/>'
        + f'<path d="M40.2 66.4C38.4 64.2 38.6 61.8 40.6 60.6C41.8 62.4 41.8 64.6 40.2 66.4Z'
          f'M43.2 63.8C43.2 61.2 44.8 59.6 47.2 59.4C47.2 61.6 45.8 63.2 43.2 63.8Z'
          f'M42.6 68.2C44.6 66.8 47 66.8 48.4 68.4C46.6 69.8 44.4 69.8 42.6 68.2Z" '
          f'fill="{deckel}"/>'
        + f'<text x="58.6" y="67.4" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
          f'font-weight="900" font-size="6.6" fill="{deckel_dunkel}" textLength="20" '
          f'lengthAdjust="spacingAndGlyphs">OREGANO</text>'
        + f'<path d="M50.4 70.4L66.8 70.4" stroke="{hell}" stroke-width="1.4" stroke-linecap="round"/>'
        + '<path d="M34.6 40L34.6 51M34.6 78.4L34.6 85" stroke="#ffffff" stroke-width="2.8" '
          'stroke-linecap="round" stroke-opacity=".9"/>'
        + _pfad("M28.4 24.4C28.4 21.8 30.4 20.5 33 20.5L67 20.5C69.6 20.5 71.6 21.8 71.6 24.4L71.6 33.6"
                "C71.6 35.4 70.2 36.4 68 36.4L32 36.4C29.8 36.4 28.4 35.4 28.4 33.6Z", deckel)
        + f'<path d="M33 24.4L33 32.6M38.2 24.4L38.2 32.6M43.4 24.4L43.4 32.6M48.6 24.4L48.6 32.6'
          f'M53.8 24.4L53.8 32.6M59 24.4L59 32.6M64.2 24.4L64.2 32.6" stroke="{deckel_dunkel}" '
          f'stroke-width="1.5" stroke-linecap="round"/>'
        + '<path d="M31.6 23.6L31.6 33.4" stroke="#ffffff" stroke-width="1.6" stroke-opacity=".45" '
          'stroke-linecap="round"/>')
    return f'<g transform="rotate(22 50 56)">{streuer}</g>' + flocken


def _bild_ouzo(uid: str) -> str:
    """Ouzo-Flasche mit blau-weißem Etikett und Mäanderband, mit einem Sprung im Glas;
    davor eine Pfütze und ein paar Scherben."""
    glas, blau, grau = "#eef6f1", "#1d5b9e", "#7f8d93"
    maeander = "M37.6 76.2" + "".join("h2.2v-2.6h2.6v2.6" for _ in range(5)) + "h2.2"
    scherben = "".join(
        f'<path d="{d}" fill="#ffffff" fill-opacity=".9" stroke="{grau}" stroke-width="1" '
        f'stroke-linejoin="round"/>'
        for d in ("M15.8 87.4L20.6 83.6L22.2 88.2Z", "M80.6 84.2L86.4 86.2L82 89.2Z",
                  "M26.4 93.2L30.8 91.6L30.2 94.6Z", "M70.4 93L74.6 93.8L71.8 95.8Z",
                  "M76.4 89.6L78.6 88.8L78.2 91Z"))
    pfuetze = ('<path d="M14 90.2C13 86.6 20 84.6 27 85C33 82.6 41 83.2 46 84C54 82.4 64 83 70 84.6'
               'C78 83.4 88.4 85.6 87.6 89.6C88.6 93.6 80 95.2 72 94.4C64 96.4 52 96 44 95.2'
               'C36 96.2 24 95.6 20 93.8C15.6 93.4 13.4 92 14 90.2Z" fill="#c9dfec" fill-opacity=".85"/>'
               '<path d="M22 88.6C27 87.6 33 87.4 37 88.2M66 87.6C71 87 76 87.4 80 88.4" fill="none" '
               'stroke="#ffffff" stroke-width="1.4" stroke-linecap="round" stroke-opacity=".9"/>')
    return ('<g transform="translate(7 5) scale(0.86)">' + pfuetze
            + _pfad("M45.2 20.5L54.8 20.5L54.8 33.5C54.8 38.5 64.5 40.5 64.5 48.5L64.5 84"
                    "C64.5 87.6 62 89.5 58 89.5L42 89.5C38 89.5 35.5 87.6 35.5 84L35.5 48.5"
                    "C35.5 40.5 45.2 38.5 45.2 33.5Z", glas)
            + _pfad("M44.2 10.5L55.8 10.5L55.8 21.5L44.2 21.5Z", blau)
            + '<path d="M47 12.6L47 19.4" stroke="#ffffff" stroke-width="1.6" stroke-opacity=".5" '
              'stroke-linecap="round"/>'
            + _pfad("M35.5 55L64.5 55L64.5 79.5L35.5 79.5Z", "#ffffff")
            + f'<path d="M35.5 58.4L64.5 58.4" stroke="{blau}" stroke-width="1.6"/>'
            + f'<text x="50" y="70" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" '
              f'font-weight="700" font-size="10" fill="{blau}" textLength="23.5" '
              f'lengthAdjust="spacingAndGlyphs">OUZO</text>'
            + f'<path d="{maeander}" fill="none" stroke="{blau}" stroke-width="1.1"/>'
            + '<path d="M39.6 44L39.6 51.5M39.6 82.5L39.6 85.5M48.2 23L48.2 31" stroke="#ffffff" '
              'stroke-width="2.6" stroke-linecap="round" stroke-opacity=".95"/>'
            + f'<path d="M64.2 45.6L58.6 47.4L60.4 50.8L54.6 52L56 54.8" fill="none" stroke="{grau}" '
              f'stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round"/>'
            + scherben + '</g>')


def _bild_ordner(uid: str) -> str:
    """Klassischer Büro-Ordner, schräg von vorn: Rücken mit Schild „Mietvertrag“ und
    Griffloch mit Metallring, dahinter der Deckel."""
    blau, dunkel, hell = "#2453a6", "#183c7c", "#3c6cc2"
    return ('<ellipse cx="51" cy="89.5" rx="25" ry="3.6" fill="#000000" fill-opacity=".12"/>'
            + _pfad("M56 15.5L73.5 21.5L73.5 85L56 89Z", dunkel)
            + _pfad("M57.6 18.2L72 23.2", "none")
            + _pfad("M34.5 15.5C34.5 14 35.5 13 37 13L53.5 13C55 13 56 14 56 15.5L56 87"
                    "C56 88.5 55 89.5 53.5 89.5L37 89.5C35.5 89.5 34.5 88.5 34.5 87Z", blau)
            + '<path d="M37.4 17L37.4 85" stroke="#ffffff" stroke-opacity=".35" stroke-width="1.8" '
              'stroke-linecap="round"/>'
            + _pfad("M39 20.5L51.5 20.5L51.5 60L39 60Z", "#fbf7ea")
            + f'<path d="M41.5 23.5L49 23.5" stroke="{hell}" stroke-width="1.2"/>'
            + f'<text x="0" y="0" transform="translate(47.6 57) rotate(-90)" '
              f'font-family="Georgia, \'Times New Roman\', serif" font-style="italic" font-size="7.2" '
              f'fill="#1d1b18" textLength="31" lengthAdjust="spacingAndGlyphs">Mietvertrag</text>'
            + f'<circle cx="45.2" cy="75" r="5.4" fill="{dunkel}" stroke="#c5cad0" stroke-width="2.4"/>'
            + '<circle cx="45.2" cy="75" r="5.4" fill="none" class="l"/>')


def _bild_oblaten(uid: str) -> str:
    """Oblaten-Lebkuchen: hinten einer mit Schokolade, vorn einer mit Zuckerguss und
    Mandeln, beide auf einer weißen Oblate."""
    def scheibe(cx, cy, rx, ry, h, oben, seite):
        return (_pfad(f"M{cx - rx} {cy}L{cx - rx} {cy + h}A{rx} {ry} 0 0 0 {cx + rx} {cy + h}"
                      f"L{cx + rx} {cy}Z", seite)
                + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{oben}" class="l"/>')

    def oblate(cx, cy, rx, ry):
        return (_pfad(f"M{cx - rx} {cy}L{cx - rx} {cy + 1.6}A{rx} {ry} 0 0 0 {cx + rx} {cy + 1.6}"
                      f"L{cx + rx} {cy}Z", "#e6dcc4")
                + f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fbf7ec" class="l"/>')

    import math as _m
    mandeln = []
    for k in range(5):                    # fünf halbe Mandeln im Kranz, Spitze nach innen
        w = _m.radians(90 + 72 * k)
        x, y = 44 + 15.5 * _m.cos(w), 58.2 + 6.4 * _m.sin(w)
        dreh = _m.degrees(_m.atan2(6.4 * _m.sin(w) * 2.1, 15.5 * _m.cos(w)))
        mandeln.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4.2" ry="1.9" fill="#f4e4c3" class="l" '
                       f'transform="rotate({dreh:.0f} {x:.1f} {y:.1f})"/>')
    return ('<ellipse cx="50" cy="83" rx="34" ry="5.5" fill="#000000" fill-opacity=".12"/>'
            + oblate(62, 41.4, 22.6, 10.4)
            + scheibe(62, 36, 20, 9, 4.4, "#4b2b1d", "#35190f")
            + '<ellipse cx="57" cy="33.8" rx="8" ry="2.6" fill="#ffffff" fill-opacity=".16"/>'
            + oblate(44, 64.6, 32.6, 14.6)
            + scheibe(44, 58.2, 30, 13, 5.6, "#a9672f", "#7f461d")
            + '<ellipse cx="36" cy="54.6" rx="12" ry="3.6" fill="#ffffff" fill-opacity=".16"/>'
            + "".join(mandeln)
            + '<circle cx="80" cy="72" r="1.3" fill="#7f461d"/><circle cx="84" cy="69.4" r=".9" fill="#7f461d"/>'
            + '<circle cx="14" cy="74.6" r="1.1" fill="#7f461d"/>')


def _bild_obstkorb(uid: str) -> str:
    """Geflochtener Obstkorb mit Henkel, darin Banane, Trauben, Apfel, Birne und Orange."""
    clip = f"ko{uid}"
    korb, dunkel = "#c98d4f", "#8f5a2b"
    koerper = "M20 58L80 58L73 84C72 86.5 70 88 67 88L33 88C30 88 28 86.5 27 84Z"
    flecht = "".join(f'<path d="M{x} 58L{x + (x - 50) * -0.12:.1f} 88" stroke="{dunkel}" stroke-width="1.3"/>'
                     for x in range(26, 80, 8))
    reihen = "".join(f'<path d="M14 {y}L86 {y}" stroke="{dunkel}" stroke-width="1.3"/>'
                     for y in (66, 74, 82))
    trauben = "".join(f'<circle cx="{x}" cy="{y}" r="4.2" fill="#7b3f8f" class="l"/>'
                      for x, y in ((28, 52), (35, 51), (24, 46), (31, 45), (38, 45), (28, 39), (35, 39)))
    return ('<ellipse cx="50" cy="89" rx="30" ry="4" fill="#000000" fill-opacity=".12"/>'
            + f'<path d="M22 58C22 22 78 22 78 58" fill="none" stroke="{dunkel}" stroke-width="7.2" '
              f'stroke-linecap="round"/>'
            + f'<path d="M22 58C22 22 78 22 78 58" fill="none" stroke="{korb}" stroke-width="4"/>'
            + _pfad("M30 47C38 30 62 26 76 34C70 34 58 34 48 40C42 43 36 47 33 51Z", "#f2cd3c")
            + _pfad("M76 34L79 31.5", "none")
            + trauben
            + _pfad("M31.5 35.5C32 32 34 30 36.5 29", "none")
            + '<circle cx="66" cy="50" r="10" fill="#f08a24" class="l"/>'
            + '<circle cx="63" cy="47" r="2.2" fill="#ffffff" fill-opacity=".35"/>'
            + _pfad("M45 56C40 56 37.5 51 39 46.5C40.4 42 43.4 39.6 44.6 36.2C45.4 34 48 33.4 49.4 35"
                    "C51 37.4 52.2 40.6 54 44C56.4 48.6 55 56 49.5 56Z", "#9cc54a")
            + _pfad("M47 35L47.6 31", "none")
            + '<circle cx="51" cy="52" r="9.6" fill="#d83a2e" class="l"/>'
            + '<circle cx="47.6" cy="48.6" r="2.4" fill="#ffffff" fill-opacity=".4"/>'
            + _pfad("M51 42.8C51 40.6 51.6 39 53 37.6", "none")
            + _pfad("M53 39.6C55.6 36.4 59.6 36.4 61.2 37.8C58.8 40.6 55.6 41.2 53 39.6Z", "#5f9b4c")
            + f'<defs><clipPath id="{clip}"><path d="{koerper}"/></clipPath></defs>'
            + _pfad(koerper, korb, linie=False)
            + f'<g clip-path="url(#{clip})">{flecht}{reihen}</g>'
            + _pfad(koerper, "none")
            + f'<rect x="17" y="54.6" width="66" height="7" rx="3.5" fill="{dunkel}" class="l"/>'
            + f'<path d="M21 58.1L79 58.1" stroke="{korb}" stroke-width="1.6" stroke-dasharray="3 2.2"/>')



def _bild_hopptimist(uid: str) -> str:
    """Wackelfigur: Kugelkopf auf einer Sprungfeder über einem glockenförmigen Fuß,
    ohne Gesicht, mit Wackelstrichen."""
    gelb, dunkel = "#f2c230", "#c9971a"
    feder = "".join(f'<ellipse cx="50" cy="{y}" rx="6.4" ry="1.9" fill="none" stroke="#8b9097" '
                    f'stroke-width="2.2"/>' for y in (47.5, 51, 54.5, 58))
    return ('<ellipse cx="50" cy="89" rx="24" ry="3.6" fill="#000000" fill-opacity=".12"/>'
            + _pfad("M28 87C28 70 37 61 50 61C63 61 72 70 72 87C72 89 70 90 67 90L33 90C30 90 28 89 28 87Z", gelb)
            + _pfad("M28.4 82.6L71.6 82.6C72 84.2 72 85.6 72 87C72 89 70 90 67 90L33 90C30 90 28 89 28 87"
                    "C28 85.6 28 84.2 28.4 82.6Z", dunkel)
            + '<path d="M38 69C40.6 66 44 64.4 47 64" fill="none" stroke="#ffffff" stroke-opacity=".55" '
              'stroke-width="2.4" stroke-linecap="round"/>'
            + '<g transform="rotate(-11 50 60)">'
            + feder
            + f'<circle cx="50" cy="31" r="15" fill="{gelb}" class="l"/>'
            + '<circle cx="44.4" cy="25" r="3.6" fill="#ffffff" fill-opacity=".5"/>'
            + '</g>'
            + '<path d="M24 20C19.6 25.6 19.6 34 23 39.6M17.6 16.4C11.6 24 11.6 35.6 16.4 43" fill="none" '
              'stroke="#231d17" stroke-width="2" stroke-linecap="round"/>'
            + '<path d="M65 20C69.4 25.6 69.4 34 66 39.6M71.4 16.4C77.4 24 77.4 35.6 72.6 43" fill="none" '
              'stroke="#231d17" stroke-width="2" stroke-linecap="round"/>')


def _bild_programmheft(uid: str) -> str:
    """Kleines Programmheft mit rotem Umschlag, goldenem Rahmen und der Aufschrift VOLKSOPER."""
    rot, gold, papier = "#9e1f32", "#e3b54a", "#f6f0e1"
    schrift = ('font-family="Georgia, \'Times New Roman\', serif" font-weight="700" '
               f'text-anchor="middle" fill="{gold}" lengthAdjust="spacingAndGlyphs"')
    return ('<ellipse cx="51" cy="90" rx="25" ry="3.4" fill="#000000" fill-opacity=".12"/>'
            + '<g transform="rotate(-7 50 52)">'
            + _pfad("M32.6 17.4L71.4 17.4L71.4 87.4L32.6 87.4Z", papier)
            + _pfad("M28.6 14.6L68 14.6L68 84.6L28.6 84.6Z", rot)
            + _pfad("M28.6 14.6L32.4 14.6L32.4 84.6L28.6 84.6Z", mische(rot, "#000000", 0.25))
            + f'<rect x="36" y="19.6" width="27.4" height="60" fill="none" stroke="{gold}" stroke-width="1.3"/>'
            + f'<path d="M41 33.6L58.4 33.6" stroke="{gold}" stroke-width="1"/>'
            + f'<text x="49.7" y="44.2" font-size="8.6" textLength="22" {schrift}>VOLKS</text>'
            + f'<text x="49.7" y="54.6" font-size="8.6" textLength="19" {schrift}>OPER</text>'
            + f'<path d="M41 59.4L58.4 59.4" stroke="{gold}" stroke-width="1"/>'
            + f'<path d="M49.7 64.6L52.4 68.6L49.7 72.6L47 68.6Z" fill="{gold}"/>'
            + f'<circle cx="43.4" cy="68.6" r="1.2" fill="{gold}"/><circle cx="56" cy="68.6" r="1.2" fill="{gold}"/>'
            + '</g>')


def _bild_lupe(uid: str) -> str:
    """Lupe mit Messingring und dunklem Holzgriff, schräg gelegt."""
    messing, griff, glas = "#c9a13b", "#4a2f1d", "#cfe6f2"
    return ('<ellipse cx="52" cy="90" rx="26" ry="3.4" fill="#000000" fill-opacity=".12"/>'
            + '<g transform="rotate(-40 50 52)">'
            + _pfad("M46.6 70.4L53.4 70.4L53.4 78L46.6 78Z", messing)
            + _pfad("M45.6 78L54.4 78L55.4 104C55.4 106.6 53 108 50 108C47 108 44.6 106.6 44.6 104Z", griff)
            + '<path d="M48 83L48 101" stroke="#ffffff" stroke-opacity=".25" stroke-width="1.6" '
              'stroke-linecap="round"/>'
            + f'<circle cx="50" cy="44" r="27" fill="{messing}" class="l"/>'
            + f'<circle cx="50" cy="44" r="21.4" fill="{glas}" class="l"/>'
            + '<path d="M36.6 38.6C38.6 31.6 44 27 50.6 26" fill="none" stroke="#ffffff" '
              'stroke-opacity=".9" stroke-width="3.4" stroke-linecap="round"/>'
            + '<path d="M38.2 46.4L38.2 46.4" stroke="#ffffff" stroke-opacity=".9" stroke-width="3.4" '
              'stroke-linecap="round"/>'
            + '</g>')


def _bild_osterei(uid: str) -> str:
    """Bunt bemaltes Osterei, an einem roten Band aufgehängt."""
    clip = f"oe{uid}"
    ei = "M50 33C61 33 70 51 70 66C70 79 61 87 50 87C39 87 30 79 30 66C30 51 39 33 50 33Z"
    zacken = "".join(f"L{x + 3.3:.1f} 57.5L{x + 6.6:.1f} 62" for x in range(26, 74, 7))
    punkte = "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{c}"/>'
                     for x, y, c in [(40, 47, "#f2c230"), (50, 43, "#3a86ff"), (60, 47, "#f2c230"),
                                     (36, 76, "#ffffff"), (46, 79, "#ffffff"), (56, 79, "#ffffff"),
                                     (64, 75, "#ffffff")])
    return ('<ellipse cx="50" cy="92" rx="18" ry="2.8" fill="#000000" fill-opacity=".12"/>'
            + '<path d="M50 6L50 33" stroke="#d7322b" stroke-width="2.6"/>'
            + _pfad("M50 12C45 6 39 8 41 12C43 15 47 13 50 12C53 13 57 15 59 12C61 8 55 6 50 12Z", "#d7322b")
            + f'<defs><clipPath id="{clip}"><path d="{ei}"/></clipPath></defs>'
            + _pfad(ei, "#ff6f91", linie=False)
            + f'<g clip-path="url(#{clip})">'
            + '<rect x="20" y="52" width="60" height="16" fill="#2a9d8f"/>'
            + f'<path d="M24 62L26 62{zacken}" fill="none" stroke="#f2c230" stroke-width="2.4" '
              'stroke-linejoin="round"/>'
            + '<rect x="20" y="70" width="60" height="20" fill="#8e5cc6"/>'
            + punkte
            + '<ellipse cx="42" cy="42" rx="3.4" ry="6" fill="#ffffff" fill-opacity=".45" transform="rotate(25 42 42)"/>'
            + '</g>'
            + _pfad(ei, "none")
            + _pfad("M50 30.6L53.6 33.4L46.4 33.4Z", "#d7322b"))


def _bild_origami(uid: str) -> str:
    """Gefalteter Papier-Tannenbaum aus drei Etagen mit hellen und dunklen Facetten."""
    gruen, gruen_d, gruen_h = "#3f9a4f", "#2b7039", "#6cbf6e"
    braun, braun_d = "#a8743f", "#7d5228"

    def poly(punkte, farbe, linie=True):
        d = "M" + "L".join(f"{x} {y}" for x, y in punkte) + "Z"
        return _pfad(d, farbe, linie=linie)

    teile = [poly([(45, 72), (55, 72), (55, 85), (45, 85)], braun),          # Stamm
             poly([(50, 72), (55, 72), (55, 85), (50, 85)], braun_d, linie=False),
             poly([(45, 72), (55, 72), (55, 85), (45, 85)], "none")]
    for spitze, unten, halb in ((40, 76, 28), (27, 59, 21), (13, 41, 14)):   # Etagen von unten
        links, rechts = (50 - halb, unten), (50 + halb, unten)
        falz = (50, unten - 4)                                                # eingeschlagene Kante
        teile += [poly([(50, spitze), links, falz], gruen_h, linie=False),
                  poly([(50, spitze), falz, rechts], gruen_d, linie=False),
                  poly([links, falz, rechts], gruen, linie=False),
                  poly([(50, spitze), links, rechts], "none"),
                  f'<path d="M50 {spitze}L50 {unten - 4}M{50 - halb} {unten}L50 {unten - 4}L{50 + halb} {unten}" '
                  f'fill="none" stroke="#1f4d29" stroke-width=".9" stroke-opacity=".7"/>']
    return ('<ellipse cx="50" cy="86" rx="26" ry="3.2" fill="#000000" fill-opacity=".12"/>'
            + "".join(teile))


def _bild_weste(uid: str) -> str:
    """Neongelbe Ordnerweste mit Reflexstreifen."""
    neon = "#dcef1d"
    innen = mische(neon, "#000000", 0.3)
    reflex = "#c9ccd1"
    form = ("M30 18L42 18L50 42L58 18L70 18C70 34 74 44 82 50L82 86Q82 89 79 89L21 89Q18 89 18 86"
            "L18 50C26 44 30 34 30 18Z")
    clip = f"ws{uid}"
    return (f'<g transform="translate(50 54) scale(.8) translate(-50 -54)">'
            '<ellipse cx="50" cy="93" rx="30" ry="3.2" fill="#000000" fill-opacity=".12"/>'
            + _pfad("M42 18Q50 23.5 58 18L50 42Z", innen)
            + f'<defs><clipPath id="{clip}"><path d="{form}"/></clipPath></defs>'
            + _pfad(form, neon, linie=False)
            + f'<g clip-path="url(#{clip})">'
              f'<rect x="0" y="60" width="100" height="6.4" fill="{reflex}"/>'
              f'<rect x="0" y="74" width="100" height="6.4" fill="{reflex}"/>'
              f'<rect x="33" y="10" width="6.4" height="50" fill="{reflex}"/>'
              f'<rect x="60.6" y="10" width="6.4" height="50" fill="{reflex}"/>'
              '<path d="M0 62.2H100M0 76.2H100" stroke="#ffffff" stroke-width=".9"/></g>'
            + _pfad(form, "none")
            + '<text x="50" y="56.4" text-anchor="middle" font-family="Arial Black, Arial, Helvetica, sans-serif" '
              'font-weight="900" font-size="7.2" fill="#1d1b18" textLength="22" '
              'lengthAdjust="spacingAndGlyphs">ORDNER</text>'
            + '</g>')


def _bild_icon(kuerzel: str) -> str:
    """Das Plan-Symbol eines Gegenstands groß in der Plakette (z. B. der Schneemann)."""
    from .katalog import KATALOG
    icon = KATALOG[kuerzel].icon
    icon = (icon.replace(' class="f"', ' fill="#ffffff"')
                .replace(' class="k"', ' fill="#231d17" fill-opacity=".85"')
                .replace(' class="w"', ' stroke="#f4efe6" stroke-width="4"'))
    return ('<ellipse cx="50" cy="87" rx="22" ry="3" fill="#000000" fill-opacity=".12"/>'
            '<g transform="translate(18 14) scale(.64)" fill="none" stroke="#231d17" stroke-width="4.4" '
            f'stroke-linejoin="round" stroke-linecap="round">{icon}</g>')


def _bild_oachkatzl(uid: str) -> str:
    """Kugelrundes, sattes Eichhörnchen (Oachkatzl) mit Pinselohren und buschigem Schwanz,
    hält ein angebissenes Stück Langos; daneben eine kleine Knoblauchfahne."""
    fell, dunkel, hell, nase = "#c2591f", "#8e3c12", "#f3e2c4", "#2b1d14"
    langos, langos_d = "#e9b65a", "#c98a2e"
    return ('<ellipse cx="48" cy="94" rx="30" ry="3" fill="#000000" fill-opacity=".12"/>'
            + _pfad("M56 90C84 92 95 72 89 54C85 42 93 30 87 20C81 10 65 8 60 18"
                    "C57 26 65 29 70 34C76 44 71 56 66 64C62 74 58 80 52 85Z", fell)
            + '<path d="M84 26C88 36 82 46 84 56M80 64C78 72 72 80 64 84" fill="none" '
              f'stroke="{dunkel}" stroke-width="1.6" stroke-linecap="round"/>'
            + f'<ellipse cx="44" cy="72" rx="24" ry="21" fill="{fell}" class="l"/>'
            + f'<ellipse cx="44" cy="76" rx="15" ry="14" fill="{hell}"/>'
            + f'<ellipse cx="33" cy="92" rx="8" ry="4" fill="{fell}" class="l"/>'
            + f'<ellipse cx="55" cy="92" rx="8" ry="4" fill="{fell}" class="l"/>'
            + _pfad("M31 33L27 15L39 26Z", fell) + _pfad("M57 33L61 15L49 26Z", fell)
            + f'<path d="M27 15l-2.5-3.5M27 15l0-4.5M27 15l2.5-3.5M61 15l-2.5-3.5M61 15l0-4.5M61 15l2.5-3.5" '
              f'fill="none" stroke="{dunkel}" stroke-width="2" stroke-linecap="round"/>'
            + f'<ellipse cx="44" cy="40" rx="17" ry="15" fill="{fell}" class="l"/>'
            + f'<ellipse cx="44" cy="48" rx="10" ry="6.5" fill="{hell}"/>'
            + f'<circle cx="37.5" cy="38" r="3.2" fill="{nase}"/><circle cx="50.5" cy="38" r="3.2" fill="{nase}"/>'
            + '<circle cx="38.6" cy="36.9" r="1" fill="#ffffff"/><circle cx="51.6" cy="36.9" r="1" fill="#ffffff"/>'
            + f'<ellipse cx="44" cy="45" rx="2.6" ry="1.9" fill="{nase}"/>'
            + f'<path d="M44 46.8v2M44 48.8c-1.5 1.6-3.6 1.6-4.6 0M44 48.8c1.5 1.6 3.6 1.6 4.6 0" '
              f'fill="none" stroke="{nase}" stroke-width="1.3" stroke-linecap="round"/>'
            + _pfad("M32 60C32 54 40 52 46 53C53 54 57 57 56 61C55 64 51 63 49 65"
                    "C46 67 40 68 36 66C33 65 32 63 32 60Z", langos)
            + "".join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="{langos_d}"/>'
                      for x, y in [(38, 58), (44, 57), (49, 59), (41, 62), (36, 63)])
            + f'<ellipse cx="31" cy="61" rx="4.4" ry="3.6" fill="{fell}" class="l"/>'
            + f'<ellipse cx="57" cy="61" rx="4.4" ry="3.6" fill="{fell}" class="l"/>'
            + '<path d="M12 42c2-2.4 4 2.4 6 0s4 2.4 6 0M10 50c2-2.4 4 2.4 6 0s4 2.4 6 0" fill="none" '
              'stroke="#8fae4a" stroke-width="1.8" stroke-linecap="round"/>')


def _bild_opferkerze(uid: str) -> str:
    """Weiße Opferkerze in einem roten Glas, frisch ausgepustet: der Docht qualmt noch."""
    glas, glas_d, wachs, wachs_d = "#c8342b", "#9b2620", "#f7f1e3", "#e3d8bf"
    return ('<ellipse cx="50" cy="91" rx="22" ry="3" fill="#000000" fill-opacity=".12"/>'
            + _pfad("M35 34C35 30.5 65 30.5 65 34V60H35Z", wachs)
            + _pfad("M35 34C35 30.5 65 30.5 65 34C65 37.5 35 37.5 35 34Z", wachs_d)
            + _pfad("M57 36C57 41 60 42 60 46C60 49 56 49 56 46C56 42 54 40 54 36.5Z", wachs)
            + _pfad("M29 56H71L66 89H34Z", glas)
            + '<path d="M36 61L38 84" fill="none" stroke="#ffffff" stroke-opacity=".55" stroke-width="3" '
              'stroke-linecap="round"/>'
            + _pfad("M29 56H71", glas_d)
            + '<path d="M50 33.5V26.5C50 25 51.5 24 52.5 24.5" fill="none" stroke="#231d17" '
              'stroke-width="2.4" stroke-linecap="round"/>'
            + '<path d="M51 21C47 17 54 14 50 9.5S53 3 50 -1M56 19C53.5 16 58 13.5 55.5 10" fill="none" '
              'stroke="#9a9a9a" stroke-width="2.2" stroke-linecap="round"/>')


def _bild_orangenpunsch(uid: str) -> str:
    """Rotes Punschhäferl mit dampfendem Orangenpunsch, Orangenscheibe am Rand und Zimtstange."""
    haeferl, haeferl_d, punsch = "#b3262d", "#8a1c22", "#e3781f"
    orange, orange_h = "#f39a2b", "#f9c66a"
    return ('<ellipse cx="48" cy="90" rx="26" ry="3" fill="#000000" fill-opacity=".12"/>'
            + '<path d="M44 30c-4-5 4-8 0-13M56 30c-4-5 4-8 0-13" fill="none" stroke="#9a9a9a" '
              'stroke-width="2.2" stroke-linecap="round"/>'
            + _pfad("M68 50C82 50 84 74 68 74V67C75 67 75 57 68 57Z", haeferl)
            + _pfad("M27 42H69V78C69 84 65 88 59 88H37C31 88 27 84 27 78Z", haeferl)
            + _pfad("M27 42C27 38 69 38 69 42C69 46 27 46 27 42Z", punsch)
            + '<path d="M60 43L71 20" fill="none" stroke="#7a4a24" stroke-width="4.4" stroke-linecap="round"/>'
            + '<path d="M48 58l0 18M40 63l16 8M40 71l16-8" fill="none" stroke="#ffffff" stroke-width="2.4" '
              'stroke-linecap="round" stroke-opacity=".9"/>'
            + f'<circle cx="31" cy="36" r="10" fill="{orange}" class="l"/>'
            + f'<circle cx="31" cy="36" r="7" fill="{orange_h}"/>'
            + '<path d="M31 29v14M24 36h14M26 31l10 10M36 31L26 41" fill="none" stroke="#ffffff" '
              'stroke-width="1.2" stroke-opacity=".9"/>')


def _bild_orangen(uid: str) -> str:
    """Eine Holzsteige voller Orangen, die mittlere mit Blatt."""
    orange, hell, dunkel = "#f39a2b", "#f9c66a", "#c9651a"
    holz, holz_d = "#c48b55", "#8a5a32"

    def frucht(cx: float, cy: float, r: float) -> str:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{orange}" class="l"/>'
                f'<path d="M{cx - r * .62:.1f} {cy - r * .05:.1f}A{r * .62:.1f} {r * .62:.1f} 0 0 1 '
                f'{cx - r * .1:.1f} {cy - r * .6:.1f}" fill="none" stroke="{hell}" stroke-width="2.4" '
                f'stroke-linecap="round"/>'
                + "".join(f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r=".8" fill="{dunkel}"/>'
                          for dx, dy in ((.35, .1), (.15, .4), (.5, .45), (-.2, .3))))
    return ('<ellipse cx="50" cy="88" rx="34" ry="3" fill="#000000" fill-opacity=".12"/>'
            + frucht(30, 53, 13) + frucht(70, 53, 13) + frucht(50, 47, 14.5)
            + '<path d="M50 32.6L51.4 28.4" fill="none" stroke="#6b4a2a" stroke-width="2.2" stroke-linecap="round"/>'
            + _pfad("M51.2 29.6C55 24 62.4 22.8 66 25.6C62.4 30.8 55.6 32 51.2 29.6Z", "#5fae5a")
            + '<path d="M53.6 29C57 27.6 60.4 26.6 63.4 26.2" fill="none" stroke="#3f7d4e" stroke-width="1.1" stroke-linecap="round"/>'
            + _pfad("M16 59H84V86H16Z", holz)
            + f'<path d="M16 68H84M16 77H84" stroke="{holz_d}" stroke-width="1.6"/>'
            + _pfad("M16 59H24V86H16Z", holz_d) + _pfad("M76 59H84V86H76Z", holz_d)
            + "".join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#5a3a22"/>'
                      for x in (20, 80) for y in (63.5, 72.5, 81.5)))


BILDER = {"oliven": _bild_oliven, "objektiv": _bild_objektiv, "ovomaltine": _bild_ovomaltine,
          "obstler": _bild_obstler, "oel": _bild_oel,
          "ottakringer": _bild_ottakringer, "hund": _bild_hund, "oregano": _bild_oregano,
          "ouzo": _bild_ouzo, "ordner": _bild_ordner,
          "oblaten": _bild_oblaten, "obstkorb": _bild_obstkorb,
          "hopptimist": _bild_hopptimist, "programmheft": _bild_programmheft,
          "lupe": _bild_lupe, "osterei": _bild_osterei,
          "origami": _bild_origami, "weste": _bild_weste,
          "oachkatzl": _bild_oachkatzl, "opferkerze": _bild_opferkerze,
          "orangenpunsch": _bild_orangenpunsch, "orangen": _bild_orangen,
          "hund_schwarz": _bild_hund_schwarz, "hund_beige": _bild_hund_beige,
          "kuh": _bild_kuh, "schaf": _bild_schaf}


# ---------------------------------------------------------------------------

def portraet_svg(aussehen: dict, name: str, uid: str, hintergrund: str,
                 rand: str, opfer: bool = False) -> str:
    """Eine runde Plakette (viewBox 100 x 100) mit Portrait oder Gegenstandsbild."""
    clip = f"pc{uid}"
    teile = [f'<svg class="portraet" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">',
             f'<defs><clipPath id="{clip}"><circle cx="50" cy="50" r="47"/></clipPath></defs>',
             f'<circle cx="50" cy="50" r="47" fill="{hintergrund}"/>',
             f'<g clip-path="url(#{clip})">']
    bild = aussehen.get("bild")
    if bild == "dose":
        teile.append(_bild_dose(_farbe(aussehen.get("farbe"), FARBEN, "#ef8a22"), uid))
    elif bild in BILDER:
        teile.append(BILDER[bild](uid))
    elif bild and bild.startswith("icon:"):   # Symbol eines Gegenstands aus dem Katalog
        teile.append(_bild_icon(bild.split(":", 1)[1]))
    else:
        haut, schatten = HAUT.get(aussehen.get("haut", "hell"), HAUT["hell"])
        frisur = aussehen.get("frisur", "kurz")
        haar = _farbe(aussehen.get("haare"), HAARE, HAARE["braun"])
        bartfarbe = _farbe(aussehen.get("bartfarbe") or aussehen.get("haare"), HAARE, HAARE["braun"])
        extras = aussehen.get("extras", [])
        helm = aussehen.get("helm")
        unten, oben = _oberteil(aussehen.get("oberteil", "shirt"),
                                _farbe(aussehen.get("oberteil_farbe"), FARBEN, None),
                                _farbe(aussehen.get("oberteil_farbe2"), FARBEN, None), uid,
                                aussehen.get("krawatte", "lang"),
                                _farbe(aussehen.get("oberteil_saum"), FARBEN, None), haut,
                                aussehen.get("aufdruck"), aussehen.get("aufdruck_farbe"),
                                aussehen.get("oberteil_muster"))
        extra = {}                              # "brille:rot" -> {"brille": "rot"}
        for e in extras:
            k, _, v = str(e).partition(":")
            extra[k] = v
        bedeckt = any(k in extra for k in ("cap", "kopftuch", "zylinder"))
        mit_muetze = "muetze" in extra or "bommelmuetze" in extra   # Haare an den Seiten bleiben sichtbar
        teile.append('<g transform="translate(-4 -10.8) scale(1.08)">')   # Kopf und Oberkörper
        if not helm:
            if frisur in ("bob", "mittelscheitel", "lang", "mittellang", "mittellang_kurz", "locken_lang",
                          "locken_mittel", "locken_kinn", "wellen_lang", "bob_kurz", "pixie_lang"):
                teile.append(_haare_hinten(frisur, haar))   # hinter Hals und Schultern
            if frisur == "pferdeschwanz":
                teile.append(_pferdeschwanz(haar))
        teile.append(unten)
        if not helm and frisur == "zopf":
            teile.append(_zopf(haar))
        if not helm and frisur == "zoepfe":
            teile.append(_zoepfe(haar))
        teile.append(_hals(schatten))
        if "halsband" in extra:
            teile.append(_halsband(_farbe(extra["halsband"], FARBEN, "#1d1d21")))
        teile.append(oben)
        if "perlenkette" in extra:
            teile.append(_perlenkette())
        if "halstuch" in extra:
            teile.append(_halstuch(_farbe(extra["halstuch"] or "rot", FARBEN, FARBEN["rot"])))
        teile.append(_kopf(haut))
        if aussehen.get("bart"):
            teile.append(_bart(aussehen["bart"], bartfarbe))
        wange = 56.2 if aussehen.get("bart") else 58.2   # mit Bart höher, damit es auf der Haut bleibt
        if "regenbogen" in extra:                # aufgemalt: links, bei "beide" auf beiden Wangen
            teile.append(_regenbogen(40.2, wange))
            if extra["regenbogen"] == "beide":
                teile.append(_regenbogen(59.8, wange))
        if "prideflagge" in extra:
            teile.append(_prideflagge(40.8, wange - 0.8))
        if helm:
            teile.append(_helm(_farbe(helm, FARBEN, HELMFARBEN[0]), uid,
                               _farbe(aussehen.get("helm2"), FARBEN, None)))
        else:
            if frisur == "dutt" and not bedeckt and not mit_muetze:
                teile.append(_dutt(haar))
            if frisur == "manbun" and not bedeckt and not mit_muetze:
                teile.append(_manbun(haar))
            if not bedeckt:
                teile.append(_haare_vorne(frisur, haar, name))
            if "cap" in extra:
                teile.append(_cap(_farbe(extra["cap"] or "rot", FARBEN, FARBEN["rot"])))
            if mit_muetze:
                schluessel = "bommelmuetze" if "bommelmuetze" in extra else "muetze"
                teile.append(_muetze(_farbe(extra[schluessel] or "grau", FARBEN, "#8b9097"),
                                     bommel=schluessel == "bommelmuetze"))
            if "baskenmuetze" in extra:
                teile.append(_baskenmuetze(_farbe(extra["baskenmuetze"] or "schwarz", FARBEN, FARBEN["schwarz"])))
            if "schiebermuetze" in extra:
                teile.append(_schiebermuetze(_farbe(extra["schiebermuetze"] or "#7a6a55", FARBEN, "#7a6a55")))
            if "zipfelmuetze" in extra:
                teile.append(_zipfelmuetze(_farbe(extra["zipfelmuetze"] or "rot", FARBEN, FARBEN["rot"])))
            if "kopftuch" in extra:
                teile.append(_kopftuch(_farbe(extra["kopftuch"] or "blau", FARBEN, FARBEN["blau"]),
                                      bunt=extra["kopftuch"] == "bunt"))
            if "zylinder" in extra:
                teile.append(_zylinder())
            if "blumenkranz" in extra:
                teile.append(_blumenkranz())
            if "brille" in extra:
                teile.append(_brille(_farbe(extra["brille"], FARBEN, None) if extra["brille"] else None))
            if "sonnenbrille" in extra:
                teile.append(_sonnenbrille(_farbe(extra["sonnenbrille"], FARBEN, None) if extra["sonnenbrille"] else None))
        teile.append("</g>")
    teile.append("</g>")
    teile.append(f'<circle cx="50" cy="50" r="47" fill="none" stroke="{rand}" '
                 f'stroke-width="{3.2 if opfer else 2.2}"/>')
    teile.append("</svg>")
    return "".join(teile)
