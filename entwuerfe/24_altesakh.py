"""Fall 24, Leise rieselt der Punsch: von Hand entworfen (Karte, Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/24_altesakh.py              (prüfen)
         python3 entwuerfe/24_altesakh.py --speichern  (einfrieren -> faelle/24_altesakh.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "24_altesakh.toml"
f = lade_fall(FALL)
Je, Ro, Re, Le, Jo, Op = range(6)

# Aufstellung: Johann A1, Orangenpunsch F2, Jessica C3, Rene E4, Leah B5, Robert D6.
HINWEISE = [
    (H.Oben(Je, Ro),
     "Jessica war weiter oben als Robert und wärmte sich die Hände."),
    (H.Abstand(Ro, Le, "s", -2),
     "Robert war genau zwei Spalten rechts von Leah und zählte sein Kleingeld."),
    (H.NebenObjekt(Re, "Vs"),
     "Rene war direkt neben einem Stand und kaufte ein Lebkuchenherz."),
    (H.AufObjekt(Le, "Bh"),
     "Leah saß auf einem Barhocker und bestellte ein Krügerl."),
    (H.NebenObjekt(Jo, "Ei"),
     "Johann war direkt neben einem Eisstock und zielte auf die Daube."),
]

LOESUNGSWEG = [
    "Leah saß auf einem Barhocker: B5 oder B6, also in Spalte B. Robert war zwei Spalten weiter "
    "rechts, also in Spalte D: D2, D4 oder D6.",
    "Johann war direkt neben einem Eisstock: A1, C1, B2 oder D2. Die Spalten B und D sind "
    "vergeben, also war Johann in Zeile 1.",
    "Rene war direkt neben einem Stand: F1 oder E4. Zeile 1 gehört Johann, also war Rene auf E4. "
    "Für Robert bleiben D2 und D6.",
    "Jessica war weiter oben als Robert. Mit Robert auf D2 bliebe für Jessica nur Zeile 1, und "
    "die gehört Johann. Also war Robert auf D6 und Leah damit auf B5.",
    "In Zeile 3 ist nur noch C3 frei: A3 ist ein Baum, D3 der Weihnachtsbaum, E3 und F3 sind Stand "
    "und Stehtisch, und Spalte B gehört Leah. Also war Johann nicht auf C1, sondern auf A1. In "
    "Zeile 2 bleibt damit nur F2.",
    "Jessica und der Orangenpunsch teilen sich C3 und F2. Stünde Jessica auf F2, wäre der "
    "Orangenpunsch allein im Hof, ohne eine weitere Person. Also war Jessica auf C3 und der "
    "Orangenpunsch auf F2.",
    "Bei den Punschständen war außer dem Orangenpunsch nur Rene. Also: Rene hat den "
    "Orangenpunsch ausgetrunken!",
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
