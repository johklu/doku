// Erzeugt umschlag/europa.json: Kartenpfade (mm) und Orte für die Rückseite.
// Aufruf: NODE_PATH=<ordner mit world-atlas, topojson-client, d3-geo> node umschlag/karte.cjs
const fs = require("fs");
const path = require("path");
const topo = require("topojson-client");
const d3 = require("d3-geo");
const welt = require("world-atlas/countries-50m.json");

const B = 172, H = 196;                       // Kartenfläche in mm
const laender = topo.feature(welt, welt.objects.countries);
const grenzen = topo.mesh(welt, welt.objects.countries, (a, b) => a !== b);
const proj = d3.geoConicConformal().rotate([-12.5, 0]).parallels([42, 54]).clipExtent([[-4, -4], [B + 4, H + 4]])
  .fitExtent([[6, 6], [B - 6, H - 6]], { type: "MultiPoint",
    coordinates: [[3.5, 54.6], [22.5, 54.6], [3.5, 40.6], [22.5, 40.6]] });
const pfad = d3.geoPath(proj).digits(2);
const BESUCHT = new Set(["276", "380", "499", "040", "756"]);
const ORTE = { koeln: [6.96, 50.94], berlin: [13.40, 52.52], wien: [16.37, 48.21],
  graubuenden: [9.53, 46.80], suedtirol: [11.88, 46.56], kolasin: [19.52, 42.82], salzburg: [13.04, 47.80] };

const raster = d3.geoGraticule().step([5, 5])();
const aus = {
  breite: B, hoehe: H,
  land: laender.features.filter(f => !BESUCHT.has(f.id)).map(f => pfad(f)).filter(Boolean).join(""),
  besucht: laender.features.filter(f => BESUCHT.has(f.id)).map(f => pfad(f)).join(""),
  grenzen: pfad(grenzen),
  raster: pfad(raster),
  orte: Object.fromEntries(Object.entries(ORTE).map(([k, v]) => [k, proj(v).map(z => +z.toFixed(2))])),
};
fs.writeFileSync(path.join(__dirname, "europa.json"), JSON.stringify(aus));
console.log(aus.orte, (JSON.stringify(aus).length / 1024).toFixed(0) + " KB");
