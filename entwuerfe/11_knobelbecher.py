"""Fall 11, Ich trink Ouzo und was trinkst du so?: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/11_knobelbecher.py              (prüfen)
         python3 entwuerfe/11_knobelbecher.py --speichern  (einfrieren -> faelle/11_knobelbecher.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "11_knobelbecher.toml"
f = lade_fall(FALL)
Us, Go, Pe, Is, Jo, Jh, Le, Eq, Ou = range(9)

# Aufstellung: Uschi C1, Pete I2, Joni A3, Göpfert F4, Leah D5, Ouzo B6,
# Isis H7, Johann E8, Equi G9.
HINWEISE = [
    (H.Oben(Us, Pe),
     "Uschi stand weiter oben als Pete."),
    (H.Und([H.ImBereich(Go, "C"), H.NichtAufObjekt(Go, "Ba"), H.NichtAufObjekt(Go, "St"),
            H.NichtAufObjekt(Go, "Bh")], Go),
     "Göpfert tanzte im Hauptraum und saß weder auf einer Bank noch auf einem Stuhl oder "
     "Barhocker."),
    (H.AufObjekt(Pe, "Ba"),
     "Pete saß auf einer Bank."),
    (H.Und([H.NebenObjekt(Is, "Ti"), H.NebenObjekt(Is, "Sh")], Is),
     "Isis saß direkt neben einem Tisch und direkt neben einem Stehtisch."),
    (H.Und([H.AmRand(Jo), H.Oben(Jo, Go)], Jo),
     "Joni stand am äußeren Rand des Plans, weiter oben als Göpfert."),
    (H.NebenObjekt(Jh, "Sa"),
     "Johann befand sich direkt neben dem Spielautomaten."),
    (H.Und([H.AufObjekt(Le, "Bh"), H.NebenObjekt(Le, "Th")], Le),
     "Leah saß auf einem Barhocker direkt neben der Theke."),
    (H.Und([H.ImBereich(Eq, "D"), H.Links(Jh, Eq, umgekehrt=True)], Eq),
     "Equi war im Nebenbereich, weiter rechts als Johann."),
]

LOESUNGSWEG = [
    "Johann befand sich direkt neben dem Spielautomaten, also auf E8 oder F9. Equi war im "
    "Nebenbereich und weiter rechts als Johann. Wäre Johann auf F9, bliebe für Equi nur G9, "
    "in derselben Zeile. Also war Johann auf E8, und Equi war auf F9 oder G9.",
    "Neben einem Tisch und einem Stehtisch zugleich liegen nur H7 und I7. Isis saß also in "
    "Zeile 7. Die Barhocker direkt neben der Theke stehen auf E2, E3, E4, C5 und D5. Spalte E "
    "gehört Johann, also saß Leah auf C5 oder D5, in Zeile 5.",
    "Göpfert tanzte auf einem freien Feld im Hauptraum. Ohne die Zeilen 5 und 7 bleiben F3, "
    "G3, F4 und F6. Göpfert und Equi teilen sich also die Spalten F und G.",
    "Pete saß auf einer Bank. Ohne die Spalten F und G und ohne Zeile 5 bleiben H1, I1, I2 "
    "und B4.",
    "Angenommen, Pete saß auf B4. Dann wären an der Theke (Leah, Pete), im Hauptraum "
    "(Göpfert, Isis) und im Nebenbereich (Johann, Equi) je zwei Personen. Der Ouzo müsste "
    "also auf den Treppen liegen, mit genau einer Person dazu. Die Treppen bestehen aber nur "
    "aus Spalte A und dem Feld B6, und Spalte B gehörte Pete. Für beide wäre dort kein Platz. "
    "Also saß Pete nicht auf B4.",
    "Uschi stand weiter oben als Pete, also saß Pete nicht in Zeile 1, sondern auf I2. Damit "
    "saß Isis auf H7, und Uschi stand in Zeile 1, auf A1 oder C1.",
    "Joni stand weiter oben als Göpfert. Tanzte Göpfert in Zeile 3, bliebe für Joni nur "
    "Zeile 1 oder 2, und die sind vergeben. Also tanzte Göpfert auf F4 oder F6, und Equi war "
    "auf G9.",
    "Joni stand weiter oben als Göpfert, also in Zeile 3 oder 4, denn die Zeilen 1, 2 und 5 "
    "sind vergeben. Am äußeren Rand sind dort nur A3 und A4 frei, denn I3 liegt in Petes "
    "Spalte. Spalte A gehört also Joni. Uschi stand damit auf C1, und Leah saß auf D5.",
    "Für den Ouzo bleibt nur Spalte B, und dort nur B4 oder B6. B4 liegt an der Theke, wo schon "
    "Uschi und Leah waren. Also lag der Ouzo auf B6. Damit tanzte Göpfert auf F4, und Joni "
    "stand auf A3.",
    "Auf den Treppen war außer dem Ouzo nur Joni. "
    "Also: Joni hat den Ouzo fallen gelassen!",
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
