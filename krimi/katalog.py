"""Katalog aller Gegenstände, die auf einem Plan stehen können.

Jeder Gegenstand hat
  * ein Kürzel (zwei Zeichen), mit dem er im Fall-File im Objekt-Raster steht,
  * die deutschen Formen, die die Hinweistexte brauchen,
  * die Angabe, ob eine Person auf dem Feld stehen/sitzen kann (besetzbar),
  * ein kleines SVG-Icon (viewBox 0 0 100 100, Strichfarbe = currentColor).

Neue Gegenstände für neue Schauplätze einfach unten in KATALOG ergänzen.
"""

from __future__ import annotations

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Objekt:
    kuerzel: str
    name: str                 # "Sitz"
    besetzbar: bool
    dat_unbest: str           # "einem Sitz"   (für "neben einem Sitz")
    dat_best: str             # "dem Sitz"     (wenn es nur einen davon gibt)
    auf_unbest: str | None    # "saß auf einem Sitz"  (nur besetzbare)
    auf_best: str | None      # "saß auf dem Sitz"
    niemand: str | None       # "Kein Sitz war besetzt."
    icon: str
    icon2: str | None = None  # breites Icon (200x100) -> darf 2 Felder groß sein


def _o(kuerzel, name, besetzbar, dat_unbest, dat_best, auf_unbest=None,
       auf_best=None, niemand=None, icon=""):
    return Objekt(kuerzel, name, besetzbar, dat_unbest, dat_best, auf_unbest,
                  auf_best, niemand, icon)


# --- Icons -----------------------------------------------------------------
# Besetzbare Gegenstände: Umriss + helle Füllung.  Blockierende: kräftiger.

_SITZ = """
<path class="f" style="fill:#d9604c" d="M31 16h38a7 7 0 0 1 7 7v31H24V23a7 7 0 0 1 7-7z"/>
<path class="f" style="fill:#d9604c" d="M16 54h68v11a5 5 0 0 1-5 5H21a5 5 0 0 1-5-5z"/>
<path d="M28 70v16M72 70v16"/>"""

_SESSEL = """
<path class="f" style="fill:#b8743a" d="M27 18h46a7 7 0 0 1 7 7v27H20V25a7 7 0 0 1 7-7z"/>
<rect class="f" style="fill:#b8743a" x="9" y="42" width="18" height="34" rx="7"/>
<rect class="f" style="fill:#b8743a" x="73" y="42" width="18" height="34" rx="7"/>
<rect class="f" style="fill:#b8743a" x="27" y="54" width="46" height="22" rx="4"/>
<path d="M18 76v10M82 76v10"/>"""

_BANK = """
<rect class="f" style="fill:#b07a45" x="6" y="40" width="88" height="13" rx="3"/>
<rect class="f" style="fill:#b07a45" x="6" y="22" width="88" height="10" rx="3"/>
<path d="M14 32v8M86 32v8M18 53v28M82 53v28M12 81h12M76 81h12"/>"""

_DUSCHE = """
<path d="M20 90V24a12 12 0 0 1 12-12h16a12 12 0 0 1 12 12v8"/>
<path class="f" style="fill:#aebccb" d="M44 32h32l-5 9H49z"/>
<path style="stroke:#3d8fd1" d="M51 50l-3 9M60 50v9M69 50l3 9M47 66l-3 9M60 66v9M73 66l3 9"/>"""

_BALL = """
<circle class="f" cx="50" cy="50" r="34"/>
<path class="k" d="M50 37l12.4 9-4.7 14.6H42.3L37.6 46z"/>
<path d="M50 37V16M62.4 46l19.5-6.3M57.7 60.6l12 16.6M42.3 60.6l-12 16.6M37.6 46l-19.5-6.3"/>"""

_TISCH = """
<rect class="k" style="fill:#7a4f2a" x="8" y="32" width="84" height="12" rx="3"/>
<path d="M18 44v42M82 44v42M30 44l-6 20M70 44l6 20"/>"""

_PFLANZE = """
<path class="k" style="fill:#c0673a" d="M33 64h34l-6 24H39z"/>
<path d="M50 64V30"/>
<path class="k" style="fill:#4f8a3a" d="M50 50C37 49 27 39 24 24c15 2 24 12 26 26z"/>
<path class="k" style="fill:#4f8a3a" d="M50 42c13-1 23-11 26-26-15 2-24 12-26 26z"/>
<path class="k" style="fill:#4f8a3a" d="M50 60c-10 0-18-5-22-13 11-1 19 5 22 13z"/>"""

_BUFFET = """
<path class="k" style="fill:#b8bec4" d="M20 66a30 30 0 0 1 60 0z"/>
<circle class="k" style="fill:#b8bec4" cx="50" cy="31" r="5"/>
<path d="M10 66h80M16 76h68"/>"""

_SPIND = """
<rect class="k" style="fill:#5d7a99" x="27" y="8" width="46" height="84" rx="3"/>
<path class="w" d="M36 20h28M36 27h28M36 34h28M63 52v12"/>"""

_TOR = """
<path d="M10 84V20h80v64" stroke-width="7"/>
<path class="n" d="M10 20l12 12h56l12-12M22 32v52M78 32v52M36 32v52M50 32v52M64 32v52M22 47h56M22 62h56M22 77h56"/>"""

_KAMERA = """
<rect class="k" x="14" y="26" width="48" height="30" rx="4"/>
<path class="k" d="M62 33l22-9v34l-22-9z"/>
<rect class="k" x="20" y="15" width="16" height="11" rx="2"/>
<path d="M38 56L22 90M38 56v34M38 56l16 34"/>"""

_KOELSCH = """
<path class="k" d="M10 34L20 12h60l10 22z"/>
<path class="w" d="M30 13l-4 20M50 13v20M70 13l4 20"/>
<path d="M10 34c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0"/>
<rect class="k" style="fill:#c0392b" x="14" y="58" width="72" height="30" rx="2"/>
<path d="M22 41v17M78 41v17"/>
<path class="f" style="fill:#f2c14e" d="M44 36h12v20H44z"/>"""

_STAND = """
<rect class="f" style="fill:#d9c3a0" x="14" y="58" width="72" height="30" rx="2"/>
<path class="f" style="fill:#e8473a" d="M10.0 34L20 12H30L23.3 34Z"/>
<path class="f" style="fill:#f39a2b" d="M23.3 34L30 12H40L36.7 34Z"/>
<path class="f" style="fill:#f2c14e" d="M36.7 34L40 12H50L50.0 34Z"/>
<path class="f" style="fill:#5fae5a" d="M50.0 34L50 12H60L63.3 34Z"/>
<path class="f" style="fill:#3b7dd8" d="M63.3 34L60 12H70L76.7 34Z"/>
<path class="f" style="fill:#8a55c9" d="M76.7 34L70 12H80L90.0 34Z"/>
<path d="M10 34L20 12h60l10 22z"/>
<path d="M10 34c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0c0 7 10 7 10 0"/>
<path d="M22 41v17M78 41v17M14 70h72"/>"""

_STUHL = """
<rect class="f" style="fill:#c99a62" x="26" y="10" width="13" height="50" rx="3"/>
<rect class="f" style="fill:#c99a62" x="26" y="50" width="50" height="11" rx="3"/>
<path d="M31 61v28M71 61v28"/>"""

