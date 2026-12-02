# Rätselbuch

Generator für eigene Logik-Rätsel auf einem Raster: Personen auf einen
Grundriss setzen (eine pro Zeile und Spalte), Hinweise auswerten und den
Übeltäter finden. Wer hat dem „Opfer“ diesmal was angetan? Das Ergebnis ist ein
druckfertiges PDF (A4) mit Spielregeln, einer Doppelseite pro Fall und Lösungen.
Nur für den privaten Gebrauch.

## Seitenaufbau

* Seite 1: Spielregeln. Danach jeder Fall auf einer **Doppelseite**, die linke
  Seite hat immer eine gerade Seitenzahl (sonst wird eine Leerseite eingefügt).
* **Links:** Einleitung, Frage, alle Beteiligten als Karte mit Portrait,
  „Name (Kürzel)“ und ihrem Hinweis direkt darunter, dann Bereiche und
  Gegenstände, unten „Wer war's?“.
* **Rechts:** nur die Karte und darunter ein kleineres, weißes Probierraster
  (Bereichsgrenzen, keine Gegenstände).
* Pläne von 5x5 bis 11x11. Jedes Feld ist im ganzen Buch gleich groß
  (`feldgroessen` in `krimi/druck.py`): Karte 15 mm, Probierraster 9 mm,
  Lösungskarte 7,5 mm. Ein 6x6-Plan ist dadurch kleiner als ein 9x9-Plan.
  Enthält das Buch einen größeren Plan, werden alle Felder etwas kleiner, damit
  Karte und Probierraster auf die rechte Seite passen (10x10: 14,5 mm,
  11x11: 13,2 mm).
* Kürzel: ein Buchstabe. Nur wenn zwei Personen mit demselben Buchstaben
  beginnen, bekommen beide zwei („Th“, „Ti“).

## Portraits

Gezeichnet in `krimi/portraets.py`, bewusst ohne Gesicht: Hautfarbe, Frisur,
Haarfarbe, wenn nötig Bart oder ein Accessoire. Das Aussehen steht in
`faelle/aussehen.toml` und gilt für alle Fälle (Leah sieht überall gleich aus).
Eine Fall-Datei kann es pro Person überschreiben:
`aussehen = { haut = "hell", haare = "braun", frisur = "lang" }`.
Mit `portraets = "ski"` in der Fall-Datei tragen alle Verdächtigen bunte Helme
und Skibrillen. Kleidung gilt pro Fall: `kleidung = "trikot" | "anzug" | "kittel" |
"jacke" | "bunt"` in der Fall-Datei, einzelne Personen mit
`aussehen = { oberteil = "jacke", oberteil_farbe = "rot", helm = "schwarz", helm2 = "weiss" }`. Ist das „Opfer“ ein Gegenstand, zeigt die Karte ein Bild davon
(`bild = "oliven" | "objektiv" | "dose"`); für neue Gegenstände kommt eine neue
Zeichnung in `portraets.py` dazu.

## Benutzung

```bash
python3 baue.py faelle/01_stadion.toml --vorschau
```

Ergebnis: `ausgabe/01_stadion.pdf` (dazu ein `.json` mit Lösung und Hinweisen,
mit `--vorschau` zusätzlich PNG-Bilder jeder Seite und jeder Doppelseite).

Mehrere Fälle zu einem Buch:

```bash
python3 baue.py faelle/*.toml -o ausgabe/buch.pdf
```

Voraussetzungen: Python ≥ 3.11 und Node mit Playwright/Chromium (für den PDF-Export).

## Rätsel abnehmen (einfrieren)

```bash
python3 baue.py faelle/01_stadion.toml --speichern
```

legt `faelle/01_stadion.raetsel.json` an: Lösung, Hinweise und Lösungsweg
genau so, wie sie abgenommen wurden. Danach wird der Fall nie mehr neu
erzeugt, sondern beim Bauen nur geprüft (gilt jeder Hinweis, ist die Lösung
eindeutig?). Neu würfeln: Datei löschen oder `--neu`.

Abgenommen: Fall 01 „Abpfiff in Müngersdorf“, Fall 02 „Olivienna“,
Fall 03 „Schmierereien im AKH“.

## Einen neuen Fall anlegen

Am einfachsten mit der **Grundriss-Werkstatt** (`editor/grundriss-werkstatt.html`,
im Browser öffnen): Bereiche malen, Gegenstände setzen, Personen eintragen,
Text kopieren und als `.toml` unter `faelle/` speichern. Die Werkstatt prüft
schon beim Malen, ob der Plan aufgehen kann. Nach Änderungen am Katalog neu
erzeugen mit `python3 werkzeuge/editor_bauen.py`.

Oder eine Datei in `faelle/` kopieren und von Hand anpassen:

