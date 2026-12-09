"""Fall 1, Ein bisschen (H)Opptimismus wird ja wohl erlaubt sein: von Hand entworfen.

Aufruf:  python3 entwuerfe/01_nuerburgstrasse.py              (prüfen)
         python3 entwuerfe/01_nuerburgstrasse.py --speichern  (einfrieren -> faelle/01_nuerburgstrasse.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "01_nuerburgstrasse.toml"
f = lade_fall(FALL)
Ra, Ca, Le, Jh, Ho = range(5)

# Aufstellung: Leah E1, Johann A2, Hopptimist B3, Ralf C4, Carli D5.
HINWEISE = [
    (H.NebenObjekt(Ra, "He"),
     "Ralf stand direkt neben dem Herd und kümmerte sich um die Töpfe."),
    (H.NebenObjekt(Ca, "Rg"),
     "Carli stand direkt neben dem Regal und suchte ein Spiel aus."),
    (H.AufObjekt(Le, "So"),
     "Leah machte es sich auf dem Sofa gemütlich."),
    (H.ImBereich(Jh, "D"),
     "Johann schnappte auf dem Balkon frische Luft."),
]

LOESUNGSWEG = [
    "Johann war auf dem Balkon, also auf A2 oder A3. Spalte A gehört damit Johann.",
    "Ralf stand direkt neben dem Herd, also auf A4 oder C4. Spalte A ist vergeben, also "
    "stand Ralf auf C4.",
    "Carli stand direkt neben dem Regal, also auf E4 oder D5. Zeile 4 gehört Ralf, also "
    "stand Carli auf D5.",
    "Leah machte es sich auf dem Sofa gemütlich, also auf D1 oder E1. Spalte D gehört Carli, "
    "also war Leah auf E1.",
    "Für den Hopptimisten bleibt Spalte B, in Zeile 2 oder 3. Auf B2 steht der Tisch, also "
    "war der Hopptimist auf B3, dem Stuhl und Johann stand auf A2.",
    "Im Wohnzimmer war außer dem Hopptimisten nur Leah. "
    "Also: Leah hat alle Hopptimisten angestupst!",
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