_SOFA = """
<rect class="f" style="fill:#7a9cc6" x="12" y="24" width="76" height="30" rx="7"/>
<rect class="f" style="fill:#7a9cc6" x="4" y="42" width="17" height="32" rx="7"/>
<rect class="f" style="fill:#7a9cc6" x="79" y="42" width="17" height="32" rx="7"/>
<rect class="f" style="fill:#7a9cc6" x="21" y="54" width="29" height="20" rx="3"/>
<rect class="f" style="fill:#7a9cc6" x="50" y="54" width="29" height="20" rx="3"/>
<path d="M14 74v12M86 74v12"/>"""

_BETT = """
<rect class="f" style="fill:#a9c6e8" x="18" y="6" width="64" height="88" rx="6"/>
<rect class="f" x="28" y="13" width="44" height="17" rx="6"/>
<path d="M18 40h64M18 50h64"/>"""

_TEPPICH = """
<rect class="f" style="fill:#c4553f" x="12" y="20" width="76" height="60" rx="2"/>
<rect x="22" y="30" width="56" height="40" rx="2"/>
<path d="M4 28h8M4 40h8M4 52h8M4 64h8M4 76h0M88 28h8M88 40h8M88 52h8M88 64h8"/>
<path d="M50 38l10 12-10 12-10-12z"/>"""

_BADEWANNE = """
<path class="f" d="M6 44h88v10a26 26 0 0 1-26 26H32A26 26 0 0 1 6 54z"/>
<path d="M82 44V22a8 8 0 0 0-16 0"/>
<path d="M24 80l-5 10M76 80l5 10"/>"""

_SCHRANK = """
<rect class="k" style="fill:#7a4f2a" x="16" y="6" width="68" height="84" rx="3"/>
<path class="w" d="M50 6v84"/>
<path class="w" d="M43 44v10M57 44v10"/>
<path d="M22 90v6M78 90v6"/>"""

_KAMIN = """
<rect class="k" style="fill:#a5442f" x="12" y="18" width="76" height="72"/>
<rect class="k" style="fill:#6d4c3d" x="4" y="10" width="92" height="10" rx="2"/>
<path class="k" style="fill:#2b211c" d="M28 90V58a22 22 0 0 1 44 0v32z"/>
<path style="fill:#e2381b;stroke:none" d="M50 88c-13 0-18-10-12-20 2 6 7 6 7 1 0-8 5-13 10-17 0 8 10 13 10 23 0 8-7 13-15 13z"/>
<path style="fill:#f7931e;stroke:none" d="M50 88c-8 0-11-6-7-12 2 3 5 3 5 0 0-5 3-8 6-10 0 5 6 8 6 14 0 5-4 8-10 8z"/>
<path style="fill:#ffd23f;stroke:none" d="M50 88c-4 0-6-3-4-7 1 2 3 2 3 0 0-3 2-5 4-6 0 3 3 5 3 8 0 3-2 5-6 5z"/>"""

_WEIHNACHTSBAUM = """
<path class="k" style="fill:#2f7d3a" d="M50 6L26 38h11L19 62h15L11 86h78L66 62h15L63 38h11z"/>
<rect class="k" style="fill:#7a4a24" x="43" y="86" width="14" height="10"/>
<circle style="fill:#d62828;stroke:none" cx="42" cy="50" r="4.5"/><circle style="fill:#f2c14e;stroke:none" cx="60" cy="70" r="4.5"/>
<circle style="fill:#f2c14e;stroke:none" cx="36" cy="76" r="4.5"/><circle style="fill:#d62828;stroke:none" cx="56" cy="32" r="4.5"/>
<path style="fill:#f2c14e" d="M50 0l3 6h-6z"/>"""

_HERD = """
<rect class="k" x="10" y="10" width="80" height="80" rx="4"/>
<circle class="w" cx="32" cy="32" r="11"/><circle class="w" cx="68" cy="32" r="11"/>
<circle class="w" cx="32" cy="68" r="11"/><circle class="w" cx="68" cy="68" r="11"/>"""

_FERNSEHER = """
<rect class="k" x="6" y="14" width="88" height="58" rx="4"/>
<rect class="f" style="fill:#9fd3f0" x="14" y="22" width="72" height="42" rx="2"/>
<path d="M50 72v12M30 88h40"/>"""

_KUEHLSCHRANK = """
<rect class="k" style="fill:#6f8fa8" x="24" y="4" width="52" height="90" rx="5"/>
<path class="w" d="M24 36h52M64 14v14M64 46v18"/>"""

_SCHREIBTISCH = """
<rect class="k" style="fill:#7a4f2a" x="4" y="40" width="92" height="9" rx="2"/>
<rect class="k" style="fill:#7a4f2a" x="58" y="49" width="32" height="40"/>
<path class="w" d="M63 62h22M63 76h22"/>
<path d="M12 49v40M22 40V24l14-8M36 16l6 6"/>"""

_WASCHBECKEN = """
<path class="k" style="fill:#9fb7c6" d="M10 40h80c0 22-18 34-40 34S10 62 10 40z"/>
<path d="M50 40V22h16v8"/>
<rect class="k" style="fill:#9fb7c6" x="43" y="74" width="14" height="20"/>"""

_REGAL = """
<path style="stroke:#7a4f2a" d="M14 4v92M86 4v92M14 30h72M14 56h72M14 82h72"/>
<rect class="k" style="fill:#c0392b" x="20" y="10" width="8" height="20"/><rect class="k" style="fill:#2e6fb7" x="30" y="14" width="7" height="16"/>
<rect class="k" style="fill:#4f8a3a" x="40" y="8" width="9" height="22"/><rect class="k" style="fill:#f2c14e" x="56" y="38" width="8" height="18"/>
<rect class="k" style="fill:#8e44ad" x="66" y="40" width="9" height="16"/><rect class="k" style="fill:#d9804c" x="22" y="64" width="18" height="18"/>
<rect class="k" style="fill:#2e6fb7" x="64" y="62" width="8" height="20"/>"""

_INKUBATOR = """
<rect class="k" style="fill:#8aa7b8" x="8" y="14" width="84" height="70" rx="6"/>
<rect class="w" x="18" y="24" width="46" height="50" rx="3"/>
<circle class="w" cx="78" cy="34" r="6"/>
<path class="w" d="M72 54h12M72 64h12"/>
<path d="M18 84v10M82 84v10"/>"""

_MIKROSKOP = """
<rect class="k" x="18" y="84" width="60" height="10" rx="2"/>
<path d="M68 84V58a26 26 0 0 0-24-26"/>
<path class="k" d="M30 8l12-5 16 40-12 5z"/>
<path d="M26 66h40M46 48l2 16"/>
<rect class="k" x="26" y="2" width="14" height="7" rx="2"/>"""

_THEKE = """
<rect class="k" style="fill:#7a4f2a" x="2" y="34" width="96" height="9" rx="2"/>
<rect class="k" style="fill:#b07a45" x="8" y="43" width="84" height="49"/>
<path class="w" d="M30 52v30M50 52v30M70 52v30"/>
<path class="f" style="fill:#f2c14e" d="M70 14h12l-2 20h-8z"/>"""

_STEHTISCH = """
<path class="k" style="fill:#7a4f2a" d="M16 29v5.5c0 6 68 6 68 0V29z"/>
<ellipse class="f" style="fill:#c48a52;fill-opacity:1" cx="50" cy="29" rx="34" ry="8"/>
<rect class="k" style="fill:#5b6670" x="46" y="40" width="8" height="42"/>
<ellipse class="k" style="fill:#5b6670" cx="50" cy="86" rx="21" ry="5.5"/>
<path class="f" style="fill:#f2c14e;fill-opacity:1" d="M58 8h12l-2 19h-8z"/>"""

