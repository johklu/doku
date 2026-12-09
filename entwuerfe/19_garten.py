"""Fall 19, No Obstkorb, much cry: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/19_garten.py              (prüfen)
         python3 entwuerfe/19_garten.py --speichern  (einfrieren -> faelle/19_garten.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "19_garten.toml"
f = lade_fall(FALL)
St, Br, Ca, Le, Bi, Jh, Pe, Ob = range(8)

# Aufstellung: Obstkorb B1, Stephan E2, Peter A3, Biggi F4, Britta G5, Leah C6, Johann D7, Carli H8.
HINWEISE = [
    (H.AufObjekt(St, "St"),
     "Stephan saß auf einem Stuhl."),
    (H.NebenAnzahl(Br, "Pf", 2),
     "Britta stand zwischen zwei Pflanzen."),
    (H.AufObjekt(Ca, "Fa"),
     "Carli saß auf einem Fahrrad."),
    (H.NebenAnzahl(Le, "Bm", 2),
     "Leah stand direkt neben zwei Bäumen."),
    (H.Oben(St, Bi, umgekehrt=True),
     "Biggi war weiter unten als Stephan."),
    (H.Schraeg(Jh, Le),
     "Johann stand schräg neben Leah."),
    (H.Und([H.AufObjekt(Pe, "So"), H.Abstand(St, Pe, "z", 1)], Pe),
     "Peter lag auf dem Sofa, genau eine Zeile unter Stephan."),
]

LOESUNGSWEG = [
    "Carli saß auf einem Fahrrad, also in Zeile 8. In Spalte H ist nur H8 frei, alles andere "
    "sind Herd, Tisch, Waschbecken und Pflanzen. Dort war also jemand, und weil Zeile 8 Carli "
    "gehört, saß Carli auf H8.",
    "In Spalte F sind nur F4 und F8 frei. Zeile 8 ist vergeben, also war auf F4 jemand, und "
    "Zeile 4 ist ebenfalls vergeben.",
    "Britta stand zwischen zwei Pflanzen. Das geht nur im Eingangsbereich auf G5, G6 oder G7. "
    "Spalte G gehört damit Britta.",
    "Leah stand direkt neben zwei Bäumen. Das geht nur auf der Rasenfläche, auf B7 zwischen "
    "A7 und C7 oder auf C6 zwischen C5 und C7. Johann stand schräg neben Leah, also ebenfalls "
    "auf der Rasenfläche. Britta, Leah und Johann teilen sich damit die Zeilen 5, 6 und 7.",
    "Peter lag auf dem Sofa, also auf A2 oder A3, und Spalte A gehört Peter. Stephan war genau "
    "eine Zeile darüber und saß auf einem Stuhl. In den Zeilen 1 und 2 bleiben dafür ohne "
    "Spalte G nur D1, C2 und E2, alle auf der Terrasse.",
    "Übrig sind Biggi und der Obstkorb. Biggi oder der Obstkorb war auf F4, das jeweils andere "
    "in den Zeilen 1 bis 3. F4 liegt auf der Terrasse, wo auch Stephan saß. Wären Biggi und der Obstkorb "
    "beide auf der Terrasse, wären dort außer dem Obstkorb zwei Personen, und es wäre "
    "unklar, wer es war.",
    "Wer von beiden nicht auf F4 war, befand sich also in den Zeilen 1 bis 3 außerhalb der "
    "Terrasse. Die Spalten A, F, G und H sind vergeben, also bleiben nur B1 und B3 in der "
    "Sitzecke. Spalte B ist damit vergeben.",
    "Leah stand auf B7 oder C6. Spalte B ist vergeben, also stand Leah auf C6.",
    "Schräg neben C6 liegen B5, D5, B7 und D7. Auf D5 steht ein Strauch, und Spalte B ist "
    "vergeben. Also stand Johann auf D7, und für Britta bleibt Zeile 5, also G5.",
    "Die Spalten C und D gehören Leah und Johann. Von D1, C2 und E2 bleibt für Stephan also "
    "nur E2, und Peter lag eine Zeile darunter auf A3.",
    "In der Sitzecke ist damit nur noch B1 in Zeile 1 frei. Biggi war weiter unten als "
    "Stephan, kann also nicht auf B1 sein und war auf F4. Für den Obstkorb bleibt B1, der "
    "Sessel. In der Sitzecke war außer ihm nur Peter. Also: Peter hat den Obstkorb entwendet!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    loes, _ = pruefe(f, hinweise)
    for l in loes[:4]:
        print("   ", " ".join(f"{f.personen[p].kurz}:{f.koordinate(z)}" for p, z in sorted(l.items())))
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
