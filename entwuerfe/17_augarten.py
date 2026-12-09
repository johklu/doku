"""Fall 17, Christmas Party: von Hand entworfen (Aufstellung, Hinweise, Lösungsweg), italienisch.

Aufruf:  python3 entwuerfe/17_augarten.py              (prüfen)
         python3 entwuerfe/17_augarten.py --speichern  (einfrieren -> faelle/17_augarten.raetsel.json)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from werkzeug import H, friere_ein, lade_fall, pruefe  # noqa: E402

FALL = Path(__file__).resolve().parent.parent / "faelle" / "17_augarten.toml"
f = lade_fall(FALL)
Ma, Mo, Mi, Le, Fl, Se, Ha, La, Jo, Pi, Op = range(11)

# Aufstellung: Pier H1, Seli G2, Lari I3, Hanni K4, Maxi B5, Moro F6, Miri C7,
# Joni J8, Leni E9, Omino A10 (Badewanne), Flo D11 (Toilette).
HINWEISE = [
    (H.Und([H.ImBereich(Ma, "A"), H.NebenObjekt(Ma, "Sm")], Ma),
     "Maxi era nella sua stanza, proprio accanto a un pupazzo di neve."),
    (H.NebenObjekt(Mo, "Kü"),
     "Moro era proprio accanto al frigorifero e stappava il prosecco."),
    (H.Abstand(Mi, Ma, "s", -1),
     "Miri era esattamente una colonna a destra di Maxi e cantava Last Christmas."),
    (H.Und([H.ImBereich(Le, "C"), H.NebenObjekt(Le, "Wb")], Le),
     "Leni era nel corridoio, proprio accanto a un albero di Natale."),
    (H.Abstand(Fl, Le, "z", -2),
     "Flo era esattamente due righe sotto Leni e ballava."),
    (H.NebenObjekt(Se, "Pf"),
     "Seli era proprio accanto a una pianta e scattava foto."),
    (H.Abstand(Ha, Pi, "z", -3),
     "Hanni era esattamente tre righe sotto Pier e scartava un regalo."),
    (H.Und([H.ImBereich(La, "B"), H.NebenObjekt(La, "Wb")], La),
     "Lari era nella stanza di Moro, proprio accanto a un albero di Natale."),
    (H.NebenObjekt(Jo, "So"),
     "Joni era proprio accanto al divano e mangiava panettone."),
    (H.Und([H.ImBereich(Pi, "F"), H.AmRand(Pi)], Pi),
     "Pier era sul balcone, sul bordo esterno della mappa."),
]

LOESUNGSWEG = [
    "Pier era sul balcone lungo il bordo esterno: D1 o H1, in ogni caso nella riga 1. "
    "Hanni era tre righe sotto Pier, quindi nella riga 4.",
    "Leni era nel corridoio accanto a un albero di Natale: F8 o E9. Joni era accanto al "
    "divano: H9, I8, J8 o K9. Le righe 8 e 9 appartengono quindi a Leni e Joni. Flo era due "
    "righe sotto Leni, quindi nella riga 10 o 11.",
    "Lari era accanto a un albero di Natale nella stanza di Moro: I1, J2 o I3, senza la riga 1 "
    "quindi J2 o I3. Seli era accanto a una pianta: D1, H1, G2 o B6, senza la riga 1 quindi "
    "G2 o B6. Maxi era accanto a un pupazzo di neve nella propria stanza: C4, B5 o C6, senza la "
    "riga 4 quindi B5 o C6.",
    "Se Seli fosse in B6, per Maxi non resterebbe nulla: B5 è nella colonna B e C6 nella "
    "riga 6. Quindi Seli era in G2, e Lari, senza la riga 2, in I3.",
    "Moro era accanto al frigorifero: F6 o G7. La colonna G è di Seli, quindi Moro era in F6. "
    "Maxi, senza la riga 6, era in B5, e Miri, una colonna più a destra, nella colonna C.",
    "Leni non poteva più stare nella colonna F, quindi era in E9, e Flo, due righe sotto, "
    "nella riga 11: C11 o D11. La colonna C è di Miri, quindi Flo era in D11 e Pier non in "
    "D1 ma in H1. Joni, senza la riga 9 e la colonna I, era in J8.",
    "Restano libere solo le righe 7 e 10 e le colonne A e K. Miri, nella colonna C, era quindi "
    "in C7 o C10, e Hanni, nella riga 4, in A4 o K4. L'omino di neve occupa la riga e la "
    "colonna rimaste: K7 o A10, perché A7 e K10 non sono liberi.",
    "Se l'omino fosse in K7, nel corridoio ci sarebbero anche Leni e Joni. Ma nella stanza "
    "della vittima c'era esattamente un'altra persona. Quindi l'omino era in "
    "A10, Hanni in K4 e Miri in C7.",
    "In bagno, oltre all'omino di neve, c'era solo Flo. Quindi: Flo ha rubato l'omino di neve!",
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