_BARHOCKER = """
<path style="stroke-width:5.5" d="M29 31L18 92M71 31L82 92M50 36V95"/>
<path style="stroke:#8b949c;stroke-width:4.5" d="M20.5 67a29.5 7 0 1 0 59 0a29.5 7 0 1 0 -59 0z"/>
<path class="f" style="fill:#2b2e33;fill-opacity:1" d="M20 19v9a30 8 0 0 0 60 0v-9z"/>
<path class="f" style="fill:#4a4f57;fill-opacity:1" d="M20 19a30 8 0 1 0 60 0a30 8 0 1 0 -60 0z"/>"""

_GITARRE = """
<g transform="rotate(-28 50 52)">
<path style="stroke:#6b4226;stroke-width:7;fill:none" d="M50 33V8"/>
<path class="k" style="fill:#4a2e1c" d="M44.5 -1h11l-1 11h-9z"/>
<path d="M43 1.5h-4M43 6h-4M57 1.5h4M57 6h4" style="stroke-width:2.6"/>
<path class="f" style="fill:#d8893a;fill-opacity:1" d="M50 30C59 30 65 36 65 44C65 49 62.5 52 61 55C68 58 71.5 64 71.5 71C71.5 82 62 89.5 50 89.5C38 89.5 28.5 82 28.5 71C28.5 64 32 58 39 55C37.5 52 35 49 35 44C35 36 41 30 50 30Z"/>
<circle class="k" style="fill:#3a2418" cx="50" cy="55" r="6.5"/>
<rect class="k" style="fill:#4a2e1c" x="42" y="73" width="16" height="4" rx="1.5"/>
<path style="stroke:#f4ecd8;stroke-width:1.2" d="M48 10V74M50 10V74M52 10V74"/>
</g>"""

_BASS = """
<g transform="rotate(-36 50 48)">
<path class="f" style="fill:#c0392b;fill-opacity:1" d="M45.4 58C44 54 41.6 49.4 37.6 46.6C35 44.8 31.6 45 31.2 48.4C30.8 51.8 32.8 55.6 33 59.6C33.2 62.8 30.6 65.2 29 68.6C26.4 74.4 26.6 83 30.8 88.8C36.4 96.6 63.6 96.6 69.2 88.8C73.4 83 73.6 74.4 71 68.6C69.4 65.2 67.4 62.4 67.6 59.4C67.8 56.4 68.6 53.6 66.8 52C64.8 50.2 61.6 51.4 59.8 53C57.4 55 55.6 56.8 54.6 58Z"/>
<path style="stroke-width:11" d="M50 63V11"/>
<path style="stroke:#e0b16a;stroke-width:7" d="M50 63V11"/>
<path style="stroke-width:1.2;stroke-opacity:.55" d="M46.6 20h6.8M46.6 28h6.8M46.6 35.5h6.8M46.6 42.5h6.8M46.6 49h6.8"/>
<path class="f" style="fill:#e0b16a;fill-opacity:1;stroke-width:3" d="M46.2 12L45.4 1.6C45.3 -0.8 47 -2 50 -2C53 -2 54.7 -0.8 54.6 1.6L53.8 12Z"/>
<path style="stroke-width:2.4" d="M45.6 2.4h-4.4M45.9 7.6h-4.4M54.4 2.4h4.4M54.1 7.6h4.4"/>
<circle class="k" style="stroke-width:1.2" cx="40.4" cy="2.4" r="2.5"/><circle class="k" style="stroke-width:1.2" cx="40.7" cy="7.6" r="2.5"/>
<circle class="k" style="stroke-width:1.2" cx="59.6" cy="2.4" r="2.5"/><circle class="k" style="stroke-width:1.2" cx="59.3" cy="7.6" r="2.5"/>
<rect class="k" style="stroke-width:1.5" x="42" y="68.4" width="16" height="4.6" rx="2"/>
<rect class="k" style="stroke-width:1.5" x="42" y="77.4" width="16" height="4.6" rx="2"/>
<rect class="f" style="fill:#b9c1c9;fill-opacity:1;stroke-width:2" x="41.4" y="85.6" width="17.2" height="4.6" rx="1"/>
<circle class="k" style="stroke-width:1.5" cx="64" cy="79" r="2.6"/><circle class="k" style="stroke-width:1.5" cx="62" cy="86.4" r="2.6"/>
<path style="stroke:#f4ecd8;stroke-width:1" d="M48 12V87.6M49.35 12V87.6M50.65 12V87.6M52 12V87.6"/>
</g>"""

_BOILER = """
<rect class="k" style="fill:#dbe2e7" x="25" y="4" width="50" height="76" rx="17"/>
<path class="w" style="stroke:#ffffff;stroke-opacity:.8" d="M34 17v50"/>
<rect class="f" style="fill:#aeb8c0;fill-opacity:1;stroke-width:3" x="41" y="16" width="18" height="7" rx="2"/>
<circle class="f" style="fill-opacity:1" cx="50" cy="53" r="12.5"/>
<path class="n" d="M50 43.5v3M40.5 53h3M59.5 53h-3"/>
<path style="stroke:#d7322b;stroke-width:3.4" d="M50 53l6.4-6.4"/>
<circle class="k" cx="50" cy="53" r="2.4"/>
<rect class="f" style="fill:#3d8fd1;fill-opacity:1;stroke-width:3.4" x="35.6" y="80" width="9" height="15" rx="1.6"/>
<rect class="f" style="fill:#d7322b;fill-opacity:1;stroke-width:3.4" x="55.4" y="80" width="9" height="15" rx="1.6"/>"""

_WASCHMASCHINE = """
<rect class="k" style="fill:#eef1f3" x="16" y="8" width="68" height="84" rx="5"/>
<path d="M16 26h68"/>
<rect class="f" style="fill:#aeb8c0;fill-opacity:1;stroke-width:3" x="22" y="13.5" width="20" height="7" rx="2"/>
<circle class="f" style="fill:#d7322b;fill-opacity:1;stroke-width:3" cx="72" cy="17" r="4.2"/>
<circle class="f" style="fill:#c9d2d8;fill-opacity:1" cx="50" cy="59" r="24"/>
<circle class="f" style="fill:#7fb8e0;fill-opacity:1;stroke-width:3" cx="50" cy="59" r="16"/>
<path class="w" style="stroke:#ffffff;stroke-opacity:.85;stroke-width:3" d="M41 53q4-6 10-6"/>"""

_SCHLAGZEUG = """
<path d="M14 44V92M86 30V92M10 92h8M82 92h8" style="stroke-width:3.4"/>
<ellipse class="f" style="fill:#e7b73c;fill-opacity:1" cx="14" cy="42" rx="12" ry="3.2"/>
<ellipse class="f" style="fill:#e7b73c;fill-opacity:1" cx="86" cy="27" rx="13" ry="3.4"/>
<path class="f" style="fill:#c0392b;fill-opacity:1" d="M24 40h20v13c0 3-20 3-20 0z"/>
<ellipse class="f" style="fill:#ffffff;fill-opacity:1" cx="34" cy="40" rx="10" ry="3"/>
<path class="f" style="fill:#c0392b;fill-opacity:1" d="M56 40h20v13c0 3-20 3-20 0z"/>
<ellipse class="f" style="fill:#ffffff;fill-opacity:1" cx="66" cy="40" rx="10" ry="3"/>
<circle class="f" style="fill:#c0392b;fill-opacity:1" cx="50" cy="70" r="22"/>
<circle class="f" style="fill:#ffffff;fill-opacity:1" cx="50" cy="70" r="16"/>
<path style="stroke:#c0392b;stroke-width:3.2" d="M41 70h18"/>"""

