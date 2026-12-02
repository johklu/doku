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
Le, Mi, St, An, Lo, Je, Oe = range(7)

# Aufstellung: Stefan D1, Anna G2, Öl E3, Leon C4, Michi A5, Jessica F6, Leah B7.
# Auf die Trainerräder B5 und E2 darf nur Leon (nur_fuer in der Fall-Datei).
HINWEISE = [
    (H.Und([H.InZeile(Le, 6), H.AufObjekt(Le, "Fa")], Le),
     "Leah saß in der untersten Zeile auf einem Fahrrad."),
    (H.Und([H.ImBereich(Mi, "A"), H.Links(Mi, Le)], Mi),
     "Michi war im Studio 1, weiter links als Leah."),
    (H.AufObjekt(St, "Du"),
     "Stefan stand unter einer Dusche."),
    (H.Und([H.AufObjekt(An, "Fa"), H.Links(Je, An, umgekehrt=True)], An),
     "Anna saß auf einem Fahrrad, weiter rechts als Jessica."),
    (H.Und([H.ImBereich(Lo, "E"), H.Abstand(Lo, St, "s", 1)], Lo),
     "Leon war in der Lobby, genau eine Spalte links von Stefan."),
    (H.NebenObjekt(Je, "Th"),
     "Jessica stand direkt neben der Theke."),
]

LOESUNGSWEG = [
    "Stefan stand unter einer Dusche, also auf B1 oder D1. Leon war genau eine Spalte "
    "links von ihm in der Lobby. Von B1 aus wäre das Spalte A, dort gibt es aber keine "
    "Lobby. Also stand Stefan auf D1 und Leon auf C4, dem einzigen Lobby-Feld in "
    "Spalte C.",
    "Jessica stand neben der Theke, auf F6 oder G5. Anna saß weiter rechts als Jessica. "
    "Rechts von G5 ist kein Platz mehr, also stand Jessica auf F6, und Anna saß in "
    "Spalte G auf einem Fahrrad: G2 oder G3 (G1 liegt in Stefans Zeile).",
    "Leah saß in der untersten Zeile auf einem Fahrrad: A7 oder B7 (C7 und D7 sind die "
    "Spalten von Leon und Stefan). Michi war weiter links als Leah, also saß Leah auf B7. "
    "Michi stand im Studio 1 in Spalte A: A5 oder A6. Zeile 6 gehört Jessica, also stand "
    "Michi auf A5.",
    "Übrig sind die Zeilen 2 und 3 und die Spalten E und G. Anna saß in Spalte G, das Öl "
    "war also in Spalte E: auf E2 oder E3. E2 ist ein Trainerrad, darauf darf nur Leon. "
    "Also war das Öl auf E3, und Anna saß auf G2.",
    "Im Studio 2 war außer dem Öl nur Anna. Also: Anna hat das Öl verschüttet!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
