"""Fall 17, Das sollte mal unter die Lupe genommen werden: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/17_fischerinsel.py              (prüfen)
         python3 entwuerfe/17_fischerinsel.py --speichern  (einfrieren -> faelle/17_fischerinsel.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "17_fischerinsel.toml"
f = lade_fall(FALL)
Ha, Ro, Os, St, Jh, Le, Lu = range(7)

# Aufstellung: Oskar C1, Leah E2, Lupe B3, Rolf F4, Johann A5, Hanna D6, Steffi G7.
HINWEISE = [
    (H.ImBereich(Ha, "B"),
     "Hanna war in der Küche und räumte nach dem Mittagessen auf."),
    (H.ImBereich(Ro, "C"),
     "Rolf war im Schlafzimmer und suchte dort nach seiner Lupe."),
    (H.InLinieMit(Os, "Pf", "z"),
     "Oskar war in derselben Zeile wie die Pflanze."),
    (H.NebenObjekt(St, "Ws"),
     "Steffi war direkt neben der Waschmaschine und wartete auf die Wäsche."),
    (H.NebenObjekt(Jh, "St"),
     "Johann war direkt neben einem Stuhl."),
    (H.NebenObjekt(Le, "Pf"),
     "Leah war direkt neben der Pflanze und goss sie."),
]

LOESUNGSWEG = [
    "Hanna war in der Küche. Dort ist nur in Zeile 6 etwas frei, also gehört Zeile 6 Hanna.",
    "Steffi war direkt neben der Waschmaschine, also auf F6 oder G7. Zeile 6 ist vergeben, "
    "also war Steffi auf G7.",
    "Oskar war in Zeile 1, der Zeile der Pflanze. Leah war direkt neben der Pflanze, also auf "
    "D1 oder E2. Zeile 1 gehört Oskar, also war Leah auf E2.",
    "Rolf war im Schlafzimmer. Spalte G gehört Steffi und Zeile 1 Oskar, also bleibt für Rolf "
    "nur F4.",
    "Johann war direkt neben einem Stuhl, also auf A5, B5 oder C5 und damit in Zeile 5. In "
    "Spalte A ist nur A5 frei. Wer dort war, wäre also auch in Zeile 5, und das kann nur Johann "
    "sein. Johann war auf A5.",
    "Alle anderen Zeilen sind vergeben, also lag die Lupe in Zeile 3. E3 und G3 liegen in den "
    "Spalten von Leah und Steffi, es bleiben B3 und C3. C3 gehört zum Wohnzimmer. Dort war Leah "
    "und auch Oskar, denn in Zeile 1 bleiben für Oskar nur B1, C1 und D1. Mit zwei Personen gäbe "
    "es keinen eindeutigen Übeltäter. Also lag die Lupe auf B3.",
    "Damit bleibt für Hanna nur D6 und für Oskar nur C1. Im Essbereich war außer der Lupe nur "
    "Johann. Also: Johann hat die Lupe!",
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