_SPIELAUTOMAT = """
<path class="f" style="fill:#f2c14e;fill-opacity:1" d="M22 22C22 9 70 9 70 22Z"/>
<rect class="f" style="fill:#c0392b;fill-opacity:1" x="18" y="22" width="56" height="70" rx="5"/>
<rect class="f" style="fill:#ffffff;fill-opacity:1" x="25" y="34" width="42" height="22" rx="2"/>
<path d="M39 34v22M53 34v22" style="stroke-width:2.4"/>
<text x="32" y="51.5" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="15" style="fill:#c0392b;stroke:none">7</text>
<text x="46" y="51.5" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="15" style="fill:#c0392b;stroke:none">7</text>
<text x="60" y="51.5" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="15" style="fill:#c0392b;stroke:none">7</text>
<rect class="k" x="28" y="72" width="36" height="10" rx="2"/>
<path d="M74 54h7V30" style="stroke-width:4.2"/>
<circle class="f" style="fill:#e8473a;fill-opacity:1" cx="81" cy="26" r="6"/>"""

_UMZUGSKARTON = """
<path class="f" style="fill:#ddb57a;fill-opacity:1" d="M12 36L32 22H88L68 36Z"/>
<path class="f" style="fill:#b08045;fill-opacity:1" d="M68 36L88 22V72L68 88Z"/>
<rect class="f" style="fill:#c99a5b;fill-opacity:1" x="12" y="36" width="56" height="52"/>
<path style="stroke:#efe0bf;stroke-width:6;stroke-linecap:butt" d="M50 22L30 36V52"/>
<rect class="k" x="30" y="44" width="20" height="7" rx="3.5"/>
<path d="M19 74h12M19 80h8" style="stroke-width:2.4"/>"""

_BAUM = """
<rect class="k" style="fill:#7a4a24" x="43" y="58" width="14" height="34" rx="2"/>
<path class="k" style="fill:#4f8a3a" d="M50 6c14 0 24 9 25 20 10 3 15 12 13 22-2 11-12 17-23 16H35c-11 1-21-5-23-16-2-10 3-19 13-22 1-11 11-20 25-20z"/>
<path class="w" style="stroke:#8fc06a" d="M31 34c2-6 7-10 13-11M61 48c5-1 9-4 11-9"/>"""

_STRAUCH = """
<path class="k" style="fill:#5d9a45" d="M16 84c-9 0-12-15-3-19-2-13 10-21 21-16 3-13 23-15 29-3 11-5 23 3 21 16 9 5 7 22-4 22z"/>
<path class="w" style="stroke:#9fcd7c" d="M27 70c3-5 8-7 13-7M58 50c4 0 8 2 10 6"/>
<circle style="fill:#d62828;stroke:none" cx="38" cy="54" r="4.2"/><circle style="fill:#d62828;stroke:none" cx="66" cy="66" r="4.2"/>
<circle style="fill:#d62828;stroke:none" cx="50" cy="74" r="4.2"/><circle style="fill:#d62828;stroke:none" cx="26" cy="78" r="3.6"/>"""

_KOMPOST = """
<path class="k" style="fill:#4a3020" d="M16 40c6-12 20-16 34-14 14-2 28 2 34 14z"/>
<path class="k" style="fill:#7cbf4a" d="M36 30c3-9 12-12 18-10-2 7-9 12-18 10z"/>
<path class="k" style="fill:#e8a33a" d="M58 33c2-6 8-9 13-8-1 5-7 9-13 8z"/>
<rect class="k" style="fill:#b5834f" x="12" y="40" width="76" height="50" rx="3"/>
<path class="w" style="stroke:#6e4a2a;stroke-width:3.4" d="M12 57h76M12 74h76"/>
<path class="w" style="stroke:#6e4a2a;stroke-width:3.4" d="M30 40v50M70 40v50"/>"""

_BAUMHAUS = """
<path class="f" style="fill:#b5432f;fill-opacity:1" d="M18 37L50 11l32 26z"/>
<rect class="f" style="fill:#d9a066;fill-opacity:1" x="26" y="37" width="48" height="23"/>
<rect class="f" style="fill:#fff1bf;fill-opacity:1;stroke-width:3" x="41" y="41.5" width="18" height="13"/>
<rect class="f" style="fill:#8a5a2e;fill-opacity:1" x="16" y="60" width="68" height="6"/>
<rect class="f" style="fill:#8a5a2e;fill-opacity:1" x="22" y="66" width="6" height="28"/>
<rect class="f" style="fill:#8a5a2e;fill-opacity:1" x="72" y="66" width="6" height="28"/>
<path d="M28 70l44 20M28 90l44-20"/>"""

_FAHRRAD = """
<circle cx="24" cy="66" r="18"/><circle cx="78" cy="66" r="18"/>
<path style="stroke:#c0392b" d="M24 66l18-30h30l6 30M42 36l14 30h22M56 66L36 26M30 26h14M72 36l-4-12h10"/>
<circle class="k" cx="56" cy="66" r="4"/>"""

_TRAINERRAD = """
<circle cx="24" cy="66" r="18"/><circle cx="78" cy="66" r="18"/>
<path style="stroke:#d49a12" d="M24 66l18-30h30l6 30M42 36l14 30h22M56 66L36 26M30 26h14M72 36l-4-12h10"/>
<circle class="k" cx="56" cy="66" r="4"/>
<path d="M37 26V8" style="stroke-width:3"/><path style="fill:#d2561d" d="M37 8l15 5-15 5z"/>"""

_TOILETTE = """
<rect class="f" x="60" y="8" width="26" height="34" rx="4"/>
<path class="f" d="M14 42h72v8c0 18-14 28-34 28h-6C24 78 14 66 14 50z"/>
<path class="f" d="M34 76h28l4 16H30z"/>
<path d="M14 42h50"/>"""

# --- Breite Icons für Gegenstände über zwei Felder (200 x 100, waagrecht) ---

_BETT2 = """
<rect class="f" style="fill:#a9c6e8" x="14" y="16" width="174" height="68" rx="8"/>
<rect class="k" style="fill:#7a4f2a" x="8" y="10" width="12" height="80" rx="3"/>
<rect class="f" x="28" y="26" width="32" height="48" rx="9"/>
<path d="M80 16v68M80 16l18 18v50"/>"""

_SOFA2 = """
<rect class="f" style="fill:#7a9cc6" x="10" y="14" width="180" height="72" rx="10"/>
<rect class="f" style="fill:#7a9cc6" x="10" y="14" width="180" height="22" rx="8"/>
<rect class="f" style="fill:#7a9cc6" x="10" y="14" width="22" height="72" rx="8"/>
<rect class="f" style="fill:#7a9cc6" x="168" y="14" width="22" height="72" rx="8"/>
<path d="M100 36v50"/>"""

_TISCH2 = """
<rect class="k" style="fill:#7a4f2a" x="12" y="20" width="176" height="60" rx="6"/>
<rect class="w" x="22" y="30" width="156" height="40" rx="3"/>"""

_TEPPICH2 = """
<rect class="f" style="fill:#c4553f" x="18" y="16" width="164" height="68" rx="2"/>
<rect x="30" y="28" width="140" height="44" rx="2"/>
<path d="M72 50l14-14 14 14-14 14zM114 50l14-14 14 14-14 14z"/>
<path d="M8 24h10M8 38h10M8 52h10M8 66h10M8 80h0M182 24h10M182 38h10M182 52h10M182 66h10"/>"""

