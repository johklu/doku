"""Fall 17b, Christmas Party: deutsche Fassung von Fall 17 (gleiche Aufstellung und Hinweise).

Aufruf:  python3 entwuerfe/17b_augarten_de.py              (prüfen)
         python3 entwuerfe/17b_augarten_de.py --speichern  (einfrieren -> faelle/17b_augarten_de.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "17b_augarten_de.toml"
f = lade_fall(FALL)
Ma, Mo, Mi, Le, Fl, Se, Ha, La, Jo, Pi, Op = range(11)

# Aufstellung: Pier H1, Seli G2, Lari I3, Hanni K4, Maxi B5, Moro F6, Miri C7,
# Joni J8, Leni E9, Omino A10 (Badewanne), Flo D11 (Toilette).
HINWEISE = [
    (H.Und([H.ImBereich(Ma, "A"), H.NebenObjekt(Ma, "Sm")], Ma),
     "Maxi war im eigenen Zimmer, direkt neben einem Schneemann."),
    (H.NebenObjekt(Mo, "Kü"),
     "Moro war direkt neben dem Kühlschrank und entkorkte den Prosecco."),
    (H.Abstand(Mi, Ma, "s", -1),
     "Miri war genau eine Spalte rechts von Maxi und sang Last Christmas."),
    (H.Und([H.ImBereich(Le, "C"), H.NebenObjekt(Le, "Wb")], Le),
     "Leni war im Flur, direkt neben einem Weihnachtsbaum."),
    (H.Abstand(Fl, Le, "z", -2),
     "Flo war genau zwei Zeilen unter Leni und tanzte."),
    (H.NebenObjekt(Se, "Pf"),
     "Seli war direkt neben einer Pflanze und machte Fotos."),
    (H.Abstand(Ha, Pi, "z", -3),
     "Hanni war genau drei Zeilen unter Pier und packte ein Geschenk aus."),
    (H.Und([H.ImBereich(La, "B"), H.NebenObjekt(La, "Wb")], La),
     "Lari war in Moros Zimmer, direkt neben einem Weihnachtsbaum."),
    (H.NebenObjekt(Jo, "So"),
     "Joni war direkt neben dem Sofa und aß Panettone."),
    (H.Und([H.ImBereich(Pi, "F"), H.AmRand(Pi)], Pi),
     "Pier war auf dem Balkon, am äußeren Rand des Plans."),
]

LOESUNGSWEG = [
    "Pier war auf dem Balkon am äußeren Rand: D1 oder H1, auf jeden Fall in Zeile 1. "
    "Hanni war drei Zeilen unter Pier, also in Zeile 4.",
    "Leni war im Flur neben einem Weihnachtsbaum: F8 oder E9. Joni war neben dem Sofa: "
    "H9, I8, J8 oder K9. Die Zeilen 8 und 9 gehören also Leni und Joni. Flo war zwei "
    "Zeilen unter Leni, also in Zeile 10 oder 11.",
    "Lari war in Moros Zimmer neben einem Weihnachtsbaum: I1, J2 oder I3, ohne Zeile 1 "
    "also J2 oder I3. Seli war neben einer Pflanze: D1, H1, G2 oder B6, ohne Zeile 1 also "
    "G2 oder B6. Maxi war im eigenen Zimmer neben einem Schneemann: C4, B5 oder C6, ohne "
    "Zeile 4 also B5 oder C6.",
    "Wäre Seli auf B6, bliebe für Maxi nichts: B5 liegt in Spalte B und C6 in Zeile 6. "
    "Also war Seli auf G2 und Lari ohne Zeile 2 auf I3.",
    "Moro war neben dem Kühlschrank: F6 oder G7. Spalte G gehört Seli, also war Moro auf "
    "F6. Maxi war ohne Zeile 6 auf B5 und Miri eine Spalte weiter rechts in Spalte C.",
    "Leni konnte nicht mehr in Spalte F sein. Also war Leni auf E9 und Flo zwei Zeilen "
    "darunter in Zeile 11: C11 oder D11. Spalte C gehört Miri, also war Flo auf D11 und "
    "Pier nicht auf D1, sondern auf H1. Für Joni fallen Zeile 9 und Spalte I weg, also war "
    "Joni auf J8.",
    "Frei sind nur noch die Zeilen 7 und 10 und die Spalten A und K. Miri in Spalte C war "
    "also auf C7 oder C10, Hanni in Zeile 4 auf A4 oder K4. Das Omino di neve belegt die "
    "übrige Zeile und Spalte: K7 oder A10, denn A7 und K10 sind nicht frei.",
    "Wäre das Omino auf K7, wären mit ihm Leni und Joni im Flur. Im Bereich des „Opfers“ war "
    "aber genau eine weitere Person. Also war das Omino auf A10, Hanni auf K4 und Miri auf C7.",
    "Im Bad war außer dem Omino di neve nur Flo. Also: Flo hat das Omino di neve geklaut!",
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
