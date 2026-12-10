"""Setzt Rätsel als druckfertige HTML-Seiten (A4) – daraus wird das PDF.

Seiten:  Spielregeln · je Fall eine Doppelseite · Lösungen (mit Lösungsweg).

Doppelseite: links Einleitung, Personen (Portrait, Name, Kürzel, Hinweis) und
Legende; rechts nur die Karte und darunter ein leeres Probierraster. Ein Feld ist
in jedem Fall gleich groß (FELD_MM), ein 6x6-Plan ist also kleiner als ein 9x9-Plan.

Farben und Schriften kommen aus der Tabelle [stil] des jeweiligen Falls, so
dass jedes Rätsel seinen eigenen Look haben kann.
"""

from __future__ import annotations

import html
import math
import re
from pathlib import Path

from . import vorwort
from .fall import Fall
from .generator import Raetsel
from .katalog import Objekt
from .portraets import mische, portraet_svg

ZELLE = 100
FELD_MM = 15.0       # Kantenlänge eines Felds auf der Karte (rechte Seite), höchstens
PROBIER_MM = 9.0     # ... im Probierraster darunter
LOESUNG_MM = 7.5     # ... auf den Lösungsseiten


def feldgroessen(n_max: int) -> tuple[float, float, float]:
    """(Karte, Probierraster, Lösungskarte) in mm. Gilt für das ganze Buch, damit
    jedes Feld überall gleich groß ist. Bis 9x9 sind es 15 mm; bei größeren Plänen
    wird es so viel kleiner, dass Karte und Probierraster auf die rechte Seite
    passen (10x10: 14,5 mm, 11x11: 13,2 mm)."""
    k = n_max + (RAND + 12) / ZELLE          # Plan plus Rand für die Koordinaten
    feld = min(FELD_MM, 176 / k, 248 / (1.6 * k))
    feld = math.floor(feld * 10) / 10
    return feld, round(feld * 0.6, 2), round(feld * 0.5, 2)
RAND = 56   # Platz für die Koordinaten A–H / 1–8
SCHRIFT_ORDNER = Path(__file__).resolve().parent.parent / "schriften"

# Verfügbare Schriften: Name -> [(Datei, Gewicht, Stil)]
SCHRIFTEN = {
    "Special Elite": [("SpecialElite-Regular.ttf", 400, "normal")],
    "Crimson Pro": [("CrimsonPro-Regular.ttf", 400, "normal"),
                    ("CrimsonPro-SemiBold.ttf", 600, "normal"),
                    ("CrimsonPro-Italic.ttf", 400, "italic")],
}

STANDARD_STIL = {
    "akzent": "#b3261e",          # Farbe für Überschriften-Details und das "Opfer"
    "tinte": "#231d17",           # Text- und Linienfarbe
    "titelschrift": "Special Elite",
    "textschrift": "Crimson Pro",
}


def _e(s: str) -> str:
    return html.escape(s, quote=True)


def stil_von(fall: Fall | None) -> dict:
    s = dict(STANDARD_STIL)
    if fall is not None:
        s.update(fall.stil)
    return s


def _stil_attr(fall: Fall | None) -> str:
    s = stil_von(fall)
    return (f'style="--akzent:{s["akzent"]};--tinte:{s["tinte"]};'
            f"--titel:'{s['titelschrift']}';--text:'{s['textschrift']}'\"")


# ---------------------------------------------------------------------------
# Plan als SVG
# ---------------------------------------------------------------------------

def _svg_kopf(klasse: str, breite: float, feld_mm: float) -> str:
    mm = breite / ZELLE * feld_mm
    return (f'<svg class="{klasse}" viewBox="0 0 {breite} {breite}" '
            f'style="width:{mm:.2f}mm;height:{mm:.2f}mm" xmlns="http://www.w3.org/2000/svg">')