_BADEWANNE2 = """
<rect class="f" x="8" y="12" width="184" height="76" rx="32"/>
<rect class="f" style="fill:#bfe0f5;fill-opacity:1" x="28" y="25" width="150" height="50" rx="23"/>
<path class="f" style="fill:#b9c1c9;fill-opacity:1" d="M10 41h14v18H10z"/>
<path d="M24 50h11"/>
<circle class="k" cx="48" cy="50" r="4"/>
<circle class="f n" style="fill:#ffffff;fill-opacity:1" cx="128" cy="42" r="9"/>
<circle class="f n" style="fill:#ffffff;fill-opacity:1" cx="146" cy="56" r="7"/>
<circle class="f n" style="fill:#ffffff;fill-opacity:1" cx="160" cy="40" r="5.5"/>
<circle class="f n" style="fill:#ffffff;fill-opacity:1" cx="113" cy="58" r="5"/>"""

# --- Skipiste ------------------------------------------------------------------

_SCHNEEKANONE = """
<path class="k" style="fill:#f2a22c" d="M18 60l44-30 10 15-44 30z"/>
<path class="k" style="fill:#5b6670" d="M60 27l8-5 10 15-8 5z"/>
<path d="M38 64l-10 26M38 64l12 26M22 90h32"/>
<circle class="f" cx="84" cy="22" r="4"/><circle class="f" cx="92" cy="34" r="3"/>
<circle class="f" cx="88" cy="10" r="3"/><circle class="f" cx="78" cy="8" r="2.5"/>"""

_SCHNEEMANN = """
<circle class="f" cx="50" cy="74" r="20"/>
<circle class="f" cx="50" cy="44" r="14"/>
<circle class="f" cx="50" cy="23" r="10"/>
<rect class="k" x="41" y="3" width="18" height="10" rx="1"/>
<path d="M35 13h30M36 42L20 32M64 42l16-10"/>
<path class="k" style="fill:#f08a24;stroke:#f08a24" d="M50 22l11 3-11 2z"/>
<circle class="k" cx="50" cy="40" r="2.5"/><circle class="k" cx="50" cy="49" r="2.5"/>"""

_FELSEN = """
<path class="k" style="fill:#8a8783" d="M8 86l12-38 20-22 24 6 18 24 10 30z"/>
<path class="w" d="M40 26l8 26M64 32l-8 24M48 52l-14 14"/>"""

_SCHNEE = """
<path style="stroke-width:8.4" d="M50 12v76M17 31l66 38M17 69l66-38M42 18l8 8 8-8M42 82l8-8 8 8M17 42l11-3-3-11M83 58l-11 3 3 11M17 58l11 3-3 11M83 42l-11-3 3-11"/>
<path style="stroke:#ffffff;stroke-width:4.2" d="M50 12v76M17 31l66 38M17 69l66-38M42 18l8 8 8-8M42 82l8-8 8 8M17 42l11-3-3-11M83 58l-11 3 3 11M17 58l11 3-3 11M83 42l-11-3 3-11"/>"""

_SCHANZE = """
<path class="f" style="fill:#d6ecfa" d="M6 86h88V40C64 46 34 66 6 86z"/>
<path d="M94 40h-6M20 86V76M40 86V64M60 86V52M80 86V44"/>"""

_BUCKEL = """
<path class="f" style="fill:#d6ecfa" d="M4 82c6-30 32-30 38 0c6-30 32-30 38 0c4-12 10-16 16-16v16z"/>
<path d="M14 66c4-8 10-10 16-8M52 66c4-8 10-10 16-8"/>"""

_TIEFSCHNEE = """
<path class="f" style="fill:#d6ecfa" d="M4 92V56c12-10 24-10 36 0s24 10 36 0 16-8 20-8v44z"/>
<path d="M4 74c12-10 24-10 36 0s24 10 36 0 16-8 20-8"/>
<path style="stroke-width:7.2" d="M22 18v16M14 26h16M16 20l12 12M28 20L16 32M66 12v14M59 19h14M61 14l10 10M71 14L61 24"/>
<path style="stroke:#ffffff;stroke-width:3.4" d="M22 18v16M14 26h16M16 20l12 12M28 20L16 32M66 12v14M59 19h14M61 14l10 10M71 14L61 24"/>"""


# --- Prater (Fall 22) ---

_RIESENRAD = """
<path d="M50 44L28 92M50 44L72 92M18 92h64"/>
<circle class="f" style="fill:#f3efe6;fill-opacity:1" cx="50" cy="44" r="34"/>
<circle cx="50" cy="44" r="22" style="stroke-width:3"/>
<path style="stroke-width:2.6" d="M50 10v68M16 44h68M26 20l48 48M74 20L26 68"/>
<circle class="k" cx="50" cy="44" r="5"/>
""" + "".join(f'<rect class="f" style="fill:#c8342b;fill-opacity:1;stroke-width:3" x="{x - 5}" y="{y - 2}" width="10" height="9" rx="2"/>'
              for x, y in [(84, 44), (74, 68), (50, 78), (26, 68), (16, 44), (26, 20), (50, 10), (74, 20)])

_KETTENKARUSSELL = """
<path d="M50 30v58M34 90h32"/>
<path style="stroke-width:2.6" d="M22 30L10 60M38 30L32 64M62 30L68 64M78 30L90 60"/>
<path class="f" style="fill:#e8473a;fill-opacity:1" d="M50 8L16 30H33Z"/>
<path class="f" style="fill:#f2c14e;fill-opacity:1" d="M50 8L33 30H50Z"/>
<path class="f" style="fill:#e8473a;fill-opacity:1" d="M50 8L50 30H67Z"/>
<path class="f" style="fill:#f2c14e;fill-opacity:1" d="M50 8L67 30H84Z"/>
<rect class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:3" x="4" y="59" width="12" height="8" rx="2"/>
<rect class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:3" x="26" y="63" width="12" height="8" rx="2"/>
<rect class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:3" x="62" y="63" width="12" height="8" rx="2"/>
<rect class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:3" x="84" y="59" width="12" height="8" rx="2"/>"""

_HOCHSCHAUBAHN = """
<path style="stroke:#8a5a2e;stroke-width:3" d="M18 64v26M30 34v56M42 22v68M54 42v48M66 58v32M80 46v44M6 90h88"/>
<path style="stroke:#8a5a2e;stroke-width:2.4" d="M18 74l12-12M30 62l12 12M42 50l12 12M54 74l12-12M66 74l14-14M30 46l12-12"/>
<path style="stroke:#c0392b;stroke-width:6" d="M4 72C18 70 26 22 42 22S56 58 66 58 82 34 96 32"/>
<rect class="f" style="fill:#f2c14e;fill-opacity:1;stroke-width:3.4" x="33" y="9" width="18" height="10" rx="3"/>"""

_LOK = """
<path style="stroke-width:3" d="M20 20c-6-2-6-10 2-10M30 12c0-6 8-8 10-2"/>
<rect class="k" x="14" y="24" width="10" height="18" rx="1"/>
<rect class="f" style="fill:#2f6b45;fill-opacity:1" x="8" y="40" width="40" height="24" rx="5"/>
<rect class="f" style="fill:#2f6b45;fill-opacity:1" x="46" y="28" width="34" height="36" rx="2"/>
<rect class="k" x="42" y="20" width="42" height="9" rx="2"/>
<rect class="f" style="fill:#fff1bf;fill-opacity:1;stroke-width:3" x="53" y="34" width="20" height="13" rx="2"/>
<rect class="f" style="fill:#c0392b;fill-opacity:1" x="4" y="62" width="84" height="8" rx="2"/>
<circle class="k" cx="20" cy="79" r="9"/><circle class="k" cx="44" cy="79" r="9"/><circle class="k" cx="70" cy="79" r="9"/>"""

