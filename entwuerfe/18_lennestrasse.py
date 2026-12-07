"""Fall 18, Ostern?: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/18_lennestrasse.py              (prüfen)
         python3 entwuerfe/18_lennestrasse.py --speichern  (einfrieren -> faelle/18_lennestrasse.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "18_lennestrasse.toml"
f = lade_fall(FALL)
St, Os, Ke, Le, Jh, Ro, Ha, Ei = range(8)

# Aufstellung: Oskar F1, Leah H2, Keke E3, Osterei D4, Hanna A5, Rolf C6, Steffi G7, Johann B8.
HINWEISE = [
    (H.NebenObjekt(St, "Fe"),
     "Steffi war direkt neben dem Fernseher und suchte Weihnachtsmusik aus."),
    (H.Abstand(Os, Ke, "z", 2),
     "Oskar war genau zwei Zeilen über Keke."),
    (H.NebenObjekt(Ke, "Sd"),
     "Keke war direkt neben einem Schreibtisch und bastelte Strohsterne."),
    (H.Und([H.AufObjekt(Le, "St"), H.Oben(Le, Ke)], Le),
     "Leah saß auf einem Stuhl, weiter oben als Keke."),
    (H.Links(Jh, Ro),
     "Johann war weiter links als Rolf."),
    (H.Abstand(Ro, Ha, "z", -1),
     "Rolf war genau eine Zeile unter Hanna."),
    (H.ImBereich(Ha, "G"),
     "Hanna war im Bad und machte sich frisch."),
]

LOESUNGSWEG = [
    "Hanna war im Bad, also auf A5 oder A6. Rolf war genau eine Zeile darunter, also in Zeile "
    "6 oder 7.",
    "Steffi war direkt neben dem Fernseher, also auf F6 oder G7, ebenfalls in Zeile 6 oder 7. "
    "Steffi und Rolf teilen sich diese beiden Zeilen. Hanna war damit auf A5, Rolf in Zeile 6 "
    "und Steffi auf G7.",
    "Leah saß auf einem Stuhl. Spalte G gehört Steffi, also bleiben H2 und H3. Keke war direkt "
    "neben einem Schreibtisch. Ohne die Spalten G und H bleiben D2 und E3. Weil Leah weiter oben "
    "war als Keke, war Leah auf H2 und Keke auf E3.",
    "Oskar war zwei Zeilen über Keke, also in Zeile 1. Für Johann und das Osterei bleiben die "
    "Zeilen 4 und 8.",
    "Im Raum des Ostereis war genau eine Person. Im Wohnzimmer waren schon Steffi und Leah. Im "
    "Treppenhaus, in der Küche und im Schlafzimmer läge das Osterei auf B4, B8 oder D8, und "
    "alle anderen Felder dieser Räume liegen in vergebenen Zeilen oder Spalten. Also lag es im "
    "Flur auf C4 oder D4.",
    "Johann war dann in Zeile 8, die Person im Flur kann also nur Rolf sein. Rolf war auf C6 "
    "statt auf F6, und das Osterei lag auf D4.",
    "Johann war weiter links als Rolf, also auf B8. Für Oskar bleibt in Zeile 1 nur F1.",
    "Im Flur war außer dem Osterei nur Rolf. Also: Rolf hat das Osterei aufgehängt!",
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
