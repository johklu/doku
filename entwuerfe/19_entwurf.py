"""Fall 19: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).
OFFEN: Titel, Ort, Frage, Tat, Intro und das „Opfer“ fehlen noch; die Texte unten
sprechen vorläufig von „dem Opfer“.

Aufruf:  python3 entwuerfe/19_entwurf.py              (prüfen)
         python3 entwuerfe/19_entwurf.py --speichern  (einfrieren -> faelle/19_entwurf.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "19_entwurf.toml"
f = lade_fall(FALL)
Ca, Le, Ka, Ra, Ll, Pi, Ju, Op = range(8)

# Aufstellung: Rabea E1, Leah B2, Kaja D3, Julia G4, Lloyd H5, Carli A6, Opfer C7, Pia F8.
HINWEISE = [
    (H.Und([H.NebenObjekt(Ca, "Be"), H.AmRand(Ca)], Ca),
     "Carli war am Rand, direkt neben dem Bett."),
    (H.NebenObjekt(Le, "Fe"),
     "Leah war direkt neben dem Fernseher."),
    (H.Und([H.AufObjekt(Ka, "St"), H.Abstand(Ka, Ra, "z", -2)], Ka),
     "Kaja saß auf einem Stuhl, genau zwei Zeilen unter Rabea."),
    (H.Links(Ka, Ra, umgekehrt=True),
     "Rabea war weiter rechts als Kaja."),
    (H.Und([H.Abstand(Ll, Ju, "z", -1), H.Links(Ju, Ll, umgekehrt=True)], Ll),
     "Lloyd war genau eine Zeile unter Julia und weiter rechts."),
    (H.Oben(Ca, Pi, umgekehrt=True),
     "Pia war weiter unten als Carli."),
    (H.AufObjekt(Ju, "Bw"),
     "Julia saß in der Badewanne."),
]

LOESUNGSWEG = [
    "Kaja saß auf einem Stuhl, genau zwei Zeilen unter Rabea. Die Stühle stehen in den Zeilen "
    "1 und 3, also saß Kaja in Zeile 3 und Rabea war in Zeile 1.",
    "Rabea war weiter rechts als Kaja. In Zeile 1 liegt nichts rechts von Spalte E, also saß "
    "Kaja nicht auf E3, sondern auf D3, und Rabea war auf E1.",
    "Julia saß in der Badewanne, also auf G4 oder H4. Lloyd war eine Zeile darunter und weiter "
    "rechts. Rechts von H gibt es nichts, also saß Julia auf G4 und Lloyd war auf H5.",
    "Leah war direkt neben dem Fernseher, also auf A1, C1 oder B2. Zeile 1 gehört Rabea, also "
    "war Leah auf B2.",
    "Carli war am Rand direkt neben dem Bett, also auf A5 oder A6. Zeile 5 gehört Lloyd, also "
    "war Carli auf A6.",
    "Für Pia und das Opfer bleiben die Zeilen 7 und 8 und die Spalten C und F. In Zeile 8 ist "
    "nur F8 möglich, in Zeile 7 also C7. Wäre Pia auf C7, läge das Opfer auf F8 im Flur, wo "
    "sonst niemand war. Dann gäbe es keinen Übeltäter. Also war Pia auf F8 und das Opfer auf C7.",
    "Im Schlafzimmer war außer dem Opfer nur Carli. Also: Carli war es!",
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