_WAGGON = """
<rect class="f" style="fill:#c0392b" x="6" y="18" width="88" height="9" rx="2"/>
<path d="M14 27v15M50 27v15M86 27v15"/>
<rect class="f" style="fill:#e8a33a" x="10" y="42" width="80" height="24" rx="3"/>
<path d="M10 66h80"/>
<circle class="k" cx="28" cy="78" r="8"/><circle class="k" cx="72" cy="78" r="8"/>"""

_AUTOSCOOTER = """
<path style="stroke-width:3" d="M64 36V10"/>
<path style="stroke:#e0a40b;stroke-width:3.4" d="M56 10l6-6 2 7 7-6"/>
<rect class="f" style="fill:#3b7dd8" x="14" y="38" width="72" height="34" rx="14"/>
<path class="f" style="fill:#3b7dd8" d="M24 40c0-10 6-16 16-16s14 6 14 16z"/>
<circle cx="66" cy="50" r="7" style="stroke-width:3"/>
<rect class="k" x="6" y="70" width="88" height="12" rx="6"/>"""

_BIERFASS = """
<path class="f" style="fill:#b5834f;fill-opacity:1" d="M26 12h48c9 22 9 54 0 76H26c-9-22-9-54 0-76z"/>
<path class="w" style="stroke:#6e4a2a;stroke-width:2.4" d="M41 12v76M59 12v76"/>
<path style="stroke-width:4.4" d="M20 30h60M20 70h60"/>
<rect class="k" x="43" y="43" width="14" height="11" rx="2"/>"""


# --- Kölner Dom (Fall 23) ---

_DREIKOENIGENSCHREIN = """
<path d="M50 24V8M44 13h12"/>
<path class="f" style="fill:#e3b23c;fill-opacity:1" d="M12 48L50 24l38 24v40H12z"/>
<path style="stroke-width:3" d="M12 62h76"/>
<path style="stroke:#8a5a12;stroke-width:2.6" d="M20 88V74a6 6 0 0 1 12 0v14M44 88V74a6 6 0 0 1 12 0v14M68 88V74a6 6 0 0 1 12 0v14"/>
<circle style="fill:#c8342b;stroke-width:2" cx="30" cy="53" r="3.6"/>
<circle style="fill:#2f5d9e;stroke-width:2" cx="50" cy="47" r="3.6"/>
<circle style="fill:#3f8a3a;stroke-width:2" cx="70" cy="53" r="3.6"/>"""

_ALTAR = """
<path style="stroke-width:4.4" d="M50 8v30M41 17h18"/>
<rect class="f" style="fill:#f3efe6;fill-opacity:1" x="10" y="44" width="80" height="44" rx="2"/>
<rect class="f" style="fill:#c8342b;fill-opacity:1" x="10" y="44" width="80" height="12" rx="2"/>
<path style="stroke:#e3b23c;stroke-width:3" d="M40 70h20M50 62v16"/>"""

_SAEULE = """
<rect class="f" style="fill:#cfc8bb;fill-opacity:1" x="33" y="20" width="34" height="62"/>
<path style="stroke:#8d8576;stroke-width:2.4" d="M44 24v54M56 24v54"/>
<rect class="f" style="fill:#b9b1a2;fill-opacity:1" x="22" y="8" width="56" height="13" rx="2"/>
<rect class="f" style="fill:#b9b1a2;fill-opacity:1" x="22" y="81" width="56" height="11" rx="2"/>"""

_ORGEL = """
""" + "".join(f'<rect class="f" style="fill:#d9dde2;fill-opacity:1;stroke-width:3" x="{x}" y="{y}" width="9" height="{62 - y}" rx="1"/>'
              for x, y in [(15, 38), (27, 26), (39, 14), (52, 14), (64, 26), (76, 38)]) + """
<rect class="f" style="fill:#8a5a2e;fill-opacity:1" x="10" y="60" width="80" height="30" rx="2"/>
<path class="w" style="stroke:#e3b23c;stroke-width:3" d="M24 75h52"/>"""

_BEICHTSTUHL = """
<path d="M50 12V3M45 7h10" style="stroke-width:3.4"/>
<path class="f" style="fill:#a86d3a" d="M12 90V36C12 22 30 12 50 12s38 10 38 24v54z"/>
<rect class="f" style="fill:#7a2a3a;fill-opacity:1" x="30" y="38" width="40" height="52" rx="2"/>
<path class="w" style="stroke:#b8506a;stroke-width:2.4" d="M40 41v46M50 41v46M60 41v46"/>"""


# --- Christkindlmarkt (Fall 24) ---

_EISSTOCK = """
<path style="stroke:#5a3a1e;stroke-width:8" d="M50 52C50 34 56 20 70 12"/>
<rect class="f" style="fill:#c8342b;fill-opacity:1" x="16" y="48" width="68" height="20" rx="10"/>
<path class="w" style="stroke:#f4efe6;stroke-width:3" d="M26 58h48"/>
<rect class="k" x="12" y="66" width="76" height="13" rx="6.5"/>"""

_MARONIBRATER = """
<path style="stroke-width:6" d="M82 30V8"/>
""" + "".join(f'<circle style="fill:#7a4a24;stroke-width:2.6" cx="{x}" cy="{y}" r="6"/>'
              for x, y in [(26, 25), (38, 22), (50, 25), (62, 22)]) + """
<path class="f" style="fill:#8a8783;fill-opacity:1" d="M8 30h84l-6 10H14z"/>
<rect class="k" x="18" y="40" width="64" height="46" rx="6"/>
<rect class="f" style="fill:#e8752a;fill-opacity:1" x="34" y="56" width="32" height="16" rx="3"/>
<path d="M26 86v6M74 86v6"/>"""


_RINGELSPIEL = """
<path d="M50 30v54M18 38v46M82 38v46"/>
<path class="f" style="fill:#e8473a;fill-opacity:1" d="M8 34L50 10l42 24z"/>
<path class="f" style="fill:#f2c14e;fill-opacity:1" d="M50 10L36 34h28z"/>
<path d="M8 34c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0c0 6 8.4 6 8.4 0"/>
<path class="f" style="fill:#f3efe6;fill-opacity:1;stroke-width:3" d="M22 62h16l5-8h5l-1 6-3 4v6H24z"/>
<path class="f" style="fill:#f3efe6;fill-opacity:1;stroke-width:3" d="M58 56h16l5-8h5l-1 6-3 4v6H60z"/>
<path style="stroke-width:3" d="M26 70v8M36 70v8M62 64v8M72 64v8"/>
<rect class="f" style="fill:#2f5d9e;fill-opacity:1" x="6" y="82" width="88" height="9" rx="3"/>"""

