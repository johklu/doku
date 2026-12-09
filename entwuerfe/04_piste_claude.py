"""Fall 10 – Puder auf der Piste: Claudes schwere Fassung (nicht im Buch).

Aufruf:  python3 entwuerfe/04_piste_claude.py          (prüfen)
         python3 entwuerfe/04_piste_claude.py --speichern   (einfrieren -> faelle/10_piste.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, finde_loesungen, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "10_piste.toml"
f = lade_fall(FALL)
Ca, Ho, Pe, Le, Jo, Eq, Tr, Ra, Ov = range(9)

HINWEISE = [
    (H.Und([H.AufObjekt(Ca, "St"), H.AmRand(Ca)]),
     "Calzi saß auf einem Stuhl, ganz außen am Rand des Plans."),
    (H.Und([H.AufObjekt(Ho, "Si")]),
     "Hosen saß auf einem Sitz."),
    (H.Und([H.Oben(Jo, Pe), H.InLinieMit(Pe, "Bk", "s")], Pe),
     "Pete stand weiter unten als Johann – in einer Spalte, in der es auch Buckel gab."),
    (H.Und([H.AufObjekt(Le, "Ts")]),
     "Leah stand im Tiefschnee."),
    (H.Und([H.NebenAnzahl(Jo, "Sn", 3), H.Abstand(Jo, Ca, "z", 2)]),
     "Johann hatte genau dreimal Schnee direkt neben sich, und Calzi saß genau zwei "
     "Zeilen tiefer als er."),
    (H.Und([H.NebenAnzahl(Eq, "Sn", 2), H.Oben(Tr, Eq)], Eq),
     "Equi hatte genau zweimal Schnee direkt neben sich und stand weiter unten als "
     "Trilling."),
    (H.Und([H.NebenObjekt(Tr, "Fs"), H.Abstand(Tr, Pe, "z", 3)]),
     "Trilling stand direkt neben einem Felsen; Pete war genau drei Zeilen tiefer."),
    (H.Und([H.InLinieMit(Ra, "Sm", "z"), H.Links(Ra, Eq)]),
     "Ranges war in derselben Zeile wie ein Schneemann – und weiter links als Equi."),
    (H.Und([H.AmRand(Ov), H.NichtNebenObjekt(Ov, "Bk")]),
     "Die Ovomaltine lag am äußeren Rand des Plans, aber nicht neben einem Buckel."),
]

LOESUNGSWEG = [
    "Ein Stuhl ganz am Rand – das gibt es nur im Lift in Spalte A: Calzi saß auf A2, A3, "
    "A5 oder A6. Johann war genau zwei Zeilen höher und hatte genau dreimal Schnee neben "
    "sich (nur gleicher Bereich zählt). In Zeile 1 gibt es kein solches Feld, in Zeile 3 "
    "nur D3, in Zeile 4 nur D4. Also: Calzi auf A5 und Johann auf D3 – oder Calzi auf A6 "
    "und Johann auf D4. Spalte A gehört Calzi, Spalte D Johann.",
    "Tiefschnee gibt es nur in Spalte I: Leah stand dort. Wer könnte noch in Zeile 2 "
    "stehen? Calzi, Johann und Hosen nicht; Trilling steht neben einem Felsen, frühestens "
    "in Zeile 3 – also stehen Equi (tiefer als Trilling) und Pete (drei Zeilen tiefer) "
    "noch weiter unten. Ranges braucht eine Zeile mit Schneemann (1 oder 9). Die "
    "Ovomaltine könnte in Zeile 2 nur am Rand liegen, also auf A2 oder I2 – das sind "
    "Calzis und Leahs Spalten. Zeile 2 bleibt also für Leah: I2.",
    "Hosen saß auf einem Sitz: D7, C8 oder C9. Spalte D gehört Johann – Hosen saß in "
    "Spalte C.",
    "Die Ovomaltine lag am Rand. Die Randspalten A und I sind vergeben, also lag sie in "
    "Zeile 1 oder 9 – genau wie Ranges (Schneemänner gibt es nur in Zeile 1 und 9). Die "
    "beiden teilen sich also die Zeilen 1 und 9, für alle anderen sind sie tabu. Damit "
    "sitzt Hosen auf C8.",
    "Trilling stand neben einem Felsen, Pete genau drei Zeilen tiefer in einer Spalte mit "
    "Buckeln (G oder H). Am Felsen I6 kämen I5, I7 und H6 infrage – Spalte I gehört aber "
    "Leah, und von H6 aus müsste Pete in Zeile 9 stehen. Bleiben die Felder am Felsen F4: "
    "F3, G4 und F5. F5 geht nicht: Pete müsste in Zeile 8 – dort sitzt Hosen. "
    "F3 geht auch nicht: Dann wäre Zeile 3 belegt, Johann müsste auf D4 und Calzi auf A6 "
    "– aber Pete stünde ebenfalls in Zeile 6. Also: Trilling auf G4 und Pete auf H7 (G7 "
    "ist Trillings Spalte). Zeile 4 ist damit belegt: Johann auf D3, Calzi auf A5.",
    "Für Equi bleibt Zeile 6 – mit genau zweimal Schnee daneben: E6 oder F6. Frei sind "
    "nur noch die Spalten B, E und F für Equi, Ranges und die Ovomaltine. Stünde Equi auf "
    "E6 (blaue Piste), müsste Ranges links davon auf B1 sitzen und die Ovomaltine auf F9 "
    "liegen – ebenfalls blaue Piste. Dann wären Johann und Equi beide bei der Ovomaltine, "
    "es gäbe keinen eindeutigen Übeltäter. Also steht Equi auf F6.",
    "Ranges und die Ovomaltine teilen sich die Spalten B und E sowie die Zeilen 1 und 9. "
    "B9 ist der Kamin – also liegt eine der beiden auf B1, die andere auf E9. Läge die "
    "Ovomaltine auf B1, wäre sie allein auf dem Stein, ohne Übeltäter. Also sitzt Ranges "
    "auf B1, und die Ovomaltine lag auf E9.",
    "Die Ovomaltine lag auf der blauen Piste, und dort war sonst nur Johann. "
    "Also: Johann hat die Ovomaltine geklaut!",
]

if __name__ == "__main__":
    hinweise = [h for h, _ in HINWEISE]
    for h, t in HINWEISE:
        print(" -", t)
    pruefe(f, hinweise)
    if "--speichern" in sys.argv:   # überschreibt das Archiv von Fall 4!
        print("Gespeichert:", friere_ein(FALL, f, hinweise, [t for _, t in HINWEISE], LOESUNGSWEG))
