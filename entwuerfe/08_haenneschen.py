"""Fall 8, Ungerbotz-Alarm em Hänneschen: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/08_haenneschen.py              (prüfen)
         python3 entwuerfe/08_haenneschen.py --speichern  (einfrieren -> faelle/08_haenneschen.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "08_haenneschen.toml"
f = lade_fall(FALL)
Tu, Ra, Le, Ha, Ba, Sc, OB = range(7)

# Aufstellung (an Spalte D gespiegelt): Bärbelchen D1, Schäl A2, OB C3, Leah G4, Tünnes E5,
# Hännesche F6, Ralf B7.
HINWEISE = [
    (H.NebenObjekt(Tu, "Kö"),
     "Tünnes stand direkt neben dem Kölschstand."),
    (H.Und([H.ImBereich(Ra, "A"), H.NebenObjekt(Ra, "Rg")], Ra),
     "Ralf stand im Backstage, direkt neben einem Regal."),
    (H.Und([H.AufObjekt(Le, "Ba"), H.Abstand(Ba, Le, "z", 3)], Le),
     "Leah saß auf einer Bank, genau drei Zeilen unter Bärbelchen."),
    (H.Und([H.ImBereich(Ha, "B"), H.Links(Tu, Ha, True)], Ha),
     "Hännesche stand auf der Bühne, weiter rechts als Tünnes."),
    (H.Und([H.ImBereich(Ba, "D"), H.NichtAufObjekt(Ba, "Ba")], Ba),
     "Bärbelchen war im Saal, aber nicht auf einer Bank."),
    (H.Und([H.ImBereich(Sc, "C"), H.NebenObjekt(Sc, "Wb")], Sc),
     "Schäl stand im Foyer, direkt neben einem Weihnachtsbaum."),
]

LOESUNGSWEG = [
    "Tünnes stand neben dem Kölschstand: E5 oder F6. Hännesche war weiter rechts als "
    "Tünnes, ebenfalls auf der Bühne. Stünde Tünnes auf F6, bliebe für Hännesche nur "
    "Spalte G und dort stehen auf der Bühne der Schneemann und der Weihnachtsbaum. Also "
    "stand Tünnes auf E5. Hännesche stand dann auf F5 oder F6 und F5 liegt in Tünnes' "
    "Zeile: Hännesche stand auf F6.",
    "Bärbelchen war im Saal, aber nicht auf einer Bank, also in Spalte D: D1 bis D4. Leah "
    "saß genau drei Zeilen tiefer auf einer Bank. Das geht nur mit Bärbelchen in Zeile 1 "
    "und Leah in Zeile 4. Bärbelchen stand also auf D1. Von den Bänken in Zeile 4 liegen "
    "E4 und F4 in den Spalten von Tünnes und Hännesche, also saß Leah auf G4.",
    "Schäl stand im Foyer neben einem Weihnachtsbaum: B1 oder A2. Zeile 1 gehört "
    "Bärbelchen, also stand Schäl auf A2.",
    "Ralf stand im Backstage neben einem Regal: A6, D6, B7 oder C7. Die Zeilen 5 und 6 "
    "sind schon belegt, also war Ralf in Zeile 7. Für den OB bleiben Zeile 3 und die "
    "Spalten B und C. B3 ist ein Stehtisch, also stand der OB auf C3 und Ralf auf B7.",
    "Der OB stand im Foyer und dort war außer ihm nur der Schäl. "
    "Also: Schäl hätt däm OB de Ungerbotz huhjetrocke!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
