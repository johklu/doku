"""Fall 9, Die Leinen sind los: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/09_breibi.py              (prüfen)
         python3 entwuerfe/09_breibi.py --speichern  (einfrieren -> faelle/09_breibi.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "09_breibi.toml"
f = lade_fall(FALL)
Br, St, Ca, Le, Bi, Pe, Me, Jo, Oz = range(9)

# Aufstellung: Biggi D1, Melina G2, Britta E3, Stephan A4, Johann I5, Ozzy C6,
# Leah B7, Carli H8, Peter F9.
HINWEISE = [
    (H.Und([H.ImBereich(Br, "G"), H.InLinieMit(Br, "Fe", "z")], Br),
     "Britta war im Wohnzimmer, in derselben Zeile wie der Fernseher."),
    (H.AufObjekt(St, "Gi"),
     "Stephan spielte auf einer Gitarre."),
    (H.NebenObjekt(Ca, "Wa"),
     "Carli stand direkt neben einem Waschbecken."),
    (H.NebenObjekt(Le, "So"),
     "Leah stand direkt neben einem Sofa."),
    (H.Und([H.AufObjekt(Bi, "St"), H.Links(Bi, Br)], Bi),
     "Biggi saß auf einem Stuhl, weiter links als Britta."),
    (H.Und([H.ImBereich(Pe, "D"), H.NichtAufObjekt(Pe, "Du")], Pe),
     "Peter war im Bad, aber nicht unter der Dusche."),
    (H.AufObjekt(Me, "So"),
     "Melina saß auf einem Sofa."),
    (H.Und([H.ImBereich(Jo, "C"), H.Allein(Jo)], Jo),
     "Johann hatte den Flur für sich allein."),
]

LOESUNGSWEG = [
    "Britta war in der Zeile des Fernsehers, also in Zeile 3. Damit scheidet G3 für "
    "Melina aus und F3 für Leah.",
    "Angenommen, Stephan spielte auf der Gitarre auf B1. Dann wäre Zeile 1 belegt, und "
    "Biggi säße auf E2. Für Leah bliebe nur G4, denn Zeile 2 und Spalte B wären vergeben. "
    "Britta stünde weiter rechts als Biggi, aber nicht in Leahs Spalte, also auf F3. Dann "
    "fände Peter im Bad keinen Platz, denn Spalte E gehörte Biggi und Spalte F Britta. "
    "Also spielte Stephan auf A4.",
    "Melina kann nun nicht mehr in Spalte A sitzen, sie saß auf G2. Für Leah bleiben B7 "
    "und B8, für Biggi C1 und D1.",
    "Ins Schlafzimmer passt laut den Hinweisen niemand. Also war auch Ozzy nicht dort, "
    "denn dann wäre niemand bei ihm gewesen. In den Spalten H und I bleiben damit nur "
    "Flur und Küche. Den Flur hatte Johann für sich allein (H5 oder I5), und in die Küche "
    "passt nur Carli (H8, denn G9 liegt in Melinas Spalte).",
    "Angenommen, Ozzy war in der Küche. Dann müsste Carli auf H8 bei ihm sein, und für "
    "Ozzy bliebe kein Feld: G9 liegt in Melinas Spalte, H6 und H7 in Carlis Spalte und I8 "
    "in Carlis Zeile. Die Spalten H und I teilen sich also Carli und Johann: Carli stand "
    "auf H8 und Johann auf I5.",
    "Zeile 8 gehört Carli, also stand Leah auf B7. Im Bad liegen E7, E8 und F8 in den "
    "Zeilen von Leah und Carli, also war Peter auf F9.",
    "Frei sind noch die Zeilen 1, 3 und 6 und die Spalten C, D und E. Biggi braucht Zeile 1 "
    "und Britta Zeile 3, also war Ozzy in Zeile 6. D6 gehört zu Johanns Flur, und auf E6 "
    "steht ein Waschbecken. Also war Ozzy auf C6. Biggi saß dann auf D1, und Britta stand "
    "weiter rechts auf E3.",
    "Ozzy war in Brittas Arbeitszimmer, und dort war außer ihm nur Leah. "
    "Also: Leah hat Ozzy hereingelassen!",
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
