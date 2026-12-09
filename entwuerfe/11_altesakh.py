"""Fall 11, Leise rieselt der Punsch: von Hand entworfen (Karte, Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/11_altesakh.py              (prüfen)
         python3 entwuerfe/11_altesakh.py --speichern  (einfrieren -> faelle/11_altesakh.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "11_altesakh.toml"
f = lade_fall(FALL)
Je, Ro, Re, Le, Jo, Op = range(6)

# Aufstellung: Jessica D1, Johann A2, Orangenpunsch E3, Rene F4, Leah B5, Robert C6.
HINWEISE = [
    (H.Abstand(Je, Re, "s", 2),
     "Jessica war genau zwei Spalten links von Rene und suchte ein Geschenk."),
    (H.Abstand(Ro, Le, "z", -1),
     "Robert war genau eine Zeile unter Leah und zählte sein Kleingeld."),
    (H.NebenObjekt(Re, "Sh"),
     "Rene war direkt neben dem Stehtisch und wärmte sich die Hände."),
    (H.AufObjekt(Le, "Bh"),
     "Leah saß auf einem Barhocker und bestellte ein Krügerl."),
    (H.NebenAnzahl(Jo, "Ei", 2),
     "Johann war direkt neben zwei Eisstöcken und zielte auf die Daube."),
]

LOESUNGSWEG = [
    "Leah saß auf einem Barhocker: B5 oder B6. Robert war eine Zeile unter Leah, und unter "
    "Zeile 6 gibt es keine mehr. Also war Leah auf B5 und Robert in Zeile 6.",
    "Johann war direkt neben zwei Eisstöcken: B1 oder A2. Spalte B gehört Leah, also war Johann "
    "auf A2.",
    "Rene war direkt neben dem Stehtisch: E3 oder F4. Angenommen, Rene stünde auf E3. Dann wäre "
    "Jessica in Spalte C, und dort ist nur noch C4 frei. Für Robert und den Orangenpunsch blieben "
    "die Spalten D und F, und in Zeile 1 ist davon nur D1 frei, denn F1 ist die Lok. Der "
    "Orangenpunsch stünde dann allein bei den Kunsthandwerkshütten. Das geht nicht, also war Rene "
    "auf F4.",
    "Jessica war damit in Spalte D: D1 oder D3. Mit Jessica auf D3 bräuchte der Orangenpunsch "
    "einen Platz in Zeile 1, doch C1 ist eine Hütte und E1 das Ringelspiel. Also war Jessica auf "
    "D1.",
    "Für den Orangenpunsch bleibt Zeile 3. C3 ist der Christbaum, also stand er auf E3, und "
    "Robert war auf C6.",
    "Bei den Punschhütten war außer dem Orangenpunsch nur Rene. Also: Rene hat den "
    "Orangenpunsch ausgetrunken!",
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
