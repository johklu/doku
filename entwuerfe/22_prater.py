"""Fall 22, Im Prater blüh'n wieder die Bäume: von Hand entworfen (Karte, Aufstellung, Hinweise, Lösungsweg).

Aufruf:  python3 entwuerfe/22_prater.py              (prüfen)
         python3 entwuerfe/22_prater.py --speichern  (einfrieren -> faelle/22_prater.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "22_prater.toml"
f = lade_fall(FALL)
La, Mc, Le, Jo, Ha, Mo, Fl, Se, Ma, Op = range(10)

# Aufstellung: Moro F1, Seli B2, Leah D3, Maxi G4, Marco C5, Johann J6, Oachkatzl A7,
# Hanni I8, Flo H9, Lari E10.
HINWEISE = [
    (H.Und([H.ImBereich(La, "H"), H.AmRand(La)], La),
     "Lari war auf der Jesuitenwiese, am äußeren Rand des Plans, und sonnte sich."),
    (H.Abstand(Mc, Se, "s", -1),
     "Marco war genau eine Spalte rechts von Seli und hatte noch fettige Finger vom Langos."),
    (H.ImBereich(Le, "B"),
     "Leah war am Riesenradplatz und fotografierte das Riesenrad."),
    (H.NebenObjekt(Jo, "Bf"),
     "Johann war direkt neben dem Bierfass und wartete auf die Stelze."),
    (H.AmRand(Ha, False),
     "Hanni war nicht am äußeren Rand des Plans und naschte Zuckerwatte."),
    (H.AufObjekt(Mo, "Au"),
     "Moro saß in einem Autoscooter und rammte alle anderen."),
    (H.Abstand(Fl, Ha, "z", -1),
     "Flo war genau eine Zeile unter Hanni und band sich die Schuhe."),
    (H.AufObjekt(Se, "Fa"),
     "Seli saß auf einem Fahrrad und klingelte die Spaziergänger aus dem Weg."),
    (H.Abstand(Ma, Ha, "s", 2),
     "Maxi war genau zwei Spalten links von Hanni und trug ein Lebkuchenherz um den Hals."),
]

LOESUNGSWEG = [
    "Seli saß auf einem Fahrrad (B2 oder J10), und Marco war eine Spalte weiter rechts. Rechts von "
    "J gibt es keine Spalte, also war Seli auf B2 und Marco in Spalte C.",
    "Lari war am Rand der Jesuitenwiese (E10 oder F10), also in Zeile 10. Moro saß in einem "
    "Autoscooter (F1, G1 oder E2), ohne Selis Zeile 2 also in Zeile 1.",
    "Leah war am Riesenradplatz. Ohne die Zeilen 1 und 2 bleibt dort nur D3. Für Marco bleiben "
    "C5, C6 und C7.",
    "B, C und D gehören Seli, Marco und Leah. Moro und Lari belegen zwei der Spalten E, F und G. "
    "Für Johann, Hanni, Flo, Maxi und das Oachkatzl bleiben A, H, I, J und eine aus E, F, G.",
    "Maxi war zwei Spalten links von Hanni. Hanni war nicht am Rand (also nicht in A oder J), Maxi "
    "nicht in A (C ist vergeben), und von E, F, G ist nur eine frei. Also war Maxi in F und Hanni "
    "in H oder Maxi in G und Hanni in I.",
    "Angenommen, Maxi in F und Hanni in H: Hanni wäre auf H7 (unter H9 liegt Laris Zeile 10) und "
    "Flo in Zeile 8, wo in A, I und J nur I8 frei ist. Johann (neben dem Bierfass: I5 oder J6) wäre "
    "auf J6, Marco auf C5. Für Maxi in F und das Oachkatzl in A blieben die Zeilen 4 und 9, doch "
    "F9 ist ein Baum und A9 liegt im Wasser.",
    "Also war Maxi in G und Hanni in I. Damit war Moro auf F1, Lari auf E10 und Johann auf J6 (I "
    "gehört Hanni). "
    "Für Flo und das Oachkatzl bleiben die Spalten A und H.",
    "Flo war eine Zeile unter Hanni. Mit Flo auf A4, A5, A7, H7 oder H9 wäre Hanni in Zeile 3, 4, "
    "6 oder 8. Ohne die Zeilen 3 und 6 bleibt Hanni auf I4 mit Flo auf A5 oder Hanni auf I8 mit "
    "Flo auf H9.",
    "Mit Flo auf A5 wäre Marco auf C7 (Zeilen 5 und 6 sind belegt), das Oachkatzl auf H9 (H7 liegt "
    "in Marcos Zeile) und Maxi auf G8. Dann wären zwei Personen mit dem Oachkatzl auf der Hauptallee. Also war Hanni auf I8 "
    "und Flo auf H9.",
    "Das Oachkatzl war in Spalte A, ohne Selis Zeile also auf dem Konstantinhügel. Dort braucht es "
    "genau eine weitere Person, und das kann nur Marco auf C5 sein. Maxi war auf G4 (G7 ist ein "
    "Baum) und das Oachkatzl auf A7.",
    "Also: Marco hat das Oachkatzl mit Langos gefüttert!",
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