_HUETTE = """
<rect class="f" style="fill:#c48b55;fill-opacity:1" x="14" y="38" width="72" height="50"/>
<rect class="f" style="fill:#f7d58b;fill-opacity:1" x="23" y="45" width="54" height="22"/>
<path style="stroke-width:2.2" d="M36 45v6M64 45v6"/>
<path class="f" style="fill:#b5452f;fill-opacity:1;stroke-width:2.4" d="M36 61c-5-3.4-7-6-5.4-8.2c1.4-1.8 4-1.4 5.4.6c1.4-2 4-2.4 5.4-.6c1.6 2.2-.4 4.8-5.4 8.2z"/>
<path class="f" style="fill:#b5452f;fill-opacity:1;stroke-width:2.4" d="M64 61c-5-3.4-7-6-5.4-8.2c1.4-1.8 4-1.4 5.4.6c1.4-2 4-2.4 5.4-.6c1.6 2.2-.4 4.8-5.4 8.2z"/>
<rect class="f" style="fill:#8a5a32;fill-opacity:1" x="18" y="65" width="64" height="7" rx="1.5"/>
<path class="f" style="fill:#9c3b2a;fill-opacity:1" d="M6 40L19 12h62l13 28z"/>
<path class="f" style="fill:#fbfbf8;fill-opacity:1;stroke-width:3.4" d="M19 12h62l5.4 11.5c-2 5-7.8 5-9.6 0c-2 5-8.2 5-10 0c-2 5-8.2 5-10 0c-2 5-8.2 5-10 0c-2 5-8.2 5-10 0c-2 5-8.2 5-10 0c-1.8 5-7.6 5-9.6 0z"/>
<path style="stroke:#2f6b45;stroke-width:6" d="M6 40c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0c0 6 11 6 11 0"/>
<circle class="f" style="fill:#e8473a;fill-opacity:1;stroke-width:1.8" cx="11.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#f2c14e;fill-opacity:1;stroke-width:1.8" cx="22.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:1.8" cx="33.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#e8473a;fill-opacity:1;stroke-width:1.8" cx="44.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#f2c14e;fill-opacity:1;stroke-width:1.8" cx="55.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#3b7dd8;fill-opacity:1;stroke-width:1.8" cx="66.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#e8473a;fill-opacity:1;stroke-width:1.8" cx="77.5" cy="44.5" r="3.2"/>
<circle class="f" style="fill:#f2c14e;fill-opacity:1;stroke-width:1.8" cx="88.5" cy="44.5" r="3.2"/>
<circle style="stroke:#2f6b45;stroke-width:5.4" cx="50" cy="79.6" r="5.8"/>
<path class="f" style="fill:#e8473a;fill-opacity:1;stroke-width:1.8" d="M50 74.4l-4.6-3v6zM50 74.4l4.6-3v6z"/>"""


