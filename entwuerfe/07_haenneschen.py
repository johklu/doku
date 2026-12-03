"""Fall 7, Ungerbotz-Alarm em Hänneschen: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/07_haenneschen.py              (prüfen)
         python3 entwuerfe/07_haenneschen.py --speichern  (einfrieren -> faelle/07_haenneschen.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "07_haenneschen.toml"
f = lade_fall(FALL)
Tu, Ra, Le, Ha, Ba, Sc, OB = range(7)

# Aufstellung: Bärbelchen D1, Schäl G2, OB E3, Leah A4, Tünnes C5, Hännesche B6, Ralf F7.
HINWEISE = [
    (H.NebenObjekt(Tu, "Kö"),
     "Tünnes stand direkt neben dem Kölschstand."),
    (H.Und([H.ImBereich(Ra, "A"), H.NebenObjekt(Ra, "Rg")], Ra),
     "Ralf stand im Backstage, direkt neben einem Regal."),
    (H.Und([H.AufObjekt(Le, "Ba"), H.Abstand(Ba, Le, "z", 3)], Le),
     "Leah saß auf einer Bank, genau drei Zeilen unter Bärbelchen."),
    (H.Und([H.ImBereich(Ha, "B"), H.Links(Ha, Tu)], Ha),
     "Hännesche stand auf der Bühne, weiter links als Tünnes."),
    (H.Und([H.ImBereich(Ba, "D"), H.NichtAufObjekt(Ba, "Ba")], Ba),
     "Bärbelchen war im Saal, aber nicht auf einer Bank."),
    (H.Und([H.ImBereich(Sc, "C"), H.NebenObjekt(Sc, "Wb")], Sc),
     "Schäl stand im Foyer, direkt neben einem Weihnachtsbaum."),
]

LOESUNGSWEG = [
    "Tünnes stand neben dem Kölschstand: B6 oder C5. Hännesche war weiter links als "
    "Tünnes, ebenfalls auf der Bühne. Stünde Tünnes auf B6, bliebe für Hännesche nur "
    "Spalte A, und dort stehen auf der Bühne der Schneemann und der Weihnachtsbaum. Also "
    "stand Tünnes auf C5. Hännesche stand dann auf B5 oder B6, und B5 liegt in Tünnes' "
    "Zeile: Hännesche stand auf B6.",
    "Bärbelchen war im Saal, aber nicht auf einer Bank, also in Spalte D: D1 bis D4. Leah "
    "saß genau drei Zeilen tiefer auf einer Bank. Das geht nur mit Bärbelchen in Zeile 1 "
    "und Leah in Zeile 4. Bärbelchen stand also auf D1. Von den Bänken in Zeile 4 liegen "
    "B4 und C4 in den Spalten von Hännesche und Tünnes, also saß Leah auf A4.",
    "Schäl stand im Foyer neben einem Weihnachtsbaum: F1 oder G2. Zeile 1 gehört "
    "Bärbelchen, also stand Schäl auf G2.",
    "Ralf stand im Backstage neben einem Regal: D6, G6, E7 oder F7. Die Zeilen 5 und 6 "
    "sind schon belegt, also war Ralf in Zeile 7. Für den OB bleiben Zeile 3 und die "
    "Spalten E und F. F3 ist ein Stehtisch, also stand der OB auf E3, und Ralf auf F7.",
    "Der OB stand im Foyer, und dort war außer ihm nur der Schäl. "
    "Also: Schäl hätt däm OB de Ungerbotz huhjetrocke!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
