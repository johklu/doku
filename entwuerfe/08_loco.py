"""Fall 8, Verrat am Vodka: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/08_loco.py              (prüfen)
         python3 entwuerfe/08_loco.py --speichern  (einfrieren -> faelle/08_loco.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "08_loco.toml"
f = lade_fall(FALL)
Ro, Je, Re, Le, Bi, Ri, Ja, Ot = range(8)

# Aufstellung: Jakob G1, Ottakringer A2, Leah E3, Robert B4, Bianca F5, Rene C6,
# Jessica D7, Richter H8.
HINWEISE = [
    (H.Und([H.NebenObjekt(Ro, "Kü"), H.Oben(Ro, Ri)], Ro),
     "Robert stand direkt neben einem Kühlschrank, weiter oben als Richter."),
    (H.Und([H.ImBereich(Je, "C"), H.NebenObjekt(Je, "Th")], Je),
     "Jessica tanzte im Club, direkt neben einer Theke."),
    (H.Schraeg(Re, Je),
     "Rene und Jessica tanzten schräg nebeneinander."),
    (H.Und([H.AufObjekt(Le, "Bh"), H.NebenAnzahl(Le, "Sh", 3)], Le),
     "Leah saß auf einem Barhocker, direkt neben drei Stehtischen."),
    (H.Und([H.ImBereich(Bi, "C"), H.Abstand(Bi, Re, "z", 1)], Bi),
     "Bianca war im Club, genau eine Zeile über Rene."),
    (H.Und([H.ImBereich(Ri, "A"), H.AufObjekt(Ri, "Te")], Ri),
     "Richter stand im Eingangsbereich auf dem Teppich."),
    (H.AufObjekt(Ja, "Wc"),
     "Jakob saß auf einer Toilette."),
]

LOESUNGSWEG = [
    "Jakob saß auf einer Toilette: G1 oder H1. Richter stand im Eingangsbereich, und der "
    "liegt ganz in Spalte H. Spalte H gehört also Richter, und Jakob saß auf G1.",
    "In Spalte A sind nur A1 und A2 frei, und Zeile 1 gehört Jakob. Auf A2 war also "
    "jemand, und Zeile 2 ist damit vergeben. Leah saß auf einem Barhocker neben drei "
    "Stehtischen: D2 oder E3. Also saß Leah auf E3.",
    "Jessica tanzte im Club neben einer Theke: D7, E7 oder F7. Spalte E gehört Leah, "
    "bleiben D7 und F7. Rene war schräg neben Jessica, im selben Bereich. Dafür kommen "
    "nur C6, E6 und G6 in Frage, und die Spalten E und G sind vergeben. Also stand Rene "
    "auf C6 und Jessica auf D7.",
    "Richter stand im Eingangsbereich auf dem Teppich: H7 oder H8. Zeile 7 gehört "
    "Jessica, also stand Richter auf H8.",
    "Bianca war im Club, eine Zeile über Rene, also in Zeile 5. Die Spalten C, D und E "
    "sind vergeben, und G gehört Jakob. Also stand Bianca auf F5.",
    "Robert stand neben einem Kühlschrank, weiter oben als Richter, also nicht in Zeile 8: "
    "B4, B6, C7 oder G7. Frei ist davon nur noch B4, also stand Robert dort.",
    "Für das Ottakringer bleibt nur A2. Es stand an der Bar, und dort war außer ihm nur "
    "Robert. Also: Robert hat das Ottakringer bestellt!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    loes, _ = pruefe(f, hinweise)
    for l in loes[:3]:
        print("   ", {f.personen[p].name: f.koordinate(z) for p, z in sorted(l.items())})
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