KATALOG: dict[str, Objekt] = {o.kuerzel: o for o in [
    # besetzbar
    _o("Si", "Sitz", True, "einem Sitz", "dem Sitz",
       "saß auf einem Sitz", "saß auf dem Sitz",
       "Kein einziger Sitz war besetzt.", _SITZ),
    _o("Se", "Sessel", True, "einem Sessel", "dem Sessel",
       "saß in einem Sessel", "saß im Sessel",
       "Kein Sessel war besetzt.", _SESSEL),
    _o("Ba", "Bank", True, "einer Bank", "der Bank",
       "saß auf einer Bank", "saß auf der Bank",
       "Niemand saß auf einer Bank.", _BANK),
    _o("Du", "Dusche", True, "einer Dusche", "der Dusche",
       "stand unter einer Dusche", "stand unter der Dusche",
       "Niemand stand unter einer Dusche.", _DUSCHE),
    _o("Bl", "Ball", True, "einem Ball", "dem Ball",
       "stand am Ball", "stand am Ball",
       "Niemand stand am Ball.", _BALL),
    _o("St", "Stuhl", True, "einem Stuhl", "dem Stuhl",
       "saß auf einem Stuhl", "saß auf dem Stuhl", "Kein Stuhl war besetzt.", _STUHL),
    _o("So", "Sofa", True, "einem Sofa", "dem Sofa",
       "saß auf einem Sofa", "saß auf dem Sofa", "Niemand saß auf einem Sofa.", _SOFA),
    _o("Be", "Bett", True, "einem Bett", "dem Bett",
       "lag in einem Bett", "lag im Bett", "Niemand lag in einem Bett.", _BETT),
    _o("Te", "Teppich", True, "einem Teppich", "dem Teppich",
       "stand auf einem Teppich", "stand auf dem Teppich",
       "Niemand stand auf einem Teppich.", _TEPPICH),
    _o("Bw", "Badewanne", True, "einer Badewanne", "der Badewanne",
       "saß in einer Badewanne", "saß in der Badewanne",
       "Niemand saß in einer Badewanne.", _BADEWANNE),
    # blockierend
    _o("Ti", "Tisch", False, "einem Tisch", "dem Tisch", icon=_TISCH),
    _o("Pf", "Pflanze", False, "einer Pflanze", "der Pflanze", icon=_PFLANZE),
    _o("Bu", "Buffet", False, "einem Buffet", "dem Buffet", icon=_BUFFET),
    _o("Sp", "Spind", False, "einem Spind", "dem Spind", icon=_SPIND),
    _o("To", "Tor", False, "einem Tor", "dem Tor", icon=_TOR),
    _o("Ka", "Kamera", False, "einer Kamera", "der Kamera", icon=_KAMERA),
    _o("Kö", "Kölschstand", False, "einem Kölschstand", "dem Kölschstand",
       icon=_KOELSCH),
    _o("Vs", "Stand", False, "einem Stand", "dem Stand", icon=_STAND),
    _o("Sr", "Schrank", False, "einem Schrank", "dem Schrank", icon=_SCHRANK),
    _o("Km", "Kamin", False, "einem Kamin", "dem Kamin", icon=_KAMIN),
    _o("Wb", "Weihnachtsbaum", False, "einem Weihnachtsbaum", "dem Weihnachtsbaum",
       icon=_WEIHNACHTSBAUM),
    _o("He", "Herd", False, "einem Herd", "dem Herd", icon=_HERD),
    _o("Fe", "Fernseher", False, "einem Fernseher", "dem Fernseher", icon=_FERNSEHER),
    _o("Kü", "Kühlschrank", False, "einem Kühlschrank", "dem Kühlschrank", icon=_KUEHLSCHRANK),
    _o("Sd", "Schreibtisch", False, "einem Schreibtisch", "dem Schreibtisch", icon=_SCHREIBTISCH),
    _o("Wa", "Waschbecken", False, "einem Waschbecken", "dem Waschbecken", icon=_WASCHBECKEN),
    _o("Rg", "Regal", False, "einem Regal", "dem Regal", icon=_REGAL),
    _o("In", "Inkubator", False, "einem Inkubator", "dem Inkubator", icon=_INKUBATOR),
    _o("Mi", "Mikroskop", False, "einem Mikroskop", "dem Mikroskop", icon=_MIKROSKOP),
    _o("Th", "Theke", False, "einer Theke", "der Theke", icon=_THEKE),
    _o("Sh", "Stehtisch", False, "einem Stehtisch", "dem Stehtisch", icon=_STEHTISCH),
    _o("Sa", "Spielautomat", False, "einem Spielautomaten", "dem Spielautomaten",
       icon=_SPIELAUTOMAT),
    _o("Uk", "Umzugskarton", False, "einem Umzugskarton", "dem Umzugskarton",
       icon=_UMZUGSKARTON),
    # besetzbar (hier unten, damit die Reihenfolge oben stabil bleibt)
    _o("Fa", "Fahrrad", True, "einem Fahrrad", "dem Fahrrad",
       "saß auf einem Fahrrad", "saß auf dem Fahrrad", "Niemand saß auf einem Fahrrad.", _FAHRRAD),
    _o("Tr", "Trainerrad", True, "einem Trainerrad", "dem Trainerrad",
       "saß auf einem Trainerrad", "saß auf dem Trainerrad", "Niemand saß auf einem Trainerrad.",
       _TRAINERRAD),
    _o("Gi", "Gitarre", True, "einer Gitarre", "der Gitarre",
       "spielte auf einer Gitarre", "spielte auf der Gitarre", "Niemand spielte Gitarre.",
       _GITARRE),
    _o("Sg", "Schlagzeug", True, "einem Schlagzeug", "dem Schlagzeug",
       "saß an einem Schlagzeug", "saß am Schlagzeug", "Niemand saß am Schlagzeug.",
       _SCHLAGZEUG),
    _o("Wc", "Toilette", True, "einer Toilette", "der Toilette",
       "saß auf einer Toilette", "saß auf der Toilette", "Niemand saß auf einer Toilette.", _TOILETTE),
    _o("Bh", "Barhocker", True, "einem Barhocker", "dem Barhocker",
       "saß auf einem Barhocker", "saß auf dem Barhocker", "Niemand saß auf einem Barhocker.",
       _BARHOCKER),
    # Skipiste
    _o("Sk", "Schneekanone", False, "einer Schneekanone", "der Schneekanone", icon=_SCHNEEKANONE),
    _o("Sm", "Schneemann", False, "einem Schneemann", "dem Schneemann", icon=_SCHNEEMANN),
    _o("Fs", "Felsen", False, "einem Felsen", "dem Felsen", icon=_FELSEN),
    _o("Sn", "Schnee", True, "Schnee", "dem Schnee",
       "stand im Schnee", "stand im Schnee", "Niemand stand im Schnee.", _SCHNEE),
    _o("Sz", "Schanze", True, "einer Schanze", "der Schanze",
       "stand auf einer Schanze", "stand auf der Schanze", "Niemand stand auf einer Schanze.", _SCHANZE),
    _o("Bk", "Buckel", True, "einem Buckel", "dem Buckel",
       "stand auf einem Buckel", "stand auf dem Buckel", "Niemand stand auf einem Buckel.", _BUCKEL),
    _o("Ts", "Tiefschnee", True, "Tiefschnee", "dem Tiefschnee",
       "stand im Tiefschnee", "stand im Tiefschnee", "Niemand stand im Tiefschnee.", _TIEFSCHNEE),
    # Wohnung (Fall 9)
    _o("Bs", "Bass", True, "einem Bass", "dem Bass",
       "spielte auf einem Bass", "spielte auf dem Bass", "Niemand spielte Bass.", _BASS),
    _o("Bo", "Boiler", False, "einem Boiler", "dem Boiler", icon=_BOILER),
    _o("Ws", "Waschmaschine", False, "einer Waschmaschine", "der Waschmaschine", icon=_WASCHMASCHINE),
    # Garten (Fall 14)
    _o("Bm", "Baum", False, "einem Baum", "dem Baum", icon=_BAUM),
    _o("Su", "Strauch", False, "einem Strauch", "dem Strauch", icon=_STRAUCH),
    _o("Ko", "Kompost", False, "einem Kompost", "dem Kompost", icon=_KOMPOST),
    _o("Bt", "Baumhaus", True, "einem Baumhaus", "dem Baumhaus",
       "stand unter einem Baumhaus", "stand unter dem Baumhaus", "Niemand stand unter einem Baumhaus.",
       _BAUMHAUS),
    # Prater (Fall 22)
    _o("Rr", "Riesenrad", False, "einem Riesenrad", "dem Riesenrad", icon=_RIESENRAD),
    _o("Kr", "Kettenkarussell", False, "einem Kettenkarussell", "dem Kettenkarussell",
       icon=_KETTENKARUSSELL),
    _o("Hb", "Hochschaubahn", False, "einer Hochschaubahn", "der Hochschaubahn", icon=_HOCHSCHAUBAHN),
    _o("Lk", "Lok", False, "einer Lok", "der Lok", icon=_LOK),
    _o("Bf", "Bierfass", False, "einem Bierfass", "dem Bierfass", icon=_BIERFASS),
    _o("Au", "Autoscooter", True, "einem Autoscooter", "dem Autoscooter",
       "saß in einem Autoscooter", "saß im Autoscooter", "Niemand saß in einem Autoscooter.",
       _AUTOSCOOTER),
    _o("Wg", "Waggon", True, "einem Waggon", "dem Waggon",
       "saß in einem Waggon", "saß im Waggon", "Niemand saß in einem Waggon.", _WAGGON),
    # Kölner Dom (Fall 23)
    _o("Ds", "Dreikönigenschrein", False, "einem Dreikönigenschrein", "dem Dreikönigenschrein",
       icon=_DREIKOENIGENSCHREIN),
    _o("Al", "Altar", False, "einem Altar", "dem Altar", icon=_ALTAR),
    _o("Sl", "Säule", False, "einer Säule", "der Säule", icon=_SAEULE),
    _o("Og", "Orgel", False, "einer Orgel", "der Orgel", icon=_ORGEL),
    _o("Bc", "Beichtstuhl", True, "einem Beichtstuhl", "dem Beichtstuhl",
       "saß in einem Beichtstuhl", "saß im Beichtstuhl", "Niemand saß in einem Beichtstuhl.",
       _BEICHTSTUHL),
    # Christkindlmarkt (Fall 24)
    _o("Ei", "Eisstock", False, "einem Eisstock", "dem Eisstock", icon=_EISSTOCK),
    _o("Mb", "Maronibrater", False, "einem Maronibrater", "dem Maronibrater", icon=_MARONIBRATER),
    _o("Rs", "Ringelspiel", False, "einem Ringelspiel", "dem Ringelspiel", icon=_RINGELSPIEL),
    _o("Ht", "Hütte", False, "einer Hütte", "der Hütte", icon=_HUETTE),
]}

# Diese Gegenstände dürfen 1 oder 2 Felder groß sein
for _k, _breit in {"Be": _BETT2, "So": _SOFA2, "Ti": _TISCH2, "Te": _TEPPICH2,
                 "Bw": _BADEWANNE2}.items():
    KATALOG[_k] = replace(KATALOG[_k], icon2=_breit)


def eigenes_objekt(kuerzel: str, name: str, genus: str = "m", besetzbar: bool = False,
                   verb: str = "stand auf") -> Objekt:
    """Gegenstand, der nur in einem Fall vorkommt (Tabelle [gegenstaende]).

    genus: "m" (der), "f" (die) oder "n" (das)
    verb:  wie man darauf/darin ist, z. B. "saß auf", "lag in", "stand an"
    Bis ein eigenes Icon gezeichnet ist, zeigt der Plan das Kürzel.
    """
    weiblich = genus == "f"
    unbest = "einer" if weiblich else "einem"
    best = "der" if weiblich else "dem"
    auf_unbest = auf_best = None
    if besetzbar:
        auf_unbest = f"{verb} {unbest} {name}"
        auf_best = f"{verb} {best} {name}"
        if not weiblich:   # in dem -> im, an dem -> am
            auf_best = auf_best.replace(" in dem ", " im ").replace(" an dem ", " am ")
    icon = (f'<rect class="f" x="8" y="8" width="84" height="84" rx="14"/>'
            f'<text x="50" y="63" text-anchor="middle" font-size="40" '
            f'font-family="sans-serif" fill="#231d17">{kuerzel}</text>')
    return Objekt(kuerzel, name, besetzbar, f"{unbest} {name}", f"{best} {name}",
                  auf_unbest, auf_best, None, icon)