* `plan` – ein Buchstabe pro Feld, welcher Bereich (Raum) das ist
* `objekte` – ein Kürzel pro Feld (`..` = frei), siehe `krimi/katalog.py`
  Bett, Sofa, Tisch und Teppich dürfen zwei Felder groß sein:
  `Be> Be<` (waagrecht, `>` zeigt zum Partner) oder `Bev` über `Be^` (senkrecht).
  Ein großes Stück zählt als *ein* Gegenstand, und die eigene zweite Hälfte
  gilt nicht als „daneben“.
  Drehen: `@1`, `@2`, `@3` hinter dem Kürzel = 90°, 180°, 270° im
  Uhrzeigersinn (`Sd@1`); große Stücke werden mit `@2` gewendet (`Be>@2`).
* `personen` / `opfer` – Namen und in welchem Bereich sie laut Lösung waren
* `schwierigkeit` – `leicht`, `mittel` oder `schwer`
* `seed` – ein anderer Wert ergibt ein anderes Rätsel auf demselben Plan
* `frage` / `tat` – die Prämisse, z. B. „Wer hat X mit Kölsch beworfen?“ /
  „hat X mit Kölsch beworfen“
* `[stil]` – Akzentfarbe, Textfarbe, Titel- und Textschrift dieses Falls
* Bereiche mit `gesperrt = true` gehören nicht zum Rätsel (z. B. die
  Nachbarwohnung): Dort kann niemand stehen, im Druck schraffiert
* `[opfer]` kann `nominativ`, `dativ`, `akkusativ`, `mehrzahl` haben, wenn das
  „Opfer“ keine Person ist („die Oliven“)
* `[gegenstaende]` – eigene Gegenstände nur für diesen Fall
  (`Kr = { name = "Krippe", genus = "f", besetzbar = true, verb = "lag in" }`).
  Ein Kürzel aus dem Katalog behält dort sein Icon und wird nur umbenannt:
  `"Kö" = { name = "Schirmbartheke", genus = "f" }`
* `nur_fuer = { Tr = "Leon" }` – auf diesen Gegenstand (hier die Trainerräder) darf
  nur die genannte Person. Die Legende zeigt dann „nur Leon“ statt Haken oder Kreuz,
  und der Löser beachtet die Regel.

Jede verdächtige Person bekommt **genau einen Hinweis**. Der Generator wählt
eine Aufstellung, sammelt je Person alle wahren Aussagen und tauscht so lange
aus, bis die sieben Hinweise zusammen

1. genau **eine** Lösung ergeben (exakter Löser) und
2. sich **ohne Raten** lösen lassen (logischer Löser; die Zahl der nötigen
   kurzen „Was wäre wenn“-Proben bestimmt die Schwierigkeit).

Regeln für die Hinweise: „neben“ gilt nur innerhalb desselben Bereichs (wer
auf der Tribüne steht, ist nie „neben dem Tor“), keine Aussage kommt doppelt
vor, und jede Satzform höchstens zweimal.

Der logische Löser schreibt dabei den **Lösungsweg** mit, der hinten bei den
Lösungen abgedruckt wird. Fertige Rätsel landen in `.cache/` – ein erneuter
Bau ist dann in einer Sekunde fertig, solange Fall-Datei und Generator gleich
bleiben (reine Layout-Änderungen erzwingen keine Neuberechnung).

## Schreibregeln für Texte im Buch

- **Keine Gedankenstriche** (–) in Hinweisen, Lösungswegen, Einleitungen und auf der
  Regelseite. Stattdessen Komma oder Punkt mit neuem Satzanfang.
- Hinweise stehen in der Vergangenheit („Calzi saß im Lift …“).
- Jede Person bekommt genau einen Hinweis; kein Hinweis kommt doppelt vor.

## Aufbau

| Datei | Inhalt |
|---|---|
| `krimi/katalog.py` | Gegenstände (Name, Grammatik, besetzbar?, Icon) |
| `krimi/fall.py` | Fall-Datei laden, Geometrie |
| `krimi/hinweise.py` | Hinweis-Typen und ihre deutschen Sätze |
| `krimi/loeser.py` | exakter Löser (Eindeutigkeit) |
| `krimi/logik.py` | logischer Löser mit Lösungsweg-Protokoll |
| `krimi/generator.py` | Rätsel erzeugen und bewerten |
| `krimi/druck.py` | Seiten-Layout (HTML/SVG) |
| `krimi/portraets.py` | Portraits und Bilder für die Personenkarten |
| `faelle/aussehen.toml` | Aussehen aller Personen |
| `entwuerfe/` | von Hand entworfene Rätsel (Hinweise + Lösungsweg) |
| `werkzeuge/pdf.cjs` | HTML → PDF über Chromium |
| `schriften/` | Special Elite (Apache 2.0), Crimson Pro (OFL) |