def plan_svg(fall: Fall, loesung: dict | None = None, feld_mm: float = FELD_MM) -> str:
    n = fall.n
    breite = RAND + n * ZELLE + 12
    teile = [_svg_kopf("plan", breite, feld_mm)]

    for r in range(n):
        for c in range(n):
            bereich = fall.bereiche[fall.plan[r][c]]
            x, y = RAND + c * ZELLE, RAND + r * ZELLE
            teile.append(f'<rect x="{x}" y="{y}" width="{ZELLE}" height="{ZELLE}" '
                         f'fill="{bereich.farbe}"/>')
            if bereich.gesperrt:
                # Schraffur: gehört nicht zum Rätsel. Hell auf dunklen Farben, sonst dunkel.
                strich = "#ffffff" if _dunkel(bereich.farbe) else "#231d17"
                teile.append(f'<path d="{_schraffur(x, y)}" stroke="{strich}" '
                             f'stroke-opacity="0.28" stroke-width="4" fill="none"/>')
            if bereich.streifen and c % 2 == 0:
                teile.append(f'<rect x="{x}" y="{y}" width="{ZELLE}" height="{ZELLE}" '
                             f'fill="#000" fill-opacity="0.045"/>')

    for i in range(1, n):
        p = RAND + i * ZELLE
        teile.append(f'<line x1="{p}" y1="{RAND}" x2="{p}" y2="{RAND + n * ZELLE}" class="raster"/>')
        teile.append(f'<line x1="{RAND}" y1="{p}" x2="{RAND + n * ZELLE}" y2="{p}" class="raster"/>')

    for kuerzel, zellen, richtung, drehung in fall.stuecke:
        o = fall.katalog[kuerzel]
        r, c = zellen[0]
        x, y = RAND + c * ZELLE, RAND + r * ZELLE
        farbe = next((fall.objektfarben[z] for z in zellen if tuple(z) in fall.objektfarben), None)
        teile.append(objekt_svg(o, x, y, richtung, drehung, farbe))

    for r in range(n):
        for c in range(n):
            x, y = RAND + c * ZELLE, RAND + r * ZELLE
            if c + 1 < n and fall.plan[r][c] != fall.plan[r][c + 1]:
                teile.append(f'<line x1="{x + ZELLE}" y1="{y}" x2="{x + ZELLE}" '
                             f'y2="{y + ZELLE}" class="grenze"/>')
            if r + 1 < n and fall.plan[r][c] != fall.plan[r + 1][c]:
                teile.append(f'<line x1="{x}" y1="{y + ZELLE}" x2="{x + ZELLE}" '
                             f'y2="{y + ZELLE}" class="grenze"/>')
    teile.append(f'<rect x="{RAND}" y="{RAND}" width="{n * ZELLE}" height="{n * ZELLE}" '
                 f'class="aussen"/>')

    for i in range(n):
        teile.append(f'<text x="{RAND + i * ZELLE + ZELLE / 2}" y="{RAND - 16}" '
                     f'class="koord">{"ABCDEFGHIJKL"[i]}</text>')
        teile.append(f'<text x="{RAND - 24}" y="{RAND + i * ZELLE + ZELLE / 2 + 11}" '
                     f'class="koord">{i + 1}</text>')

    if loesung:
        for p, (r, c) in loesung.items():
            person = fall.personen[p]
            cx, cy = RAND + c * ZELLE + ZELLE / 2, RAND + r * ZELLE + ZELLE / 2
            klasse = "kreis opfer" if person.opfer else "kreis"
            teile.append(f'<circle cx="{cx}" cy="{cy}" r="34" class="{klasse}"/>')
            teile.append(f'<text x="{cx}" y="{cy + 11}" class="marke">{_e(person.kurz)}</text>')

    teile.append("</svg>")
    return "".join(teile)


def probier_svg(fall: Fall, feld_mm: float = PROBIER_MM) -> str:
    """Leeres, weißes Raster mit Bereichsgrenzen und Koordinaten zum Ausprobieren,
    ohne Farben und ohne Gegenstände."""
    n = fall.n
    breite = RAND + n * ZELLE + 12
    teile = [_svg_kopf("plan probier", breite, feld_mm),
             f'<rect x="{RAND}" y="{RAND}" width="{n * ZELLE}" height="{n * ZELLE}" fill="#fff"/>']
    for r in range(n):
        for c in range(n):
            if fall.bereiche[fall.plan[r][c]].gesperrt:
                x, y = RAND + c * ZELLE, RAND + r * ZELLE
                teile.append(f'<path d="{_schraffur(x, y)}" stroke="#231d17" stroke-opacity="0.18" '
                             f'stroke-width="4" fill="none"/>')
    for i in range(1, n):
        p = RAND + i * ZELLE
        teile.append(f'<line x1="{p}" y1="{RAND}" x2="{p}" y2="{RAND + n * ZELLE}" class="raster"/>')
        teile.append(f'<line x1="{RAND}" y1="{p}" x2="{RAND + n * ZELLE}" y2="{p}" class="raster"/>')
    for r in range(n):
        for c in range(n):
            x, y = RAND + c * ZELLE, RAND + r * ZELLE
            if c + 1 < n and fall.plan[r][c] != fall.plan[r][c + 1]:
                teile.append(f'<line x1="{x + ZELLE}" y1="{y}" x2="{x + ZELLE}" '
                             f'y2="{y + ZELLE}" class="grenze"/>')
            if r + 1 < n and fall.plan[r][c] != fall.plan[r + 1][c]:
                teile.append(f'<line x1="{x}" y1="{y + ZELLE}" x2="{x + ZELLE}" '
                             f'y2="{y + ZELLE}" class="grenze"/>')
    teile.append(f'<rect x="{RAND}" y="{RAND}" width="{n * ZELLE}" height="{n * ZELLE}" '
                 f'class="aussen"/>')
    for i in range(n):
        teile.append(f'<text x="{RAND + i * ZELLE + ZELLE / 2}" y="{RAND - 14}" '
                     f'class="koord">{"ABCDEFGHIJKL"[i]}</text>')
        teile.append(f'<text x="{RAND - 26}" y="{RAND + i * ZELLE + ZELLE / 2 + 15}" '
                     f'class="koord">{i + 1}</text>')
    teile.append("</svg>")
    return "".join(teile)


def _umfaerben(icon: str, farbe: str | None) -> str:
    """Ersetzt die erste Füllfarbe des Icons (die Hauptfläche) überall durch farbe."""
    if not farbe:
        return icon
    m = re.search(r"fill:(#[0-9a-fA-F]{3,6})", icon)
    return icon.replace(f"fill:{m.group(1)}", f"fill:{farbe}") if m else icon


