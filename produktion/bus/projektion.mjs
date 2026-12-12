import {geoMercator} from "d3-geo";
import {writeFileSync} from "node:fs";
// EPSG:3857 metres use the Web Mercator sphere, radius 6378137 m.
const project = geoMercator().scale(6378137*3200/53200).center([-122.917,49.034]).translate([1600,2500]);
const geo = {
  start:[-123.073,48.9865], school:[-122.740,48.988],
  boundary:[-123.067,49.0], crossing:[-122.756,49.0],
  coast:[-123.03,49.0],water:[-122.916,49.026]
};
let points=Object.fromEntries(Object.entries(geo).map(([k,p])=>[k,project(p)]));
console.log(points);
writeFileSync(new URL("../../build/punkte.json",import.meta.url),JSON.stringify(points,null,2));
