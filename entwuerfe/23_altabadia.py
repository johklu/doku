"""Fall 23, Schabernack im Skigebiet: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/23_altabadia.py              (prüfen)
         python3 entwuerfe/23_altabadia.py --speichern  (einfrieren -> faelle/23_altabadia.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "23_altabadia.toml"
f = lade_fall(FALL)
Ru, Da, Mo, Ju, Br, Le, Ca, Ra, Or = range(9)

# Aufstellung: Jule F1, Carli C2, Oregano E3, Britta B4, Rüdiger D5, Moritz A6,
# Leah I7, Ralf H8, Daniela G9.
HINWEISE = [
    (H.Und([H.NebenObjekt(Ru, "Sm"), H.Oben(Ru, Mo)], Ru),
     "Rüdiger stand direkt neben einem Schneemann, weiter oben als Moritz."),
    (H.Schraeg(Da, Ra),
     "Daniela und Ralf befanden sich schräg nebeneinander."),
    (H.Und([H.ImBereich(Mo, "F"), H.Allein(Mo)], Mo),
     "Moritz war als Einziger im unpräparierten Bereich unterwegs."),
    (H.AufObjekt(Ju, "Ba"),
     "Jule saß auf einer Bank."),
    (H.NebenObjekt(Br, "Sk"),
     "Britta stand direkt neben einer Schneekanone."),
    (H.Und([H.ImBereich(Le, "D"), H.AmRand(Le)], Le),
     "Leah saß im Lift, am äußeren Rand des Plans."),
    (H.Und([H.ImBereich(Ca, "E"), H.NichtAufObjekt(Ca, "Ba")], Ca),
     "Carli war in der La Brancia, saß aber nicht auf einer Bank."),
    (H.AufObjekt(Ra, "Sz"),
     "Ralf stand auf einer Schanze."),
]

LOESUNGSWEG = [
    "Ralf stand auf einer Schanze, also auf A6 oder H8. A6 liegt im unpräparierten "
    "Bereich und dort war nur Moritz unterwegs. Also stand Ralf auf H8.",
    "Leah saß auf I7 oder I8. I8 liegt in Ralfs Zeile, also saß sie auf I7. Daniela stand "
    "schräg neben Ralf auf der Blauen Piste Nr. 15, auf G7 oder G9. Zeile 7 gehört Leah, also "
    "stand Daniela auf G9.",
    "Spalte A gehört ganz zum unpräparierten Bereich. Dessen übrige Felder liegen in den "
    "Zeilen 8 und 9 oder in den Spalten H und I, sind also nicht mehr frei. Moritz stand "
    "also in Spalte A, auf A5 oder A6 und sonst war dort nichts, auch nicht der Oregano.",
    "Die Zeilen 1 und 2 gehören ganz zur La Brancia. Dort waren Jule und Carli und bei zwei "
    "Personen kann der Oregano nicht liegen. Jule saß also auf F1, D2 oder F2. Carli stand "
    "auf D1 oder C2, denn die Spalten G, H und I sind vergeben.",
    "Britta stand auf C3 oder B4, denn D8 und H9 liegen in Ralfs Zeile und Spalte. Rüdiger "
    "stand auf D4, E3 oder D5. E6 ist zu tief, weil Moritz höchstens in Zeile 6 stand.",
    "Auf der Blauen Piste Nr. 15 waren schon Ralf und Daniela. Der Oregano lag also auf der Blauen "
    "Piste Nr. 14 bei Britta oder im Lift bei Leah.",
    "Angenommen, Moritz stand auf A5. Dann stand Rüdiger weiter oben auf D4 oder E3, also "
    "mit Britta auf der Blauen Piste Nr. 14 und der Oregano passte dort nicht mehr hin. Zeile 6 "
    "bliebe leer: Auf die Blaue Piste Nr. 15 passt nur Rüdiger und G6, H6 und I6 liegen in den "
    "Spalten von Daniela, Ralf und Leah. Also stand Moritz auf A6.",
    "In Spalte E ist nur noch E3 frei, für Rüdiger oder den Oregano. Angenommen, Rüdiger "
    "stand dort. Dann müsste der Oregano zu Leah in den Lift, auf F4 oder F5. Spalte F wäre "
    "belegt, Jule müsste auf D2 sitzen und für Carli bliebe kein Feld. Also lag der "
    "Oregano auf E3.",
    "Rüdiger durfte nicht auch noch auf die Blaue Piste Nr. 14, also stand er auf D5. Britta stand "
    "auf B4, denn Zeile 3 ist belegt. Carli stand auf C2 und Jule saß auf F1.",
    "Auf der Blauen Piste Nr. 14 war außer dem Oregano nur Britta. "
    "Also: Britta hat die Piste mit Oregano beschneit!",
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
