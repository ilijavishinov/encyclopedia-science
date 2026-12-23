/* Glossary of technical terms. lib.js loads this file and underlines the first occurrence of each
 * term in every paragraph of a lesson; hovering (or tapping) shows the definition and a link to the page
 * that covers the concept (if any). Add terms with tools/add_glossary.py, change them with tools/edit_glossary.py.
 * G("name|alias|alias", "plain-language definition", "page-slug")
 * Plurals ("…s", "…es", "…ies") are matched automatically. ALL-CAPS acronyms and one-word names with
 * capitals inside (pH, LiDAR) match only in exactly that spelling. */
(function () {
  const out = [];
  const G = (names, def, slug) => out.push({ names: names.split("|"), def, slug: slug || "" });

  G("SI|International System of Units|SI unit", "The International System of Units: the worldwide agreed set of units (metre, kilogram, second and four more) from which all other units are built.", "si-units");
  G("base unit|base units", "One of the seven SI units every other unit is built from: second, metre, kilogram, ampere, kelvin, mole and candela.", "si-units");
  G("derived unit", "A unit built by multiplying and dividing base units, such as metres per second for speed or the newton (kg·m/s²) for force.", "si-units");
  G("SI prefix|unit prefix", "A word or letter in front of a unit that multiplies it by a power of ten, such as kilo (k, a thousand) or micro (µ, a millionth).", "si-units");
  G("newton", "The SI unit of force: the force that changes the speed of one kilogram by one metre per second every second (1 N = 1 kg·m/s²).", "si-units");
  G("joule", "The SI unit of energy and work: one newton pushing through one metre (1 J = 1 N·m).", "si-units");
  G("watt", "The SI unit of power: one joule per second.", "si-units");
  G("kelvin", "The SI unit of temperature. A step of one kelvin is the same size as one degree Celsius, but the scale starts at absolute zero (0 K = −273.15 °C).", "si-units");
  G("ampere", "The SI unit of electric current: about 6.24 × 10¹⁸ elementary charges passing a point each second.", "si-units");
  G("candela", "The SI unit of luminous intensity: how bright a light source looks to the human eye in a given direction.", "si-units");
  G("defining constant|defining constants", "One of the seven constants of nature (such as the speed of light) whose values were fixed exactly in 2019 to define the SI units.", "si-units");
  G("order of magnitude|orders of magnitude", "A factor of ten. Two quantities differ by three orders of magnitude when one is about a thousand times the other.", "si-units");

  G("vector|vectors", "A quantity that has both a size and a direction, such as a displacement, a velocity or a force; drawn as an arrow.", "vectors");
  G("scalar|scalars", "A quantity fully described by one number with a unit, with no direction: mass, time, temperature, energy.", "vectors");
  G("magnitude", "The size of a vector: the length of its arrow, always zero or positive, in the vector's unit.", "vectors");
  G("component|components", "The part of a vector along one axis: its shadow on the x axis (x component) or the y axis (y component). Components can be negative.", "vectors");
  G("displacement", "The straight-line change of position from start to finish, with its direction; not the same as the distance travelled along the path.", "vectors");
  G("resultant", "The single vector that has the same effect as several vectors together: their sum.", "vectors");
  G("triangle inequality", "The rule that one side of a triangle is never longer than the other two together; for vectors, the length of a sum is at most the sum of the lengths.", "vectors");

  G("velocity", "How fast something moves and in which direction: the change in position per unit time, a vector (m/s).", "motion-graphs");
  G("acceleration", "How fast the velocity changes: the change in velocity per unit time (m/s²). It can mean speeding up, slowing down or turning.", "motion-graphs");
  G("distance travelled", "The total length of path covered, always positive, whatever the direction; compare displacement.", "motion-graphs");
  G("tangent line|tangent", "A straight line that just touches a curve at one point and has the same steepness there; its slope is the curve's rate of change at that moment.", "motion-graphs");
  G("slope|gradient", "The steepness of a graph: how much it rises divided by how far it runs. On an x–t graph the slope is the velocity.", "motion-graphs");
  G("mean speed theorem|Merton rule", "A body that speeds up uniformly covers the same distance as one that moves all the time at the average of its start and end speeds (Oxford, 1330s).", "motion-graphs");

  G("constant acceleration|uniform acceleration", "Motion in which the velocity changes by the same amount every second; the velocity–time graph is a straight line.", "constant-acceleration");
  G("kinematic equations|equations of motion|suvat equations", "The four equations linking displacement, initial and final velocity, acceleration and time for motion with constant acceleration.", "constant-acceleration");
  G("braking distance", "How far a vehicle travels from the moment the brakes act until it stops; for constant deceleration it grows with the square of the speed.", "constant-acceleration");
  G("velocity Verlet", "A simple, stable way to step a motion forward in time: update the position with the current velocity and acceleration, then update the velocity.", "constant-acceleration");

  G("projectile", "Any object that flies freely after being thrown or launched, moved only by gravity (and air resistance, if it is not ignored).", "projectile-motion");
  G("trajectory", "The path an object follows through space.", "projectile-motion");
  G("parabola", "The U-shaped curve of a quadratic function; the path of a projectile without air resistance.", "projectile-motion");
  G("range", "The horizontal distance from the launch point to where a projectile lands.", "projectile-motion");
  G("time of flight|flight time", "How long a projectile stays in the air, from launch until it lands.", "projectile-motion");
  G("air resistance", "The force the air exerts against an object moving through it; it grows quickly with speed.", "projectile-motion");

  window.GLOSSARY = out;
})();