def objekt_svg(o: Objekt, x: float, y: float, richtung: str | None, drehung: int = 0,
               farbe: str | None = None) -> str:
    """Ein Stück auf dem Plan; (x, y) = linke obere Ecke des ersten Felds.
    drehung = Vierteldrehungen im Uhrzeigersinn (große Stücke: 0 oder 2).
    farbe = eigene Farbe für die Hauptfläche (aus [objektfarben] der Fall-Datei)."""
    klasse = "obj frei" if o.besetzbar else "obj fest"
    if richtung is None:
        trafo = (f"translate({x + 50} {y + 50}) rotate({90 * drehung}) "
                 f"translate(-36 -36) scale(0.72)")
        return f'<g class="{klasse}" transform="{trafo}">{_umfaerben(o.icon, farbe)}</g>'
    # breites Icon (200 x 100), leicht eingerückt; senkrecht = um 90° gedreht
    if richtung == "h":
        mitte = (x + 100, y + 50)
        trafo = f"translate({x + 6} {y + 10}) scale(0.94 0.8)"
    else:
        mitte = (x + 50, y + 100)
        trafo = f"translate({x + 90} {y + 6}) rotate(90) scale(0.94 0.8)"
    if drehung:
        trafo = f"rotate({90 * drehung} {mitte[0]} {mitte[1]}) " + trafo
    return f'<g class="{klasse}" transform="{trafo}">{_umfaerben(o.icon2, farbe)}</g>'


