"""Fall 15, Traditionen: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/15_suedkurve.py              (prüfen)
         python3 entwuerfe/15_suedkurve.py --speichern  (einfrieren -> faelle/15_suedkurve.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "15_suedkurve.toml"
f = lade_fall(FALL)
Ma, Lo, Si, Ti, Ph, Le, Ob = range(7)

# Aufstellung: Philipp A1, Oblaten B2, Malte F3, Leo D4, Tine E5, Leah G6, Simon C7.
HINWEISE = [
    (H.Links(Lo, Ma, umgekehrt=True),
     "Malte war weiter rechts als Leo."),
    (H.Schraeg(Lo, Ti),
     "Leo stand schräg neben Tine."),
    (H.Und([H.ImBereich(Si, "F"), H.AufObjekt(Si, "St"), H.Links(Ph, Si)], Si),
     "Simon saß draußen auf einem Stuhl, weiter rechts als Philipp."),
    (H.AufObjekt(Ti, "St"),
     "Tine saß auf einem Stuhl."),
    (H.Und([H.AufObjekt(Ph, "Wc"), H.NebenObjekt(Ph, "Wa")], Ph),
     "Philipp saß auf einer Toilette direkt neben einem Waschbecken."),
    (H.Und([H.ImBereich(Le, "B"), H.AufObjekt(Le, "Bh")], Le),
     "Leah saß im Hauptraum auf einem Barhocker."),
]

LOESUNGSWEG = [
    "In Zeile 2 ist nur B2 frei, alles andere sind Waschbecken, Stehtisch und Theke. Auf B2 "
    "war also jemand, und Spalte B ist damit vergeben.",
    "Philipp saß auf einer Toilette direkt neben einem Waschbecken, also auf A1 oder C1. "
    "Zeile 1 gehört damit Philipp.",
    "Simon saß draußen auf einem Stuhl, weiter rechts als Philipp. Draußen stehen Stühle auf "
    "A7, C7 und E7, und A7 liegt nicht rechts von Philipp. Also saß Simon auf C7 oder E7.",
    "Angenommen, Simon saß auf E7. Tine saß auf einem Stuhl, aber nicht in Spalte B, nicht in "
    "Spalte E und nicht in Zeile 7. Dann blieben für Tine nur Stühle im Nebenraum, und Leo "
    "stand schräg neben Tine, also auch im Nebenraum. Der Nebenraum liegt aber nur in den "
    "Spalten A, B und C. Spalte B ist vergeben, und eine der Spalten A und C gehört Philipp. "
    "Für Tine und Leo bliebe nur eine Spalte. Also saß Simon auf C7, und Philipp saß weiter "
    "links, auf A1.",
    "Tine saß auf einem Stuhl. Ohne die Spalten A, B und C und ohne Zeile 7 bleiben nur E5 "
    "und E6. Leah saß im Hauptraum auf einem Barhocker, also auf F5 oder G6. Tine und Leah "
    "teilen sich damit die Zeilen 5 und 6.",
    "Leo stand schräg neben Tine, im selben Bereich. Schräg neben E6 käme dafür nur F5 in "
    "Frage, und Zeile 5 ist vergeben. Also saß Tine auf E5, Leah saß auf G6, und Leo stand "
    "auf D4 oder F4.",
    "Malte war weiter rechts als Leo. Stünde Leo auf F4, müsste Malte in Spalte G sein, und "
    "die gehört Leah. Also stand Leo auf D4.",
    "Malte kann nicht auf B2 sein, denn das liegt links von Leo. Für Malte bleibt also nur "
    "Zeile 3, und dort ist nur noch F3 frei.",
    "Für die Oblaten bleibt B2, zwischen den beiden Waschbecken. Auf der Toilette war außer "
    "ihnen nur Philipp. Also: Philipp hat die Oblaten mitgehen lassen!",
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
