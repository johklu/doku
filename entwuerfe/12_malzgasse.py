"""Fall 12, Auszug aus der Malzgasse: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/12_malzgasse.py              (prüfen)
         python3 entwuerfe/12_malzgasse.py --speichern  (einfrieren -> faelle/12_malzgasse.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "12_malzgasse.toml"
f = lade_fall(FALL)
Le, Jh, St, Br, Ca, Bu, Or = range(7)

# Aufstellung: Leah F1, Stephan A2, Bruno G3, Britta B4, Johann C5, Carli E6, Ordner D7.
HINWEISE = [
    (H.AufObjekt(Le, "Be"),
     "Leah lag erschöpft auf ihrem Bett."),
    (H.ImBereich(Jh, "B"),
     "Johann turnte in der Küche herum."),
    (H.NebenObjekt(St, "Sd"),
     "Stephan packte direkt neben dem Schreibtisch Bücher ein."),
    (H.AufObjekt(Br, "St"),
     "Britta machte eine Pause und saß auf einem Stuhl."),
    (H.NebenObjekt(Ca, "Uk"),
     "Carli stand direkt neben einem Umzugskarton."),
    (H.Und([H.ImBereich(Bu, "E"), H.Oben(Bu, Jh)], Bu),
     "Bruno besichtigte den Gang und stand weiter oben als Johann."),
]

LOESUNGSWEG = [
    "Leah lag auf ihrem Bett, also auf E1 oder F1. Zeile 1 gehört damit Leah.",
    "Direkt neben dem Schreibtisch liegen nur B1 und A2. Zeile 1 ist vergeben, also war "
    "Stephan auf A2.",
    "Britta saß auf einem Stuhl. Stühle stehen nur auf A2 und B4, und A2 ist besetzt. "
    "Also saß Britta auf B4.",
    "Johann turnte in der Küche herum, also auf B5, C5 oder B6. Spalte B gehört Britta, "
    "also war Johann auf C5.",
    "Bruno stand im Gang, weiter oben als Johann, also auf G1, G2 oder G3. Die Zeilen 1 "
    "und 2 sind vergeben, also stand Bruno auf G3.",
    "Frei sind jetzt nur noch die Zeilen 6 und 7 und die Spalten D, E und F. Carli stand "
    "direkt neben einem Umzugskarton. Dort geht das nur auf E6 oder F7.",
    "Leah und Carli kommen beide nur für die Spalten E und F in Frage und teilen sich "
    "diese damit. Für den Ordner bleibt also nur Spalte D, und in den Zeilen 6 und 7 ist "
    "dort nur D7 frei, die Dusche. Damit stand Carli in Zeile 6, also auf E6, und Leah "
    "lag auf F1.",
    "Der Ordner lag in der Dusche, und im Bad war außer ihm nur Carli. "
    "Also: Carli hat den Ordner verschlampt!",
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
