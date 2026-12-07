"""Fall 19, Die nicht ganz so heiligen 7 Faltenden: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/19_niebuhrstrasse.py              (prüfen)
         python3 entwuerfe/19_niebuhrstrasse.py --speichern  (einfrieren -> faelle/19_niebuhrstrasse.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "19_niebuhrstrasse.toml"
f = lade_fall(FALL)
Ca, Le, Ka, Ra, Ll, Pi, Ju, Op = range(8)

# Aufstellung: Kaja E1, Lloyd H2, Leah B3, Rabea D4, Julia G5, Carli C6, Origamis A7, Pia F8.
HINWEISE = [
    (H.Abstand(Ca, Ra, "z", -2),
     "Carli war genau zwei Zeilen unter Rabea."),
    (H.NebenObjekt(Le, "Pf"),
     "Leah war direkt neben der Pflanze und faltete einen Tannenbaum."),
    (H.AufObjekt(Ka, "St"),
     "Kaja saß auf einem Stuhl und schnitt Papier in Quadrate."),
    (H.Abstand(Ra, Ca, "s", -1),
     "Rabea war genau eine Spalte rechts von Carli."),
    (H.NebenObjekt(Ll, "Wa"),
     "Lloyd war direkt neben einem Waschbecken und wusch sich die Hände."),
    (H.ImBereich(Pi, "E"),
     "Pia war im Flur und suchte neues Faltpapier."),
    (H.NebenObjekt(Ju, "Bw"),
     "Julia war direkt neben der Badewanne und flocht die Zöpfe neu."),
]

LOESUNGSWEG = [
    "Julia war direkt neben der Badewanne, also auf G5 oder H5, auf jeden Fall in Zeile 5. "
    "Lloyd war direkt neben einem Waschbecken, also auf H2, G5 oder H6. G5 liegt in Zeile 5, "
    "also war Lloyd in Spalte H, und Julia war auf G5.",
    "Angenommen, Lloyd wäre auf H6. Rabea und Carli, zwei Zeilen tiefer, wären dann in den "
    "Zeilen 1 und 3 oder 2 und 4. Bei 1 und 3 hätte Kaja keinen Stuhl, denn die Stühle stehen nur "
    "in diesen Zeilen. Bei 2 und 4 bliebe für Leah nur B3. Rabea wäre in Zeile 2 auf A2 oder C2, "
    "denn D2 bis F2 sind Tische und die Spalten B, G und H sind vergeben. Auf A2 hätte Carli "
    "links davon keinen Platz, und auf C2 wäre Carli auf B4 in Leahs Spalte. Also war Lloyd auf H2.",
    "Leah war direkt neben der Pflanze. A2 liegt in Zeile 2, also war Leah auf B3 oder A4.",
    "Carli war genau zwei Zeilen unter Rabea. Ohne die Zeilen 2 und 5 bleiben für Rabea und "
    "Carli nur die Zeilen 1 und 3, 4 und 6 oder 6 und 8.",
    "Bei 1 und 3 wären beide Zeilen mit Stühlen besetzt, und Kaja hätte keinen Stuhl.",
    "Bei 6 und 8 wäre Carli auf D8 oder E8. F8 geht nicht, denn dann stünde Rabea auf G6, wo "
    "das Waschbecken ist. Rabea wäre also auf E6 oder F6. Kaja saß in Spalte D oder E, und Pia war "
    "im Flur in Spalte E oder F. Vier Personen passen aber nicht in die drei Spalten D, E und F.",
    "Also war Rabea in Zeile 4 und Carli in Zeile 6. Leah war damit auf B3, und Kaja saß in "
    "Zeile 1. Für Pia und die Origamis bleiben die Zeilen 7 und 8.",
    "Wer war in Spalte A? Kaja und Pia nicht, und Rabea war rechts von Carli. Carli auch "
    "nicht, sonst wäre Rabea in Spalte B wie Leah. Also lagen die Origamis in Spalte A, auf "
    "A7, denn A8 ist der Schrank. Pia war damit in Zeile 8.",
    "In Spalte C kann nur noch Carli gewesen sein, denn Rabea war rechts von Carli. Also war "
    "Carli auf C6 und Rabea auf D4. Kaja saß auf E1, und Pia war auf F8.",
    "Im Schlafzimmer war außer den Origamis nur Carli. Also: Carli hat die Origamis "
    "plattgedrückt!",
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
