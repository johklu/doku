"""Fall 4 – Puder auf der Piste: Hinweise von Johann (inhaltlich unverändert,
nur in die Satzform des Buchs gebracht), Lösungsweg von Hand.

Aufruf:  python3 entwuerfe/04_piste.py              (prüfen)
         python3 entwuerfe/04_piste.py --speichern  (einfrieren -> faelle/04_piste.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "04_piste.toml"
f = lade_fall(FALL)
Ca, Ho, Pe, Le, Jo, Eq, Tr, Ra, Ov = range(9)
VERDAECHTIGE = [p for p in range(len(f.personen)) if p != f.opfer_index]

HINWEISE = [
    # 7. Calzi (Ski-Gott) sitzt im Lift und ist rechts von Ranges
    (H.Und([H.ImBereich(Ca, "D"), H.Links(Ra, Ca, umgekehrt=True)], Ca),
     "Ski-Gott Calzi saß im Lift, weiter rechts als Ranges."),
    # 2. Hosen sitzt rechts von Johann  ("sitzt" = auf einem Sitz oder Stuhl)
    (H.Und([H.AufEinem(Ho, ["Si", "St"]), H.Links(Jo, Ho, umgekehrt=True)], Ho),
     "Hosen saß (auf einem Sitz oder Stuhl) weiter rechts als Johann."),
    # 1. Pete ist in Zeile 8
    (H.InZeile(Pe, 7),
     "Pete befand sich in Zeile 8."),
    # 4. Leah fährt über eine Buckelpiste und befindet sich über Calzi (Ski-Gott)
    (H.Und([H.AufObjekt(Le, "Bk"), H.Oben(Le, Ca)], Le),
     "Leah kämpfte sich gerade über einen Buckel – weiter oben als Ski-Gott Calzi."),
    # 5. Johann ist alleine auf der blauen Piste (als einzige verdächtige Person)
    (H.Und([H.ImBereich(Jo, "A")] + [H.AndererBereich(Jo, q) for q in VERDAECHTIGE if q != Jo],
           Jo),
     "Johann war auf der blauen Piste – als einzige der verdächtigen Personen."),
    # 8. Equi springt grade über eine Schanze
    (H.AufObjekt(Eq, "Sz"),
     "Equi sprang gerade über eine Schanze."),
    # 6. Trilling befindet sich neben einer Kanone
    (H.NebenObjekt(Tr, "Sk"),
     "Trilling stand direkt neben einer Schneekanone."),
    # 3. Ranges ist auf dem Stein
    (H.ImBereich(Ra, "F"),
     "Ranges war auf dem Stein."),
]

LOESUNGSWEG = [
    "Calzi saß im Lift, also in Spalte A oder B – und weiter rechts als Ranges. In Spalte A "
    "kann er deshalb nicht sitzen: Calzi saß in Spalte B, Ranges in Spalte A. Der Stein "
    "liegt in Zeile 1, also war Ranges auf A1.",
    "Johann war auf der blauen Piste, und die beginnt frühestens in Spalte C. Hosen saß "
    "weiter rechts – sitzen kann man nur auf Sitzen und Stühlen. Die Stühle stehen im Lift "
    "(Spalte A und B), die Sitze C8 und C9 liegen in Spalte C. Bleibt nur der Sitz D7: "
    "Hosen saß auf D7, und Johann stand in Spalte C (C2, C3 oder C6).",
    "Pete war in Zeile 8. C8 liegt in Johanns Spalte, A8, B8 und D8 sind blockiert, und "
    "E8 bis H8 gehören zur blauen Piste, auf der außer Johann kein Verdächtiger war. "
    "Bleibt I8.",
    "Equi sprang über eine Schanze: H2, G3 oder E7 – E7 liegt auf der blauen Piste, also "
    "H2 oder G3. Trilling stand neben einer Schneekanone; die Kanonen F1 und C5 stehen auf "
    "der blauen Piste, also kommt nur die Kanone G5 auf der roten Piste infrage: G4, G6 "
    "oder F5. Leah stand auf einem Buckel – die gibt es nur in den Spalten G und H.",
    "Wer kann in Spalte E stehen? Die Spalten A bis D und I sind vergeben, und Equi, "
    "Trilling und Leah passen nicht hinein. Spalte E gehört also der Ovomaltine – und für "
    "Spalte F bleibt nur Trilling: F5.",
    "Calzi saß in Spalte B auf B2, B3 oder B6 (B5 liegt in Trillings Zeile). Leah war auf "
    "einem Buckel weiter oben als Calzi – Buckel gibt es aber erst ab Zeile 3. Also saß "
    "Calzi auf B6, und Leah stand auf H3 oder H4 (H5 ist Trillings Zeile).",
    "Übrig sind die Zeilen 2, 3, 4 und 9 – für Johann (C2 oder C3, C6 ist Calzis Zeile), "
    "Equi (H2 oder G3), Leah (H3 oder H4) und die Ovomaltine in Spalte E. Zeile 9 kann nur "
    "die Ovomaltine füllen: E9. Dann bleibt Zeile 4 für Leah: H4. Spalte H ist damit "
    "belegt, Equi sprang über die Schanze G3 – und Johann stand auf C2.",
    "Die Ovomaltine lag auf der blauen Piste, und dort war außer ihr nur Johann. "
    "Also: Johann hat die Ovomaltine geklaut!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
