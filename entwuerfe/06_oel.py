"""Fall 6, Zu viel Öl im Getriebe: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/06_oel.py              (prüfen)
         python3 entwuerfe/06_oel.py --speichern  (einfrieren -> faelle/06_oel.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "06_oel.toml"
f = lade_fall(FALL)
Le, Mi, St, An, Ma, Je, Oe = range(7)

# Aufstellung: Stefan D1, Anna G2, Öl E3, Marie C4, Michi A5, Jessica F6, Leah B7.
HINWEISE = [
    (H.Und([H.AufObjekt(Le, "Fa"), H.Links(Le, Ma), H.Links(Mi, Le, umgekehrt=True)], Le),
     "Leah saß auf einem Fahrrad, weiter links als Marie, aber weiter rechts als Michi."),
    (H.Und([H.ImBereich(Mi, "A"), H.Abstand(Mi, Le, "z", 2)], Mi),
     "Michi war im Studio 1, genau zwei Zeilen über Leah."),
    (H.AufObjekt(St, "Du"),
     "Stefan stand unter einer Dusche."),
    (H.Und([H.AufObjekt(An, "Fa"), H.InLinieMit(An, "Ba", "z"), H.Links(Je, An, umgekehrt=True)], An),
     "Anna saß auf einem Fahrrad in derselben Zeile wie eine Bank, weiter rechts als Jessica."),
    (H.Und([H.ImBereich(Ma, "E"), H.Abstand(Ma, St, "s", 1)], Ma),
     "Marie war in der Lobby, genau eine Spalte links von Stefan."),
    (H.NebenObjekt(Je, "Th"),
     "Jessica stand direkt neben der Theke."),
]

LOESUNGSWEG = [
    "Stefan stand unter einer Dusche, also auf B1 oder D1. Marie war genau eine Spalte "
    "links von ihm in der Lobby. Von B1 aus wäre das Spalte A, dort gibt es aber keine "
    "Lobby. Also stand Stefan auf D1 und Marie in Spalte C auf C4, dem einzigen "
    "Lobby-Feld in dieser Spalte.",
    "Bänke gibt es nur in Zeile 2, und dort stehen die Fahrräder E2 und G2: Anna saß auf "
    "einem davon. Jessica stand neben der Theke, auf F6 oder G5. Anna war weiter rechts "
    "als Jessica. Stünde Jessica auf G5, wäre rechts von ihr kein Platz mehr. Also stand "
    "Jessica auf F6 und Anna saß auf G2.",
    "Leah war weiter links als Marie und weiter rechts als Michi. Spalte A geht für sie "
    "nicht, sonst hätte Michi links von ihr keinen Platz. Also saß Leah in Spalte B auf "
    "einem Fahrrad: B5 oder B7. Michi stand genau zwei Zeilen höher im Studio 1. Von B5 "
    "aus wäre das Zeile 3, die nicht zum Studio 1 gehört. Also saß Leah auf B7, und Michi "
    "stand in Zeile 5 links von ihr auf A5.",
    "Übrig sind nur noch Zeile 3 und Spalte E: Das Öl war auf E3, im Studio 2.",
    "Im Studio 2 war außer dem Öl nur Anna. Also: Anna hat das Öl verschüttet!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
