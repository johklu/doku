"""Fall 16, Wer lesen kann, ist klar im Vorteil: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/16_traube.py              (prüfen)
         python3 entwuerfe/16_traube.py --speichern  (einfrieren -> faelle/16_traube.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "16_traube.toml"
f = lade_fall(FALL)
Sf, Ya, Mi, Ni, So, Le, Jh, Op = range(8)

# Aufstellung: Opernprogramm G1, Leah D2, Michi H3, Niki E4, Sophie A5, Yanna B6, Stefan C7, Johann F8.
HINWEISE = [
    (H.Schraeg(Sf, Ya),
     "Stefan war schräg neben Yanna."),
    (H.Und([H.NebenAnzahl(Ya, "Sh", 2), H.Links(Ya, Ni)], Ya),
     "Yanna war zwischen zwei Stehtischen, weiter links als Niki."),
    (H.AufObjekt(Mi, "Wc"),
     "Michi saß auf einer Toilette und ließ sich Zeit."),
    (H.InLinieMit(Ni, "Sr", "z"),
     "Niki war in derselben Zeile wie der Schrank und bereitete die Opernfrage vor."),
    (H.Und([H.AufObjekt(So, "Ba"), H.Abstand(Mi, So, "z", 2)], So),
     "Sophie saß auf der Bank, genau zwei Zeilen unter Michi."),
    (H.InLinieMit(Le, "Wa", "z"),
     "Leah war in derselben Zeile wie das Waschbecken."),
    (H.NebenObjekt(Jh, "Th"),
     "Johann war direkt neben der Theke."),
]

LOESUNGSWEG = [
    "Niki war in Zeile 4, der Zeile des Schranks, und Leah in Zeile 2, der Zeile des "
    "Waschbeckens.",
    "Zwischen zwei Stehtischen liegen nur B3, B6 und F8. Auf F8 wäre Yanna nicht weiter links "
    "als Niki, denn in Zeile 4 stehen rechts von F nur Schrank und Boiler. Yanna war also in "
    "Spalte B.",
    "Stefan war schräg neben Yanna. Schräg neben B3 liegen nur Felder in den Zeilen 2 und 4. "
    "Also war Yanna auf B6, und Stefan auf A5, C5, A7 oder C7.",
    "Michi saß auf einer Toilette, also auf F1, H1 oder H3. Sophie saß zwei Zeilen tiefer auf "
    "der Bank, also auf A3 oder A5. Spalte A gehört damit Sophie, und Stefan war auf C5 oder C7.",
    "Johann war direkt neben der Theke, also an der Bar.",
    "Angenommen, Michi wäre in Zeile 1 und Sophie auf A3. In Spalte E lägen E1 und E3 dann in "
    "deren Zeilen, also wäre Niki auf E4 an der Bar. Das Programm müsste in Zeile 5, 7 oder 8 "
    "sein, und dort ist in den freien Spalten D bis H alles Bar. Dort wären dann aber schon Niki "
    "und Johann. Also saß Michi auf H3, der einzigen Toilette in Zeile 3, und Sophie auf A5. "
    "Für Stefan bleibt C7.",
    "Für Johann bleibt neben der Theke nur noch Zeile 8, und weil Spalte H Michi gehört, war "
    "Johann auf F8.",
    "Für das Programm bleibt Zeile 1, also D1, E1 oder G1. Im Hauptraum waren schon Sophie, "
    "Yanna und Stefan, also lag es auf der Toilette bei Michi. Leah war damit nicht auf der "
    "Toilette, sondern auf D2. Niki bleibt nur E4, und das Programm lag auf G1.",
    "Auf der Toilette war außer dem Opernprogramm nur Michi. "
    "Also: Michi hat das Programm wohl genauer studiert!",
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
