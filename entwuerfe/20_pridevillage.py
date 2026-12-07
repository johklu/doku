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

# Aufstellung: Leah G1, Karlo H2, Michi D3, Alex F4, Stefan C5, Sophie A6, Niki B7, Bindi E8,
# Ordnerweste I9.
HINWEISE = [
    (H.NebenObjekt(Mi, "Ka"),
     "Michi war direkt neben der Kamera und winkte in den Livestream."),
    (H.NebenObjekt(St, "Su"),
     "Stefan war direkt neben einem Strauch und pflückte Blüten für den Kranz."),
    (H.Und([H.ImBereich(So, "D"), H.Oben(So, Ni)], So),
     "Sophie war in der Regenbogenparaden-Ausstellung, weiter oben als Niki."),
    (H.Abstand(Ni, St, "s", 1),
     "Niki war genau eine Spalte links von Stefan."),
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
    "Stefan war direkt neben einem Strauch, also auf A4, C5 oder B9. Niki war eine Spalte links "
    "von Stefan, also war Stefan nicht in Spalte A. Sophie war in der Ausstellung, also in "
    "Spalte A oder B. Auf B9 bliebe für Niki nur Spalte A, und Sophie hätte keinen Platz. Also "
    "war Stefan auf C5, Niki in Spalte B und Sophie in Spalte A.",
    "Sophie war damit auf A6 oder A7, denn A5 liegt in Stefans Zeile. Niki war weiter unten als "
    "Sophie, also auf B7, B8 oder B9.",
    "Wer war in Spalte I? Dort sind nur die WCs und I9 frei. Karlo war eine Zeile unter Leah, "
    "also in Zeile 2, 3 oder 4, wo Spalte I zugestellt ist. Auch zu allen anderen passt Spalte I "
    "nicht. Also lag die Ordnerweste in Spalte I.",
    "In den WCs wäre die Weste allein gewesen, denn auf H6 und H7 passt niemand. Also lag sie "
    "auf I9, auf einer Rasenfläche. Dort war außer ihr nur Stefan. Niki war also nicht auf B8 "
    "oder B9, sondern auf B7, und Sophie war auf A6.",
    "Bindi war direkt neben zwei Ständen, also auf E5, E7, E8, D6, F6, D9 oder F9. Die Zeilen 5, "
    "6, 7 und 9 sind vergeben, also war Bindi auf E8.",
    "Alex war in Spalte F, ohne die Zeilen 6 und 9 also auf F2, F3 oder F4. Michi war in Zeile 2 "
    "oder 3, Karlo in Zeile 2, 3 oder 4. In Zeile 1 kann damit nur Leah gewesen sein, auf G1, "
    "denn C1 liegt in Stefans Spalte. Karlo war also in Zeile 2.",
    "In Zeile 4 bleibt nur Alex, auf F4. Michi war direkt neben der Kamera: E2 liegt in Bindis "
    "Spalte, F3 in Alex' Spalte, also war Michi auf D3. Für Karlo bleibt in Zeile 2 nur H2.",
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