def _dunkel(farbe: str) -> bool:
    f = farbe.lstrip("#")
    if len(f) != 6:
        return False
    r, g, b = (int(f[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 0.45


def _schraffur(x: float, y: float) -> str:
    """Diagonale Linien in einem Feld (100 x 100)."""
    teile = []
    for d in range(-80, 100, 20):
        x1, y1 = x + max(0, d), y + max(0, -d)
        x2, y2 = x + min(100, d + 100), y + min(100, 100 - d)
        teile.append(f"M{x1} {y1 + 0}L{x2} {y2}")
    return "".join(teile)


def icon_svg(o: Objekt) -> str:
    klasse = "obj frei" if o.besetzbar else "obj fest"
    return f'<svg class="icon" viewBox="0 0 100 100"><g class="{klasse}">{o.icon}</g></svg>'


def _chip(person) -> str:
    klasse = "chip rot" if person.opfer else "chip"
    return f'<span class="{klasse}">{_e(person.kurz)}</span>'


# ---------------------------------------------------------------------------
# Seiten
# ---------------------------------------------------------------------------

def _seite_regeln(fall: Fall | None) -> str:
    return f"""
<section class="seite regeln" {_stil_attr(fall)}>
  <div class="kopf"><div class="akte">Vor dem ersten Fall</div>
  <h1>So wird ermittelt</h1></div>
  <p class="intro">In jedem Fall ist einem „Opfer“ etwas zugestoßen. Mal traf es einen
  Becher Kölsch, mal ein verschwundenes Plätzchen. Alle Beteiligten befanden sich in diesem
  Moment irgendwo auf dem Plan. Deine Aufgabe: Setze jede Person an ihren Platz und
  entlarve so den oder die ÜbeltäterIn.</p>

  <h2>Die Regeln</h2>
  <ol class="regelliste">
    <li><b>Eine Person pro Zeile und Spalte.</b> In jeder Zeile und in jeder Spalte
        des Plans befindet sich genau eine Person, auch das „Opfer“.</li>
    <li><b>Wo man stehen kann.</b> Personen stehen auf freien Feldern oder auf
        Gegenständen mit <span class="ok">✓</span> (z.&nbsp;B. Sitz, Sessel, Bank). Felder mit
        Gegenständen mit <span class="nein">✕</span> (z.&nbsp;B. Tisch, Spind, Tor) sind blockiert.
        Die Legende auf der linken Seite zeigt, was was ist.</li>
    <li><b>Bereiche.</b> Dicke Linien teilen den Plan in Bereiche. Ein Bereich zählt
        als ein Raum, egal wie groß er ist. Schraffierte Bereiche sind <i>gesperrt</i>
        und gehören nicht zum Fall: Dort war niemand.</li>
    <li><b>Der oder die ÜbeltäterIn.</b> Es war die <i>einzige</i> Person, die sich mit dem
        „Opfer“ im selben Bereich befand. Im Bereich des „Opfers“ ist also genau eine
        weitere Person.</li>
    <li><b>Ein Hinweis pro Person.</b> Zu jeder verdächtigen Person gibt es genau
        einen Hinweis. In großen Fällen gibt es manchmal auch einen zum „Opfer“.
        Kein Hinweis kommt doppelt vor. Alle Hinweise sind wahr.
        Jeder Fall hat genau eine Lösung und sie lässt sich ohne Raten finden.</li>
  </ol>

  <p class="aufbau">Jeder Fall steht auf einer Doppelseite. Links findest du die Geschichte,
    alle Beteiligten mit ihrem Hinweis und die Gegenstände. Rechts liegt die Karte, darunter
    ein leeres Probierfeld für Bleistift-Notizen und die Farben der Bereiche. Das Kürzel in
    Klammern hinter jedem Namen kannst du in die Felder schreiben.</p>

  <h2>Kleines Wörterbuch</h2>
  <dl class="woerter">
    <dt>direkt neben</dt><dd>auf einem Nachbarfeld links, rechts, darüber oder darunter,
      nicht schräg und <i>im selben Bereich</i>. Bereichsgrenzen sind Wände:
      Wer auf der Tribüne steht, ist nie „neben dem Tor“.</dd>
    <dt>schräg nebeneinander</dt><dd>zwei Personen auf diagonal benachbarten Feldern im
      selben Bereich.</dd>
    <dt>weiter links / oben …</dt><dd>in irgendeiner Spalte weiter links bzw. Zeile weiter
      oben, nicht unbedingt direkt daneben.</dd>
    <dt>genau zwei Zeilen über …</dt><dd>zählt nur die Zeilen: Zeile 3 liegt genau zwei Zeilen
      über Zeile 5. Die Spalte ist egal.</dd>
    <dt>in derselben Zeile wie …</dt><dd>irgendwo in dieser Zeile des Plans, auch in einem
      anderen Bereich (Spalte genauso).</dd>
    <dt>äußerer Rand</dt><dd>die äußerste Zeile oder Spalte des Plans.</dd>
    <dt>allein im Bereich</dt><dd>sonst niemand war in diesem Bereich, auch nicht das „Opfer“.</dd>
  </dl>

  <h2>Tipps</h2>
  <ul class="tipps">
    <li>Schreib die Kürzel mit Bleistift ins Probierfeld und streiche Felder durch,
        die nicht in Frage kommen.</li>
    <li>Schau dir die Bereiche an: Zwei Personen, die beide in einen Bereich über
        nur zwei Zeilen müssen, belegen genau diese beiden Zeilen.</li>
    <li>Hat das „Opfer“ keinen eigenen Hinweis, steht es am Ende auf dem einzigen
        Feld, das noch übrig bleibt.</li>
    <li>Wer nicht weiterkommt, findet hinten im Buch zu jedem Fall einen kurzen
        Lösungsweg.</li>
  </ul>
</section>"""


# Feste Texte auf den Fallseiten und im Lösungsblock, je nach  sprache = "..."  im Fall
TEXTE = {
    "de": {"fall": "Fall", "beteiligte": "Die Beteiligten", "gegenstaende": "Gegenstände",
           "wer": "Wer war's?", "bereiche": "Bereiche", "gesperrt": "gesperrt", "opfer": "„Opfer“",
           "einzige": "als einzige Person mit", "weg": "Lösungsweg", "nur": "nur",
           "stufen": {}},
    "it": {"fall": "Caso", "beteiligte": "I presenti", "gegenstaende": "Oggetti",
           "wer": "Chi è stato?", "bereiche": "Stanze", "gesperrt": "chiuso", "opfer": "„vittima“",
           "einzige": "unica persona", "weg": "Soluzione", "nur": "solo",
           "stufen": {"leicht": "facile", "mittel": "medio", "schwer": "difficile"}},
}

# Gegenstandsnamen für die Legende auf Italienisch
OBJEKTE_IT = {
    "Sd": "Scrivania", "St": "Sedia", "Pf": "Pianta", "Ti": "Tavolo", "Sm": "Pupazzo di neve",
    "Wb": "Albero di Natale", "Rg": "Scaffale", "Be": "Letto", "Wa": "Lavandino", "Sr": "Armadio",
    "He": "Fornello", "Kü": "Frigorifero", "So": "Divano", "Bw": "Vasca da bagno", "Bo": "Boiler",
    "Wc": "Water", "Se": "Poltrona", "Ba": "Panchina", "Fe": "Televisore", "Te": "Tappeto",
}


def _t(f: Fall, schluessel: str):
    return TEXTE.get(f.sprache, TEXTE["de"])[schluessel]


def _objektname(f: Fall, k: str) -> str:
    if f.sprache == "it" and k in OBJEKTE_IT:
        return OBJEKTE_IT[k]
    return f.katalog[k].name


def _legende_bereiche(f: Fall) -> str:
    """Bereiche mit ihren Farben: steht auf der rechten Seite neben der Karte."""
    eintraege = "".join(
        f'<li><span class="farbfeld" style="background:{b.farbe}"></span>'
        f'<span>{_e(b.name)}{f" <i>({_t(f, 'gesperrt')})</i>" if b.gesperrt else ""}</span></li>'
        for b in f.bereiche.values())
    klasse = "bereichsliste zweispaltig" if len(f.bereiche) > 14 else "bereichsliste"
    return f'<div class="{klasse}"><h3>{_t(f, "bereiche")}</h3><ul>{eintraege}</ul></div>'


def _legende(f: Fall) -> str:
    """Gegenstände mit ✓ / ✕: steht auf der linken Seite."""
    arten = []
    for z in f.zellen():
        o = f.objekt(z)
        if o and o.kuerzel not in arten:
            arten.append(o.kuerzel)
    kat = f.katalog
    arten.sort(key=lambda k: (not kat[k].besetzbar, _objektname(f, k)))
    def zeichen(k):
        if k in f.nur_fuer:          # "nur Leon" statt Haken
            return f'<span class="nur">{_t(f, "nur")} {_e(f.nur_fuer[k])}</span>'
        return (f'<span class="{"ok" if kat[k].besetzbar else "nein"}">'
                f'{"✓" if kat[k].besetzbar else "✕"}</span>')
    gegenstaende_html = "".join(
        f'<li>{icon_svg(kat[k])}<span>{_e(_objektname(f, k))}</span>{zeichen(k)}</li>' for k in arten)
    return f'<ul class="legende">{gegenstaende_html}</ul>'


def _spalten(anzahl: int) -> int:
    """Personenkarten: möglichst wenige Reihen, aber nicht zu schmal."""
    if anzahl <= 4:
        return anzahl
    if anzahl <= 6:
        return 3
    if anzahl <= 8:
        return 4
    if anzahl <= 10:
        return 5
    return 4


def _karten(r: Raetsel) -> str:
    f = r.fall
    stil = stil_von(f)
    hintergrund = mische(stil["akzent"], "#ffffff", 0.86)
    hinweis_von: dict[int, list[str]] = {}
    for h in r.hinweise:
        hinweis_von.setdefault(h.subjekt, []).append(r.text(h))
    reihenfolge = [p for p in range(len(f.personen)) if p != f.opfer_index] + [f.opfer_index]
    karten = []
    for i in reihenfolge:
        p = f.personen[i]
        bild = portraet_svg(p.aussehen, p.name, f"{f.nummer}-{i}", hintergrund,
                            stil["akzent"] if p.opfer else stil["tinte"], opfer=p.opfer)
        texte = "".join(f'<p class="hinweis">{_e(t)}</p>' for t in hinweis_von.get(i, []))
        zusatz = f' <span class="rolle">({_t(f, "opfer")})</span>' if p.opfer else ""
        karten.append(
            f'<div class="karte{" opfer" if p.opfer else ""}">{bild}'
            f'<div class="name">{_e(p.name)} <span class="kz">({_e(p.kurz)})</span>{zusatz}</div>'
            f'{texte}</div>')
    return (f'<div class="karten" style="grid-template-columns:repeat({_spalten(len(karten))},1fr)">'
            f'{"".join(karten)}</div>')


def _seite_links(r: Raetsel) -> str:
    f = r.fall
    return f"""
<section class="seite fall links" {_stil_attr(f)}>
  <div class="kopf">
    <div class="akte">{_t(f, "fall")} {f.nummer_text} · {_e(_t(f, "stufen").get(f.schwierigkeit, f.schwierigkeit))}</div>
    <h1>{_e(f.titel)}</h1>
    <div class="ort">{_e(f.ort)}</div>
  </div>
  <p class="intro">{_e(f.intro)}</p>
  <p class="frage">{_e(f.frage)}</p>
  <h2>{_t(f, "beteiligte")}</h2>
  {_karten(r)}
  <h2>{_t(f, "gegenstaende")}</h2>
  {_legende(f)}
  <div class="urteil"><span>{_t(f, "wer")}</span><span class="linie"></span></div>
</section>"""


def _seite_rechts(r: Raetsel, feld_mm: float = FELD_MM, probier_mm: float = PROBIER_MM) -> str:
    f = r.fall
    return f"""
<section class="seite fall rechts" {_stil_attr(f)}>
  <figure class="karte-gross">{plan_svg(f, feld_mm=feld_mm)}</figure>
  <div class="unten">
    <figure class="probier">{probier_svg(f, probier_mm)}</figure>
    {_legende_bereiche(f)}
  </div>
</section>"""


def _block_loesung(r: Raetsel, loesung_mm: float = LOESUNG_MM) -> str:
    f = r.fall
    t = f.personen[r.taeter]
    o = f.personen[f.opfer_index]
    bereich = f.bereiche[f.bereich(r.loesung[f.opfer_index])]
    schritte = "".join(f"<li>{_e(s)}</li>" for s in r.schritte)
    return f"""
  <div class="loesungsblock" {_stil_attr(f)}>
    <h2>{_t(f, "fall")} {f.nummer_text} · {_e(f.titel)}</h2>
    <div class="aufloesung"><b>{_e(t.name)}</b> {_e(f.tat)}, {_t(f, "einzige")}
      {_e(o.dat)} {_e(bereich.praep)}.</div>
    <div class="loesung-inhalt">
      <figure class="klein">{plan_svg(f, r.loesung, loesung_mm)}</figure>
      <div><h3>{_t(f, "weg")}</h3><ol class="schritte">{schritte}</ol></div>
    </div>
  </div>"""


def _plan_mm(n: int, feld_mm: float) -> float:
    return (RAND + n * ZELLE + 12) / ZELLE * feld_mm


def _hoehe_mm(r: Raetsel, loesung_mm: float = LOESUNG_MM) -> float:
    """Grobe Höhe eines Lösungsblocks: Kopf + max(Plan, Text)."""
    plan = _plan_mm(r.fall.n, loesung_mm)
    zeichen = max(30, int((176 - plan - 6) * 0.56))        # Zeichen je Textzeile
    zeilen = sum(1 + len(s) // zeichen for s in r.schritte)
    text = 8 + zeilen * 4.75 + len(r.schritte) * 1.0
    kopf = 12 + 6 * (1 + len(r.fall.tat + r.fall.titel) // 60)
    return kopf + max(plan + 4, text)


def _seiten_loesungen(raetsel: list[Raetsel], loesung_mm: float = LOESUNG_MM) -> list[str]:
    seiten, aktuell, rest = [], [], 0.0
    nutzbar, kopf_hoehe = 266.0, 30.0
    for r in raetsel:
        h = _hoehe_mm(r, loesung_mm)
        if aktuell and h > rest:
            seiten.append(aktuell)
            aktuell, rest = [], nutzbar
        if not seiten and not aktuell:
            rest = nutzbar - kopf_hoehe
        aktuell.append(r)
        rest -= h
    if aktuell:
        seiten.append(aktuell)
    html_seiten = []
    for i, gruppe in enumerate(seiten):
        kopf = ('<div class="kopf"><div class="akte">Akten geschlossen</div>'
                '<h1>Lösungen</h1></div>') if i == 0 else ""
        bloecke = "".join(_block_loesung(r, loesung_mm) for r in gruppe)
        html_seiten.append(f'<section class="seite loesung" {_stil_attr(gruppe[0].fall)}>'
                           f'{kopf}{bloecke}</section>')
    return html_seiten


def _font_faces() -> str:
    regeln = []
    for name, dateien in SCHRIFTEN.items():
        for datei, gewicht, stil in dateien:
            pfad = SCHRIFT_ORDNER / datei
            if pfad.exists():
                regeln.append(f'@font-face {{ font-family: "{name}"; src: url("{pfad.as_uri()}"); '
                              f'font-weight: {gewicht}; font-style: {stil}; }}')
    return "\n".join(regeln)


def _seite_widmung() -> str:
    absaetze = "".join(f"<p>{t}</p>" for t in vorwort.WIDMUNG)
    return f"""
<section class="seite widmung">
  <div class="rahmen">
    <svg class="zweig" viewBox="0 0 120 24"><g fill="none" stroke="#b3261e" stroke-width="1.4"
      stroke-linecap="round"><path d="M4 12H50M70 12H116"/>
      <path d="M60 3l2.6 6.4L69 12l-6.4 2.6L60 21l-2.6-6.4L51 12l6.4-2.6z" fill="#b3261e"/></g></svg>
    <h1>{vorwort.WIDMUNG_TITEL}</h1>
    {absaetze}
    <p class="schluss">{vorwort.WIDMUNG_SCHLUSS}</p>
  </div>
</section>"""


def _seite_uebergabe() -> str:
    kopf = "".join(f"<dt>{k}:</dt><dd>{v}</dd>" for k, v in vorwort.NOTIZ_KOPF)
    absaetze = "".join(f"<p>{t}</p>" for t in vorwort.NOTIZ)
    return f"""
<section class="seite uebergabe">
  <div class="notiz">
    <div class="klammer"></div>
    <div class="behoerde"><span>DIREKTION DENKSPORT</span><span>SOKO SUDOKU</span></div>
    <h1>Übergabenotiz</h1>
    <dl>{kopf}</dl>
    <p class="anrede">{vorwort.NOTIZ_ANREDE}</p>
    {absaetze}
    <p class="gruss">{vorwort.NOTIZ_GRUSS}</p>
    <div class="stempel">STRENG GEHEIM</div>
  </div>
</section>"""


def buch_html(raetsel: list[Raetsel], mit_regeln: bool = True, mit_vorwort: bool | None = None) -> str:
    seiten = []
    if mit_vorwort is None:            # nur im ganzen Buch, nicht in Einzelfällen
        mit_vorwort = len(raetsel) > 1
    if mit_vorwort:
        seiten += [_seite_widmung(), _seite_uebergabe()]
    if mit_regeln:
        seiten.append(_seite_regeln(raetsel[0].fall if raetsel else None))
    feld, probier, loesung = feldgroessen(max((r.fall.n for r in raetsel), default=5))
    for r in raetsel:
        if len(seiten) % 2 == 0:       # linke Seite muss eine gerade Seitenzahl haben
            seiten.append('<section class="seite leer"></section>')
        seiten += [_seite_links(r), _seite_rechts(r, feld, probier)]
    seiten += _seiten_loesungen(raetsel, loesung)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Rätselbuch</title>
<style>
{_font_faces()}
{CSS}
</style></head><body>
{''.join(seiten)}
</body></html>"""


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.seite { width: 210mm; height: 297mm; padding: 15mm 17mm 13mm; position: relative;
         overflow: hidden; page-break-after: always; break-after: page;
         font-family: var(--text), Georgia, serif; color: var(--tinte); font-size: 12.5pt;
         line-height: 1.32; }
.kopf { border-bottom: 2px solid var(--tinte); padding-bottom: 2.5mm; margin-bottom: 4mm; }
.akte { font-family: var(--titel), monospace; color: var(--akzent); letter-spacing: .12em;
        text-transform: uppercase; font-size: 10.5pt; }
h1 { font-family: var(--titel), monospace; font-weight: 400; font-size: 27pt;
     margin: 1mm 0 0; line-height: 1.1; text-wrap: balance; }
.ort { font-style: italic; font-size: 12pt; margin-top: 1mm; }
h2 { font-family: var(--titel), monospace; font-weight: 400; font-size: 14pt;
     margin: 5mm 0 2mm; letter-spacing: .04em; }
h3 { font-family: var(--titel), monospace; font-weight: 400; font-size: 11pt;
     margin: 0 0 1.5mm; letter-spacing: .06em; text-transform: uppercase; }
.intro { font-style: italic; margin: 0 0 2mm; font-size: 12.5pt; }
.frage { font-family: var(--titel), monospace; color: var(--akzent); font-size: 13.5pt;
         margin: 0 0 4mm; }

.plan { display: block; }
.plan.probier .raster { stroke-opacity: .38; }
.plan.probier .koord { font-size: 42px; }
.plan .raster { stroke: var(--tinte); stroke-opacity: .22; stroke-width: 1.6; }
.plan .grenze { stroke: var(--tinte); stroke-width: 7; stroke-linecap: round; }
.plan .aussen { fill: none; stroke: var(--tinte); stroke-width: 9; }
.plan .koord { font-family: var(--titel), monospace; font-size: 30px; fill: var(--tinte);
               text-anchor: middle; }
.plan .kreis { fill: var(--tinte); stroke: #fff; stroke-width: 5; }
.plan .kreis.opfer { fill: var(--akzent); }
.plan .marke { font-family: var(--titel), monospace; font-size: 31px; fill: #fff;
               text-anchor: middle; }
.obj path, .obj rect, .obj circle { fill: none; stroke: var(--tinte); stroke-width: 5;
               stroke-linejoin: round; stroke-linecap: round; }
.obj .f { fill: #ffffff; fill-opacity: .85; }
.obj .k { fill: var(--tinte); fill-opacity: .85; }
.obj .w { stroke: #f4efe6; stroke-width: 4; fill: none; }
.obj .n { stroke-width: 2.4; stroke-opacity: .8; }

.bereiche li { display: flex; align-items: center; gap: 2.2mm; margin-bottom: 1mm; }
.farbfeld { width: 6mm; height: 4.2mm; border: 1.3px solid var(--tinte); display: inline-block; }
.legende { list-style: none; padding: 0; margin: 3mm 0 0; display: grid;
           grid-template-columns: repeat(4, 1fr); gap: .6mm 3mm; font-size: 11pt; }
.legende li { display: grid; grid-template-columns: 7mm 1fr auto; align-items: center;
              gap: 1.5mm; }
.legende li > span:last-child { margin-right: 2mm; }
.legende li.bereich { grid-template-columns: 7mm 1fr; }
.legende li.bereich .farbfeld { width: 7mm; height: 4.6mm; }
.icon { width: 7mm; height: 7mm; }
.ok { color: #2f6b2f; font-weight: 600; }
.nein { color: #b3261e; font-weight: 600; }
.nur { color: var(--akzent); font-weight: 600; font-size: .85em; white-space: nowrap; }   /* feste Signalfarbe, unabhängig vom Fall-Stil */

/* Linke Seite: Personenkarten mit Portrait, Name (Kürzel) und Hinweis */
.links h2 { margin: 4.5mm 0 2.2mm; }
.karten { display: grid; gap: 3mm 3.5mm; }
.karte { border: .3mm solid rgba(35, 29, 23, .22); border-radius: 2.5mm; background: #fff;
         padding: 2.4mm 2mm 2.6mm; text-align: center; }
.karte.opfer { border-color: var(--akzent); }
.karte .portraet { width: 19mm; height: 19mm; display: block; margin: 0 auto 1.4mm; }
.karte .name { font-weight: 600; font-size: 11.5pt; line-height: 1.15; }
.karte .kz { font-weight: 400; }
.karte.opfer .name { color: var(--akzent); }
.karte .rolle { font-weight: 400; font-style: italic; font-size: 10pt; }
.karte .hinweis { margin: 1.3mm 0 0; font-size: 10.5pt; line-height: 1.24; }
.portraet .l { stroke: var(--tinte); stroke-width: 1.8; stroke-linejoin: round; stroke-linecap: round; }
.portraet .brille rect, .portraet .brille path { stroke: #1d1d1d; stroke-width: 1.8; }

/* Rechte Seite: nur Karte und Probierraster */
.rechts { display: flex; flex-direction: column; align-items: center; justify-content: center;
          gap: 14mm; }
.rechts figure { margin: 0; }
.rechts .unten { display: flex; align-items: center; justify-content: center; gap: 12mm; }
.bereichsliste h3 { margin: 0 0 2mm; }
.bereichsliste ul { list-style: none; padding: 0; margin: 0; font-size: 11pt; }
.bereichsliste li { display: flex; align-items: center; gap: 2.6mm; margin-bottom: 1.8mm;
                    line-height: 1.15; }
.bereichsliste .farbfeld { width: 7.5mm; height: 5.2mm; flex: none; }
/* viele Bereiche: Liste in zwei Spalten, etwas kleiner */
.rechts .unten:has(.zweispaltig) { gap: 8mm; }
.bereichsliste.zweispaltig ul { columns: 2; column-gap: 5mm; font-size: 10pt; }
.bereichsliste.zweispaltig li { break-inside: avoid; gap: 2mm; margin-bottom: 1.4mm; }
.bereichsliste.zweispaltig .farbfeld { width: 6.2mm; height: 4.4mm; }

/* dichter Satz für volle linke Seiten (setzt werkzeuge/pdf.cjs bei Bedarf) */
.links.eng .intro { font-size: 11.3pt; line-height: 1.28; }
.links.eng h2 { margin: 3.2mm 0 1.6mm; }
.links.eng .karten { gap: 2.4mm 3mm; }
.links.eng .karte .portraet { width: 16.5mm; height: 16.5mm; }
.links.eng .karte .hinweis { font-size: 10pt; }
.links.eng .legende { grid-template-columns: repeat(5, 1fr); font-size: 10.3pt; gap: .4mm 2.5mm; }
.links.eng .legende .icon { width: 6.3mm; height: 6.3mm; }
.links.eng .legende li { grid-template-columns: 6.3mm 1fr auto; gap: 1.2mm; }
.links.eng .legende li.bereich { grid-template-columns: 6.3mm 1fr; }
.links.eng .urteil { margin-top: 3mm; }
.links.enger .intro { font-size: 10.6pt; }
.links.enger h1 { font-size: 24pt; }
.links.enger .karte { padding: 1.8mm 1.6mm 2mm; }
.links.enger .karte .portraet { width: 15mm; height: 15mm; margin-bottom: 1mm; }
.links.enger .karte .hinweis { font-size: 9.6pt; }
.links.engste .intro { font-size: 10pt; line-height: 1.24; }
.links.engste h1 { font-size: 22pt; }
.links.engste .kopf { margin-bottom: 3mm; }
.links.engste h2 { margin: 2.4mm 0 1.2mm; font-size: 13pt; }
.links.engste .karten { gap: 1.8mm 2.4mm; }
.links.engste .karte { padding: 1.4mm 1.4mm 1.6mm; }
.links.engste .karte .portraet { width: 13mm; height: 13mm; margin-bottom: .8mm; }
.links.engste .karte .name { font-size: 10.5pt; }
.links.engste .karte .hinweis { font-size: 9.2pt; line-height: 1.2; margin-top: .8mm; }
.links.engste .legende { grid-template-columns: repeat(6, 1fr); font-size: 9.6pt; }
.urteil { margin-top: 5mm; display: flex;
          gap: 3mm; align-items: baseline; font-family: var(--titel), monospace;
          font-size: 13pt; }
.urteil .linie { flex: 1; border-bottom: 1.5px dashed var(--tinte); max-width: 75mm; }

.regelliste li, .tipps li { margin-bottom: 1.2mm; }
.tipps { font-size: 11.5pt; }
.regelliste { padding-left: 6mm; }
.aufbau { margin: 2mm 0 0; font-size: 11.5pt; }
.regeln { font-size: 12pt; line-height: 1.28; }
.regeln h2 { margin: 4mm 0 1.6mm; }
.regeln .intro { font-size: 12pt; }
.woerter { display: grid; grid-template-columns: 42mm 1fr; gap: .8mm 4mm; margin: 0; font-size: 11pt; }
.woerter dt { font-weight: 600; }
.woerter dd { margin: 0; }

/* Seite 1: Widmung */
.widmung { display: flex; align-items: center; justify-content: center; font-family: "Crimson Pro", serif; }
.widmung .rahmen { width: 138mm; text-align: center; }
.widmung .zweig { width: 46mm; display: block; margin: 0 auto 7mm; }
.widmung h1 { font-family: "Crimson Pro", serif; font-style: italic; font-size: 30pt; margin: 0 0 10mm;
              color: #231d17; }
.widmung p { font-size: 14pt; line-height: 1.55; margin: 0 0 5mm; text-align: left; hyphens: auto; }
.widmung .schluss { text-align: center; font-style: italic; font-size: 15pt; margin-top: 9mm; }

/* Seite 2: Übergabenotiz von Kommissar K. */
.uebergabe { display: flex; align-items: center; justify-content: center; }
.notiz { position: relative; width: 168mm; background: #fbf7ee; border: .4mm solid #231d17;
         padding: 11mm 13mm 12mm; transform: rotate(-.8deg); box-shadow: 1.2mm 1.4mm 0 rgba(35,29,23,.18);
         font-family: "Special Elite", monospace; color: #231d17; font-size: 11.5pt; line-height: 1.55; }
.notiz .behoerde { display: flex; justify-content: space-between; font-size: 10pt; letter-spacing: .22em;
                   color: #b3261e; border-bottom: .5mm solid #b3261e; padding-bottom: 2mm; }
.notiz h1 { font-family: "Special Elite", monospace; font-weight: 400; font-size: 25pt; letter-spacing: .06em;
            text-transform: uppercase; margin: 7mm 0 4mm; }
.notiz dl { display: grid; grid-template-columns: 24mm 1fr; margin: 0 0 6mm; padding-bottom: 4mm;
            border-bottom: .3mm dashed #231d17; letter-spacing: .04em; }
.notiz dt { text-transform: uppercase; }
.notiz dd { margin: 0; }
.notiz p { margin: 0 0 3.6mm; }
.notiz .anrede { margin-bottom: 2mm; }
.notiz .gruss { font-family: "Crimson Pro", serif; font-style: italic; font-size: 22pt; margin: 6mm 0 0 4mm;
                transform: rotate(-4deg); transform-origin: left; }
.notiz .stempel { position: absolute; right: 12mm; bottom: 14mm; transform: rotate(-10deg);
                  border: 1.2mm solid #b3261e; color: #b3261e; padding: 1.5mm 4.5mm; font-size: 17pt;
                  letter-spacing: .14em; border-radius: 1.5mm; opacity: .85; }
.notiz .klammer { position: absolute; left: 78mm; top: -8mm; width: 8mm; height: 24mm;
                  border: 1mm solid #8d8f93; border-radius: 4mm; }
.notiz .klammer::after { content: ""; position: absolute; left: 1mm; right: 1mm; top: 3mm; height: 13mm;
                         border: 1mm solid #a9abaf; border-top: none; border-radius: 0 0 3mm 3mm; }

.loesungsblock { margin-bottom: 6mm; }
.loesungsblock h2 { margin-top: 2mm; }
.aufloesung { font-size: 13pt; margin: 0 0 3mm; }
.aufloesung b { color: var(--akzent); }
.loesung-inhalt { display: flex; gap: 6mm; align-items: flex-start; }
.loesung-inhalt figure.klein { margin: 0; flex: none; }
.schritte { margin: 0; padding-left: 5.5mm; font-size: 10.5pt; line-height: 1.28; }
.schritte li { margin-bottom: 1mm; }
.schritte li::marker { font-family: var(--titel), monospace; color: var(--akzent); }
"""
