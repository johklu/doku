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

# Aufstellung: Opernprogramm G1, Leah D2, Michi H3, Niki E4, Yanna A5, Sophie B6, Stefan C7, Johann F8.
HINWEISE = [
    (H.Schraeg(Sf, So),
     "Stefan war schräg neben Sophie."),
    (H.Und([H.AufObjekt(Ya, "Ba"), H.Abstand(Mi, Ya, "z", 2)], Ya),
     "Yanna saß auf der Bank, genau zwei Zeilen unter Michi."),
    (H.AufObjekt(Mi, "Wc"),
     "Michi saß auf einer Toilette und ließ sich Zeit."),
    (H.InLinieMit(Ni, "Sr", "z"),
     "Niki war in derselben Zeile wie der Schrank und bereitete die Opernfrage vor."),
    (H.Und([H.NebenAnzahl(So, "Sh", 2), H.Links(So, Ni)], So),
     "Sophie war zwischen zwei Stehtischen, weiter links als Niki."),
    (H.InLinieMit(Le, "Wa", "z"),
     "Leah war in derselben Zeile wie das Waschbecken."),
    (H.NebenObjekt(Jh, "Th"),
     "Johann war direkt neben der Theke."),
]

LOESUNGSWEG = [
    "Michi saß auf einer Toilette, also auf F1, H1 oder H3. Niki war in Zeile 4, der Zeile "
    "des Schranks, und Leah in Zeile 2, der Zeile des Waschbeckens.",
    "Zwischen zwei Stehtischen liegen nur B3, B6 und F8. Auf F8 wäre Sophie nicht weiter links "
    "als Niki, denn rechts von F4 stehen nur Schrank und Boiler. Sophie war also in Spalte B.",
    "Stefan war schräg neben Sophie, im selben Bereich. Schräg neben B3 liegt nichts außerhalb "
    "der Zeilen 2 und 4. Also war Sophie auf B6, und Stefan auf A5, C5, A7 oder C7.",
    "Yanna saß auf der Bank, also in Spalte A, genau zwei Zeilen unter Michi. Michi war in "
    "Zeile 1 oder 3, also saß Yanna auf A3 oder A5. Spalte C gehört damit Stefan.",
    "Wo war das Opernprogramm? Nicht im Hauptraum, dort waren schon Yanna, Sophie und Stefan. "
    "Johann war neben der Theke, also an der Bar, und Michi auf der Toilette. Das Programm war "
    "also entweder an der Bar, mit Johann allein, oder auf der Toilette, mit Michi allein.",
    "Angenommen, es war an der Bar. Dann war Niki im Hauptraum, und weil A4 und C4 vergeben "
    "sind, auf D4. Für Spalte E bliebe niemand: E4 liegt in Nikis Zeile, und auf E1 oder E3 "
    "kämen nur Michi und Leah in Frage. Michi saß aber auf einer Toilette, und Leah war in "
    "Zeile 2. Also war das Programm auf der Toilette, und Michi war dort allein.",
    "Leah war damit nicht auf der Toilette. In Zeile 2 bleibt ohne die Spalten A und C nur D2.",
    "Johann war direkt neben der Theke, also auf E4, D5, D6, D7, F8 oder H8. E4 liegt in "
    "Nikis Zeile, und Spalte D gehört Leah. Also war Johann auf F8 oder H8.",
    "In Spalte G liegt G2 in Leahs Zeile, und auf G5 an der Bar kämen nur Niki und Johann in "
    "Frage, die in den Zeilen 4 und 8 sind. Auf G1 oder G3 kann nur das Programm sein, denn "
    "Michi saß auf einer Toilette. In Spalte E bleibt damit nur E4 für Niki.",
    "In Zeile 7 sind nur A7, C7 und D7 frei. Die Spalten A und D sind vergeben, also war "
    "Stefan auf C7.",
    "Frei sind noch die Zeilen 1, 3 und 5. Säße Yanna auf A3, wäre Michi in Zeile 1 und das "
    "Programm in Zeile 5, wo weder G1 noch G3 liegt. Also saß Yanna auf A5, Michi auf H3, und "
    "Johann war auf F8.",
    "Für das Opernprogramm bleibt G1. Auf der Toilette war außer ihm nur Michi. "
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
