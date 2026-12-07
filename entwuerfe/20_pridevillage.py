"""Fall 20, Ach wie schön ist Wien: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/20_pridevillage.py              (prüfen)
         python3 entwuerfe/20_pridevillage.py --speichern  (einfrieren -> faelle/20_pridevillage.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "20_pridevillage.toml"
f = lade_fall(FALL)
Mi, St, So, Ni, Bi, Le, Al, Ka, Op = range(9)

# Aufstellung: Leah C1, Karlo H2, Michi D3, Alex F4, Sophie A5, Niki B6, Bindi E7,
# Ordnerweste G8, Stefan I9 (Weste und Stefan auf derselben Rasenfläche unten rechts).
HINWEISE = [
    (H.NebenObjekt(Mi, "Ka"),
     "Michi war direkt neben der Kamera und winkte in den Livestream."),
    (H.Abstand(St, Bi, "z", -2),
     "Stefan war genau zwei Zeilen unter Bindi und flocht am Blumenkranz weiter."),
    (H.Und([H.Schraeg(So, Ni), H.Oben(So, Ni)], So),
     "Sophie war schräg neben Niki, weiter oben."),
    (H.ImBereich(Ni, "D"),
     "Niki war in der Regenbogenparaden-Ausstellung und las die Schautafeln."),
    (H.NebenAnzahl(Bi, "Vs", 2),
     "Bindi war direkt neben zwei Ständen und kaufte Glitzer."),
    (H.ImBereich(Le, "E"),
     "Leah war an der Vienna Pride Stage und tanzte."),
    (H.InLinieMit(Al, "Sg", "s"),
     "Alex war in derselben Spalte wie das Schlagzeug und trommelte im Takt mit."),
    (H.Abstand(Ka, Le, "z", -1),
     "Karlo war genau eine Zeile unter Leah und aß eine Käsekrainer."),
]

LOESUNGSWEG = [
    "Niki war in der Ausstellung. Sophie war schräg neben Niki und weiter oben, also auch dort: "
    "auf A5 und B6, auf A6 und B7 oder auf B6 und A7. Die Spalten A und B gehören den beiden, "
    "und Zeile 6 ist in jedem Fall dabei.",
    "Alex war in Spalte F. Michi war direkt neben der Kamera, also auf E2 oder D3, denn F3 liegt "
    "in Alex' Spalte. Bindi war direkt neben zwei Ständen, ohne Spalte F und Zeile 6 also auf "
    "E5, E7, E8 oder D9. Die Spalten D und E gehören damit Michi und Bindi.",
    "Leah war an der Vienna Pride Stage. Ohne die Spalten D, E und F bleiben C1, C2, G1 und G2. "
    "Karlo war eine Zeile tiefer, also in Zeile 2 oder 3, genau wie Michi. Also war Leah in "
    "Zeile 1, Karlo in Zeile 2 und Michi auf D3. Bindi war damit in Spalte E.",
    "Stefan war genau zwei Zeilen unter Bindi. Unter E8 gibt es keine zwei Zeilen mehr, also war "
    "Bindi auf E5 oder E7 und Stefan in Zeile 7 oder 9.",
    "Sophie und Niki brauchen Zeile 6 und dazu Zeile 5 oder 7. Mit Bindi auf E5 wäre Zeile 5 "
    "besetzt und Stefan in Zeile 7. Also war Bindi auf E7, Stefan in Zeile 9, Sophie auf A5 und "
    "Niki auf B6.",
    "In Zeile 9 liegen B9 und D9 bis F9 in vergebenen Spalten, also war Stefan auf I9. Alex war "
    "in Spalte F, und die Zeilen 2, 3, 6 und 9 sind vergeben, also war Alex auf F4.",
    "Für Leah, Karlo und die Ordnerweste bleiben die Spalten C, G und H. Die Weste lag in Zeile "
    "8, und dort kommt davon nur G8 in Frage. Leah war damit auf C1 und Karlo auf H2.",
    "Auf den Rasenflächen war außer der Ordnerweste nur Stefan. Also: Stefan hat sich als "
    "Ordner verkleidet!",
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
