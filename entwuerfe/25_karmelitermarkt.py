"""Fall 25, Frag nicht, was für ein Saft: von Hand entworfen (Karte aus der Grundriss-Werkstatt).

Aufruf:  python3 entwuerfe/25_karmelitermarkt.py              (prüfen)
         python3 entwuerfe/25_karmelitermarkt.py --speichern  (einfrieren -> faelle/25_karmelitermarkt.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "25_karmelitermarkt.toml"
f = lade_fall(FALL)
Le, Jo, Ug, Ma, M2, Bl, Kae, Bi, Ka, Sp, Op = range(11)

# Aufstellung: Ugi G1, MA 48er C2, Leah H3, Johann F4, Käseverkäufer K5, Kartoffelverkäufer I6,
# MA 48er 2 A7, Blumenverkäuferin B8, Birnenverkäuferin E9, Spinatverkäuferin J10, Orangen D11.
HINWEISE = [
    (H.InLinieMit(Le, "Ti", "s"),
     "Leah war in derselben Spalte wie der Tisch und strich die Einkaufsliste durch."),
    (H.Abstand(Jo, Ug, "s", 1),
     "Johann war genau eine Spalte links von Ugi und hatte schon ganz kalte Finger."),
    (H.Abstand(Ug, Ma, "z", 1),
     "Ugi war genau eine Zeile über dem MA 48er und grüßte die Stammgäste."),
    (H.NebenObjekt(Ma, "Ko"),
     "Der MA 48er war direkt neben dem Kompost und leerte die Biotonne."),
    (H.NebenObjekt(M2, "Wg"),
     "Der MA 48er 2 war direkt neben einem Waggon und kehrte das Laub zusammen."),
    (H.NebenObjekt(Bl, "Ht"),
     "Die Blumenverkäuferin war direkt neben einer Hütte und band einen Adventkranz."),
    (H.Abstand(Kae, Jo, "z", -1),
     "Der Käseverkäufer war genau eine Zeile unter Johann und schnitt ein Stück Bergkäse ab."),
    (H.Und([H.ImBereich(Bi, "V"), H.InLinieMit(Bi, "Wb", "z")], Bi),
     "Die Birnenverkäuferin war im Marktgebiet, in derselben Zeile wie ein Weihnachtsbaum, "
     "und polierte die Birnen."),
    (H.Und([H.ImBereich(Ka, "V"), H.Abstand(Le, Ka, "s", 1)], Ka),
     "Der Kartoffelverkäufer war im Marktgebiet, genau eine Spalte rechts von Leah, und wog "
     "Erdäpfel ab."),
    (H.NebenObjekt(Sp, "Pf"),
     "Die Spinatverkäuferin war direkt neben einer Pflanze und wusch den Blattspinat."),
]

LOESUNGSWEG = [
    "Der MA 48er war direkt neben dem Kompost: B1 oder C2. Ugi war eine Zeile darüber, also war "
    "der MA 48er auf C2 und Ugi in Zeile 1.",
    "Leah war in Spalte H wie der Tisch, der Kartoffelverkäufer also in Spalte I. Dort gehört nur "
    "I6 zum Marktgebiet.",
    "Die Waggons stehen in Spalte A, und \u201edirekt neben\u201c gilt nur im selben Bereich. Also "
    "war der MA 48er 2 in Spalte A.",
    "Neben den Hütten scheiden H4, C7, C9 und D6 wegen Leah, dem MA 48er und dem "
    "Kartoffelverkäufer aus. Die Blumenverkäuferin war also auf E7 oder B8, die "
    "Birnenverkäuferin auf B8, E8 oder E9. Blumen- und Birnenverkäuferin belegen damit die "
    "Spalten B und E.",
    "Neben den Pflanzen liegen nur C8, E8, H10 und J10. Also war die Spinatverkäuferin auf J10.",
    "Johann war eine Spalte links von Ugi. In Zeile 1 sind nur D, F, G und K frei, D1 ist der "
    "Kamin, und die Spalten links von F und K sind vergeben. Also war Ugi auf G1 und Johann in "
    "Spalte F. Für den Käseverkäufer und die Orangen bleiben die Spalten D und K.",
    "Angenommen, die Blumenverkäuferin wäre auf E7. Dann wäre die Birnenverkäuferin auf B8, und "
    "frei wären die Zeilen 3, 4, 5, 9 und 11. Johann mit dem Käseverkäufer direkt darunter und "
    "der MA 48er 2 passen nur in die Zeilen 3 bis 5, Leah und die Orangen bekämen 9 und 11. D9 ist "
    "ein Stand, K9 und K11 sind Bereiche mit nur einem Feld, und auf D11 wären die Orangen mit "
    "Leah und der Spinatverkäuferin im Südteil. Also war die Blumenverkäuferin auf B8 und die "
    "Birnenverkäuferin auf E9.",
    "In Zeile 7 passt nur noch der MA 48er 2 auf A7, denn auf K7 lägen die Orangen allein in der "
    "Weinschenke.",
    "In Zeile 5 ist H5 eine Hütte und D5 ein Stand. Johann auf F5 hätte den Käseverkäufer in "
    "Zeile 6, und auf K5 lägen die Orangen allein. Also war der Käseverkäufer auf K5 und Johann "
    "auf F4.",
    "Die Orangen bleiben in Spalte D. D3 ist ein Kölschstand, also lagen sie auf D11, und Leah "
    "war auf H3.",
    "Im Südteil des Markts war außer den Orangen nur die Spinatverkäuferin. Also: Die "
    "Spinatverkäuferin hat die Orangen!",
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
