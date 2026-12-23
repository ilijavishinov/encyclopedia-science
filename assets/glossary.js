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

  G("force|forces", "A push or a pull on an object, with a size (in newtons) and a direction. A net force changes how the object moves.", "newtons-second-law");
  G("net force|resultant force", "The vector sum of all the forces acting on an object. It alone decides the acceleration: a = F/m.", "newtons-second-law");
  G("mass", "How much matter an object has and how hard it is to speed up or slow down, in kilograms. It is the same everywhere, unlike weight.", "newtons-second-law");
  G("inertia", "The tendency of an object to keep its velocity, moving or at rest, unless a net force acts. Mass measures it.", "newtons-second-law");
  G("Newton's second law|second law of motion", "The net force on an object equals its mass times its acceleration, F = ma, and the acceleration points along the net force.", "newtons-second-law");
  G("Newton's first law|first law of motion|law of inertia", "With no net force, an object stays at rest or keeps moving in a straight line at constant speed.", "newtons-second-law");
  G("weight", "The pull of gravity on an object: its mass times g, in newtons. About 9.81 N per kilogram at Earth's surface.", "newtons-second-law");
  G("free-body diagram", "A sketch of one object with every force acting on it drawn as an arrow, used to find the net force.", "newtons-second-law");
  G("inertial frame|inertial frame of reference", "A viewpoint that is not itself accelerating; Newton's laws hold in their simple form only there.", "newtons-second-law");

  G("energy", "The capacity to make things move or change, in joules. It comes in many forms (motion, height, heat, chemical, electrical) and its total never changes.", "energy-conservation");
  G("potential energy|gravitational potential energy", "Energy stored by position: lifting a mass m by a height h stores m g h. Only changes in it matter, so the zero level is a free choice.", "energy-conservation");
  G("kinetic energy", "The energy of motion, one half of mass times speed squared. Twice the speed means four times the kinetic energy.", "energy-conservation");
  G("thermal energy", "Energy of the random jiggling of atoms and molecules, felt as warmth. Friction turns motion into thermal energy.", "energy-conservation");
  G("conservation of energy|energy conservation|law of conservation of energy", "Energy can change from one form to another but is never created or destroyed: in a closed system the total stays the same.", "energy-conservation");
  G("vis viva|living force", "Leibniz's name (1686) for mass times speed squared, the forerunner of kinetic energy (which is half of it).", "energy-conservation");
  G("mechanical equivalent of heat", "How much mechanical work produces a given amount of heat; Joule measured it in the 1840s. Today 1 calorie = 4.184 J.", "energy-conservation");
  G("friction", "A force between touching surfaces that opposes their sliding; it turns kinetic energy into thermal energy.", "energy-conservation");
  G("normal force", "The push of a surface on an object, at right angles to the surface. On a curved track it also supplies the force that bends the path.", "energy-conservation");
  G("Runge–Kutta method|RK4|Runge-Kutta", "A standard way to step a motion forward in time: it samples the rates of change four times per step and combines them, very accurate for its effort.", "energy-conservation");

  G("momentum|linear momentum", "Mass times velocity, in kg m/s. It has a direction, and in a closed system its total never changes.", "momentum-collisions");
  G("conservation of momentum|momentum conservation", "In a closed system, with no outside force, the total momentum stays the same, through any collision or explosion.", "momentum-collisions");
  G("impulse", "Force times the time it acts, in newton seconds; it equals the change of momentum it causes.", "momentum-collisions");
  G("elastic collision|perfectly elastic collision", "A collision that keeps the total kinetic energy as well as the momentum; the bodies separate as fast as they approached.", "momentum-collisions");
  G("inelastic collision|perfectly inelastic collision", "A collision in which part of the kinetic energy turns into heat, sound or deformation; in a perfectly inelastic one the bodies stick together.", "momentum-collisions");
  G("coefficient of restitution", "Speed of separation divided by speed of approach in a collision: 1 for perfectly elastic, 0 when the bodies stick together.", "momentum-collisions");
  G("isolated system", "A group of bodies on which no outside force (or no net outside force) acts, so that their total momentum is conserved.", "momentum-collisions");
  G("centre of mass|center of mass", "The mass-weighted average position of a group of bodies; with no outside force it moves at a constant velocity, even through collisions.", "momentum-collisions");
  G("Newton's third law|third law of motion", "When one body pushes on another, the other pushes back with a force of the same size in the opposite direction.", "momentum-collisions");

  G("gravitational constant|Newtonian constant of gravitation", "The constant G in Newton's law of gravitation, 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA 2022); first measured through Cavendish's experiment of 1798.", "universal-gravitation");
  G("law of universal gravitation|Newton's law of gravitation|universal gravitation", "Every two masses attract each other with a force G m₁ m₂ / r², proportional to both masses and inversely proportional to the square of their distance.", "universal-gravitation");
  G("inverse-square law|inverse square law|inverse square", "A rule where an effect falls off with the square of the distance: twice as far gives a quarter, three times as far a ninth.", "universal-gravitation");
  G("gravitational acceleration|acceleration due to gravity", "The acceleration of a freely falling body, g = GM/R² at a planet's surface: 9.81 m/s² on Earth (9.82 mean, 9.78 at the equator, 9.83 at the poles).", "universal-gravitation");
  G("torsion balance", "An instrument that measures tiny forces by how much they twist a thin hanging wire; Cavendish used one to measure gravity between lead balls.", "universal-gravitation");
  G("free fall", "Motion under gravity alone. Objects in free fall feel weightless, including astronauts orbiting the Earth.", "universal-gravitation");
  G("weightlessness|weightless", "The feeling of having no weight, felt in free fall: gravity still acts, but nothing pushes back on you.", "universal-gravitation");

  window.GLOSSARY = out;
})();
