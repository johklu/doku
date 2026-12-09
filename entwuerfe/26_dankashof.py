"""Fall 26, War das so geWOLLt?: von Hand entworfen (Karte aus der Grundriss-Werkstatt).

Aufruf:  python3 entwuerfe/26_dankashof.py              (prüfen)
         python3 entwuerfe/26_dankashof.py --speichern  (einfrieren -> faelle/26_dankashof.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "26_dankashof.toml"
f = lade_fall(FALL)
Da, Bo, Bu, Le, Jo, Ra, Ku, Op = range(8)

# Aufstellung: Leah E1, Danka A2, Rada F3, Ovca H4, Borisa G5, Budi D6, Kuh B7, Johann C8.
HINWEISE = [
    (H.AufObjekt(Da, "St"),
     "Danka saß auf einem Stuhl und schälte Kartoffeln."),
    (H.AufObjekt(Bo, "Te"),
     "Borisa lag auf einem Teppich und kaute an einem Knochen."),
    (H.Abstand(Bu, Le, "s", 1),
     "Budi war genau eine Spalte links von Leah und wedelte mit dem Schwanz."),
    (H.Abstand(Le, Ra, "z", 2),
     "Leah war genau zwei Zeilen über Rada und schnürte die Wanderschuhe."),
    (H.ImBereich(Jo, "B"),
     "Johann war in Hütte 1 und packte den Rucksack."),
    (H.InLinieMit(Ra, "Ba", "s"),
     "Rada war in derselben Spalte wie eine Bank und trug die Milchkannen."),
    (H.NebenObjekt(Ku, "Ko"),
     "Die Kuh stand direkt neben dem Kompost und kaute gemütlich."),
]

LOESUNGSWEG = [
    "Johann war in Hütte 1: C7 oder C8, also in Spalte C.",
    "Danka saß auf einem Stuhl: A1, A2 oder C4. Spalte C gehört Johann, also war Danka in "
    "Spalte A.",
    "Die Kuh stand direkt neben dem Kompost: B7 oder A8. Spalte A gehört Danka, also stand die "
    "Kuh auf B7, und Johann war auf C8.",
    "Borisa lag auf einem Teppich: G2, G5, C7 oder E7. Zeile 7 ist vergeben, also G2 oder G5.",
    "Bänke gibt es nur in den Spalten A, C und F, also war Rada in Spalte F. Frei sind noch die "
    "Spalten D, E und H. Budi war eine Spalte links von Leah, also Budi in D, Leah in E und "
    "Ovca in Spalte H.",
    "Rada in Spalte F und die Kuh auf B7 waren beide auf der Hof-Wiese. Dort konnte Ovca also "
    "nicht liegen; es bleiben H1 und H2 in Haus 1 und H4 in Haus 2.",
    "Angenommen, Borisa wäre auf G2. Dann wäre Danka auf A1, die Zeilen 1 und 2 wären voll, und "
    "Ovca läge auf H4 allein in Haus 2. Das geht nicht, also lag Borisa auf G5.",
    "In Haus 1 wäre Ovca jetzt allein, also lag Ovca auf H4.",
    "Frei sind noch die Zeilen 1, 2, 3 und 6. Leah war zwei Zeilen über Rada, das geht nur mit "
    "Leah auf E1 und Rada auf F3. Damit war Danka auf A2 und Budi auf D6.",
    "In Haus 2 war außer Ovca nur Borisa. Also: Borisa hat das Schaf wohl mitgebracht!",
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
