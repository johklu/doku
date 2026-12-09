"""Fall 3, Wat fott es, es fott: von Hand entworfen (Karte, Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/03_dom.py              (prüfen)
         python3 entwuerfe/03_dom.py --speichern  (einfrieren -> faelle/03_dom.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "03_dom.toml"
f = lade_fall(FALL)
Le, La, Mc, Jo, Op = range(5)

# Aufstellung: Lari B1, Johann E2, Opferkerze C3, Marco A4, Leah D5.
HINWEISE = [
    (H.Und([H.NebenObjekt(Le, "Ba"), H.AmRand(Le)], Le),
     "Leah war direkt neben einer Bank, am äußeren Rand des Plans, und schaute zum Gewölbe hoch."),
    (H.Und([H.ImBereich(La, "A"), H.AufObjekt(La, "Ba")], La),
     "Lari saß im Chor auf einer Bank und betete für ein freies Kölsch."),
    (H.AufObjekt(Mc, "Bc"),
     "Marco saß in einem Beichtstuhl und wartete auf die Absolution."),
    (H.Abstand(Jo, La, "s", -3),
     "Johann war genau drei Spalten rechts von Lari und staunte über die bunten Fenster."),
]

LOESUNGSWEG = [
    "Lari saß im Chor auf einer Bank: B1 oder D1. Johann war drei Spalten weiter rechts, und "
    "rechts von D gibt es nur noch eine Spalte. Also war Lari auf B1 und Johann in Spalte E.",
    "Marco saß in einem Beichtstuhl: A4 oder E4. Spalte E gehört Johann, also war Marco auf A4.",
    "In Spalte E sind E2 und E4 frei, Zeile 4 gehört aber Marco. Also war Johann auf E2.",
    "Für Leah und die Opferkerze bleiben die Zeilen 3 und 5 und die Spalten C und D. Am äußeren "
    "Rand liegen davon nur C5 und D5, und nur D5 ist direkt neben einer Bank. Also war Leah auf "
    "D5 und die Opferkerze auf C3.",
    "Im Mittelschiff war außer der Opferkerze nur Leah. Also: Leah hat die Opferkerze ausgepustet!",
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
