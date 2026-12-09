"""Fall 16 – Don't Obstler and drive: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/16_obstler.py              (prüfen)
         python3 entwuerfe/16_obstler.py --speichern  (einfrieren -> faelle/16_obstler.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "16_obstler.toml"
f = lade_fall(FALL)
Le, Jo, Mx, Mo, La, Mr, Fl, Se, Pi, Ob = range(10)

# Aufstellung: Leah H7, Johann G10, Maxi I3, Moro F1, Lari A9, Marco D8, Flo C4,
# Seli B5, Pierre J6, Obstler E2 (an der Theke). Der Lift bleibt leer.
HINWEISE = [
    (H.NebenObjekt(Le, "Fs"),
     "Leah stand direkt neben dem Felsen."),
    (H.Und([H.ImBereich(Jo, "D"), H.Abstand(Le, Jo, "z", 3)], Jo),
     "Johann war auf der zweiten roten Piste, genau drei Zeilen unter Leah."),
    (H.Und([H.ImBereich(Mx, "G"), H.AufObjekt(Mx, "Ba")], Mx),
     "Maxi saß an der Schirmbar auf einer Bank."),
    (H.Und([H.ImBereich(Mo, "F"), H.InLinieMit(Mo, "Km", "z")], Mo),
     "Moro war auf der Ski-Hütte, in derselben Zeile wie der Kamin."),
    (H.Und([H.Links(La, Se), H.Oben(Mr, La)], La),
     "Lari stand weiter links als Seli, aber weiter unten als Marco."),
    (H.AufObjekt(Mr, "Bk"),
     "Marco fuhr gerade über einen Buckel."),
    (H.Und([H.ImBereich(Fl, "B"), H.NebenObjekt(Fl, "Sz")], Fl),
     "Flo stand auf der ersten roten Piste, direkt neben einer Schanze."),
    (H.Und([H.ImBereich(Se, "A"), H.Abstand(Fl, Se, "z", 1)], Se),
     "Seli war auf der blauen Piste, genau eine Zeile unter Flo."),
    (H.AufObjekt(Pi, "Sz"),
     "Pierre sprang gerade waghalsig über eine Schanze."),
]

LOESUNGSWEG = [
    "Neben dem Felsen liegen auf der zweiten roten Piste nur H7 und G8, denn G6 ist eine "
    "Schneekanone und F7 gehört zum Lift. Johann stand genau drei Zeilen unter Leah. Von G8 "
    "aus wäre das Zeile 11, die es nicht gibt. Also stand Leah auf H7, und Johann war in "
    "Zeile 10 auf G10, I10 oder J10 (H10 ist Leahs Spalte).",
    "Flo stand neben der Schanze D4 auf der ersten roten Piste: D3, C4 oder D5. Seli war "
    "genau eine Zeile tiefer auf der blauen Piste, also in Zeile 4, 5 oder 6 und damit in "
    "Spalte A oder B. Lari stand weiter links als Seli. Das geht nur, wenn Seli in Spalte B "
    "war und Lari in Spalte A.",
    "Marco fuhr über einen Buckel: D8, I8, J8 oder J9. Lari war weiter unten als Marco, "
    "also in Zeile 9 oder 10. Zeile 10 gehört Johann, darum stand Lari auf A9. Marco war "
    "höher, also in Zeile 8: D8, I8 oder J8.",
    "Moro war auf der Hütte in der Zeile des Kamins, also in Zeile 1: F1, G1 oder I1 (H1 "
    "ist Leahs Spalte). Maxi saß auf einer Bank der Schirmbar: I3, J3 oder I4 (H4 ist "
    "Leahs Spalte). Pierre sprang über eine Schanze: D4 oder J6 (A6 ist Laris Spalte).",
    "Wer kann in Zeile 2 stehen? Moro ist in Zeile 1, Maxi in Zeile 3 oder 4, Flo in "
    "Zeile 3 bis 5, Seli in Zeile 4 bis 6, Pierre in Zeile 4 oder 6 und Marco in Zeile 8. "
    "Zeile 2 bleibt also für den Obstler. Auch in Spalte E kann sonst niemand stehen. Der "
    "Obstler stand also auf E2, an der Theke der Hütte.",
    "Spalte F kann jetzt nur noch Moro füllen: Moro stand auf F1. Spalte C kann nur noch "
    "Flo füllen: Flo stand auf C4, und Seli eine Zeile tiefer auf B5.",
    "Zeile 4 gehört Flo. Damit sprang Pierre über die Schanze J6, und Maxi saß in Zeile 3 "
    "auf I3 (J3 ist Pierres Spalte). Marco fuhr in Zeile 8 über den Buckel D8 (I8 und J8 "
    "sind Maxis und Pierres Spalten), und Johann stand auf G10.",
    "Der Obstler stand auf der Ski-Hütte, und dort war außer ihm nur Moro. "
    "Also: Moro hat den Obstler gekippt!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
