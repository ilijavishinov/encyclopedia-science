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
  G("watt", "The SI unit of power: one joule per second.", "power-efficiency");
  G("kelvin", "The SI unit of temperature. A step of one kelvin is the same size as one degree Celsius, but the scale starts at absolute zero (0 K = −273.15 °C).", "si-units");
  G("ampere", "The SI unit of electric current: about 6.24 × 10¹⁸ elementary charges passing a point each second.", "si-units");
  G("candela", "The SI unit of luminous intensity: how bright a light source looks to the human eye in a given direction.", "si-units");
  G("defining constant|defining constants", "One of the seven constants of nature (such as the speed of light) whose values were fixed exactly in 2019 to define the SI units.", "si-units");
  G("order of magnitude|orders of magnitude", "A factor of ten. Two quantities differ by three orders of magnitude when one is about a thousand times the other.", "scientific-notation");

  G("vector|vectors", "A quantity that has both a size and a direction, such as a displacement, a velocity or a force; drawn as an arrow.", "vectors");
  G("scalar|scalars", "A quantity fully described by one number with a unit, with no direction: mass, time, temperature, energy.", "vectors");
  G("magnitude", "The size of a vector: the length of its arrow, always zero or positive, in the vector's unit.", "vectors");
  G("component|components", "The part of a vector along one axis: its shadow on the x axis (x component) or the y axis (y component). Components can be negative.", "vectors");
  G("displacement", "The straight-line change of position from start to finish, with its direction; not the same as the distance travelled along the path.", "position-velocity");
  G("resultant", "The single vector that has the same effect as several vectors together: their sum.", "vectors");
  G("triangle inequality", "The rule that one side of a triangle is never longer than the other two together; for vectors, the length of a sum is at most the sum of the lengths.", "vectors");

  G("velocity", "How fast something moves and in which direction: the change in position per unit time, a vector (m/s).", "position-velocity");
  G("acceleration", "How fast the velocity changes: the change in velocity per unit time (m/s²). It can mean speeding up, slowing down or turning.", "constant-acceleration");
  G("distance travelled", "The total length of path covered, always positive, whatever the direction; compare displacement.", "position-velocity");
  G("tangent line|tangent", "A straight line that just touches a curve at one point and has the same steepness there; its slope is the curve's rate of change at that moment.", "graphs-slopes-areas");
  G("slope|gradient", "The steepness of a graph: how much it rises divided by how far it runs. On an x–t graph the slope is the velocity.", "graphs-slopes-areas");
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
  G("air resistance", "The force the air exerts against an object moving through it; it grows quickly with speed.", "drag-terminal-velocity");

  G("force|forces", "A push or a pull on an object, with a size (in newtons) and a direction. A net force changes how the object moves.", "newtons-second-law");
  G("net force|resultant force", "The vector sum of all the forces acting on an object. It alone decides the acceleration: a = F/m.", "newtons-second-law");
  G("mass", "How much matter an object has and how hard it is to speed up or slow down, in kilograms. It is the same everywhere, unlike weight.", "newtons-second-law");
  G("inertia", "The tendency of an object to keep its velocity, moving or at rest, unless a net force acts. Mass measures it.", "inertia");
  G("Newton's second law|second law of motion", "The net force on an object equals its mass times its acceleration, F = ma, and the acceleration points along the net force.", "newtons-second-law");
  G("Newton's first law|first law of motion|law of inertia", "With no net force, an object stays at rest or keeps moving in a straight line at constant speed.", "inertia");
  G("weight", "The pull of gravity on an object: its mass times g, in newtons. About 9.81 N per kilogram at Earth's surface.", "free-body-diagrams");
  G("free-body diagram", "A sketch of one object with every force acting on it drawn as an arrow, used to find the net force.", "free-body-diagrams");
  G("inertial frame|inertial frame of reference", "A viewpoint that is not itself accelerating; Newton's laws hold in their simple form only there.", "inertia");

  G("energy", "The capacity to make things move or change, in joules. It comes in many forms (motion, height, heat, chemical, electrical) and its total never changes.", "energy-conservation");
  G("potential energy|gravitational potential energy", "Energy stored by position: lifting a mass m by a height h stores m g h. Only changes in it matter, so the zero level is a free choice.", "energy-conservation");
  G("kinetic energy", "The energy of motion, one half of mass times speed squared. Twice the speed means four times the kinetic energy.", "work-energy-theorem");
  G("thermal energy", "Energy of the random jiggling of atoms and molecules, felt as warmth. Friction turns motion into thermal energy.", "energy-conservation");
  G("conservation of energy|energy conservation|law of conservation of energy", "Energy can change from one form to another but is never created or destroyed: in a closed system the total stays the same.", "energy-conservation");
  G("vis viva|living force", "Leibniz's name (1686) for mass times speed squared, the forerunner of kinetic energy (which is half of it).", "work-energy-theorem");
  G("mechanical equivalent of heat", "How much mechanical work produces a given amount of heat; Joule measured it in the 1840s. Today 1 calorie = 4.184 J.", "energy-conservation");
  G("friction", "A force between touching surfaces that opposes their sliding; it turns kinetic energy into thermal energy.", "friction");
  G("normal force", "The push of a surface on an object, at right angles to the surface. On a curved track it also supplies the force that bends the path.", "free-body-diagrams");
  G("Runge–Kutta method|RK4|Runge-Kutta", "A standard way to step a motion forward in time: it samples the rates of change four times per step and combines them, very accurate for its effort.", "energy-conservation");

  G("momentum|linear momentum", "Mass times velocity, in kg m/s. It has a direction, and in a closed system its total never changes.", "momentum-impulse");
  G("conservation of momentum|momentum conservation", "In a closed system, with no outside force, the total momentum stays the same, through any collision or explosion.", "momentum-collisions");
  G("impulse", "Force times the time it acts, in newton seconds; it equals the change of momentum it causes.", "momentum-impulse");
  G("elastic collision|perfectly elastic collision", "A collision that keeps the total kinetic energy as well as the momentum; the bodies separate as fast as they approached.", "momentum-collisions");
  G("inelastic collision|perfectly inelastic collision", "A collision in which part of the kinetic energy turns into heat, sound or deformation; in a perfectly inelastic one the bodies stick together.", "momentum-collisions");
  G("coefficient of restitution", "Speed of separation divided by speed of approach in a collision: 1 for perfectly elastic, 0 when the bodies stick together.", "momentum-collisions");
  G("isolated system", "A group of bodies on which no outside force (or no net outside force) acts, so that their total momentum is conserved.", "momentum-collisions");
  G("centre of mass|center of mass", "The mass-weighted average position of an object or a group of bodies. It moves as if all the mass were there and all the outside forces acted on it; with none, its velocity never changes.", "centre-of-mass");
  G("Newton's third law|third law of motion", "When one body pushes on another, the other pushes back with a force of the same size in the opposite direction.", "newtons-third-law");

  G("gravitational constant|Newtonian constant of gravitation", "The constant G in Newton's law of gravitation, 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA 2022); first measured through Cavendish's experiment of 1798.", "universal-gravitation");
  G("law of universal gravitation|Newton's law of gravitation|universal gravitation", "Every two masses attract each other with a force G m₁ m₂ / r², proportional to both masses and inversely proportional to the square of their distance.", "universal-gravitation");
  G("inverse-square law|inverse square law|inverse square", "A rule where an effect falls off with the square of the distance: twice as far gives a quarter, three times as far a ninth.", "scaling-laws");
  G("gravitational acceleration|acceleration due to gravity", "The acceleration of a freely falling body, g = GM/R² at a planet's surface: 9.81 m/s² on Earth (9.82 mean, 9.78 at the equator, 9.83 at the poles).", "universal-gravitation");
  G("torsion balance", "An instrument that measures tiny forces by how much they twist a thin hanging wire; Cavendish used one to measure gravity between lead balls.", "universal-gravitation");
  G("free fall", "Motion under gravity alone. Objects in free fall feel weightless, including astronauts orbiting the Earth.", "free-fall");
  G("weightlessness|weightless", "The feeling of having no weight, felt in free fall: gravity still acts, but nothing pushes back on you.", "universal-gravitation");

  G("simple harmonic motion|SHM|harmonic oscillator", "Back-and-forth motion in which the acceleration is proportional to the displacement from the middle and points back towards it; the position follows a sine curve and the period does not depend on the amplitude.", "simple-harmonic-motion");
  G("Hooke's law", "A spring's force is proportional to its stretch or compression, F = −kx, as long as it is not stretched too far.", "springs-hookes-law");
  G("spring constant|spring stiffness", "The force needed per metre of stretch of a spring (N/m): a large value means a stiff spring.", "springs-hookes-law");
  G("restoring force", "A force that always pulls a displaced object back towards its resting position.", "simple-harmonic-motion");
  G("amplitude", "The largest displacement from the middle in an oscillation or a wave.", "simple-harmonic-motion");
  G("period of oscillation|oscillation period", "The time of one full back-and-forth cycle, in seconds.", "simple-harmonic-motion");
  G("frequency", "How many full cycles happen per second, measured in hertz; one divided by the period.", "simple-harmonic-motion");
  G("hertz", "The SI unit of frequency: one cycle per second (Hz).", "simple-harmonic-motion");
  G("angular frequency", "The rate of an oscillation in radians per second, ω = 2π times the frequency.", "simple-harmonic-motion");
  G("reference circle", "A point moving steadily round a circle whose shadow on a line moves in simple harmonic motion.", "simple-harmonic-motion");
  G("isochronism|isochronous", "Keeping the same period whatever the size of the swing, the property that makes springs and small pendulum swings good timekeepers.", "pendulum");
  G("balance spring|hairspring", "The fine coiled spring that makes the balance wheel of a mechanical watch swing back and forth at a steady rate.", "simple-harmonic-motion");

  G("wave|travelling wave|traveling wave", "A disturbance that moves through a material or a field, carrying energy and a pattern from place to place while each part only moves back and forth around its home.", "traveling-waves");
  G("wavelength", "The distance from one crest of a wave to the next (or between any two matching points), in metres.", "traveling-waves");
  G("wave speed", "How fast the pattern of a wave moves along; on a rope it is set by the tension and the mass per metre, not by the hand.", "traveling-waves");
  G("transverse wave|transverse", "A wave in which the material moves across the direction the wave travels, like a shaken rope or light.", "traveling-waves");
  G("longitudinal wave|longitudinal", "A wave in which the material moves back and forth along the direction the wave travels, like sound or a pushed spring.", "traveling-waves");
  G("tension", "The pulling force along a stretched rope, string or cable, in newtons.", "free-body-diagrams");
  G("mass per unit length|linear density", "The mass of one metre of a rope or string, in kilograms per metre (symbol μ).", "traveling-waves");
  G("crest|wave crest", "A highest point of a wave.", "traveling-waves");
  G("trough", "A lowest point of a wave.", "traveling-waves");
  G("rarefaction", "In a longitudinal wave, a region where the material is squeezed together (compression) or spread apart (rarefaction).", "sound-waves");
  G("wave equation", "The equation, written down by d'Alembert in 1747, whose solutions are shapes that travel unchanged at a fixed speed.", "traveling-waves");
  G("P wave|primary wave", "The fastest seismic wave: a longitudinal push-pull wave that travels through solids and liquids.", "traveling-waves");
  G("S wave|secondary wave", "A slower, transverse seismic wave; it cannot travel through liquids such as the Earth's outer core.", "traveling-waves");

  G("kinetic theory|kinetic theory of gases", "The explanation of gas pressure and temperature by the motion of countless molecules that fly freely and bounce off each other and the walls.", "kinetic-theory");
  G("pressure", "Force per unit area, measured in pascals (1 Pa = 1 N/m²); in a liquid it grows with depth, in a gas it comes from molecules hitting the walls.", "pressure-depth");
  G("pascal", "The SI unit of pressure: one newton per square metre (Pa). Air at sea level presses with about 101,325 Pa.", "pressure-depth");
  G("ideal gas law|ideal gas equation|equation of state of an ideal gas", "pV = NkT (or pV = nRT in moles): pressure times volume is proportional to the number of molecules and the absolute temperature.", "gas-laws");
  G("ideal gas|perfect gas", "A model gas whose molecules take up no room and do not attract each other; real gases behave like it at low density.", "kinetic-theory");
  G("Boltzmann constant", "The constant k = 1.380649 × 10⁻²³ J/K (exact in the SI) that converts a temperature into an energy per molecule.", "kinetic-theory");
  G("Avogadro constant|Avogadro's number", "The number of particles in one mole: exactly 6.02214076 × 10²³ per mole.", "mole");
  G("molar gas constant|gas constant|universal gas constant", "R = 8.314 J/(mol K): the Boltzmann constant times the Avogadro constant, used in pV = nRT.", "kinetic-theory");
  G("rms speed|root-mean-square speed", "The square root of the average squared speed of the molecules, √(3kT/m) for a gas; for argon at 300 K about 433 m/s.", "kinetic-theory");
  G("absolute temperature|thermodynamic temperature", "Temperature measured from absolute zero, in kelvins; for a gas it is proportional to the average kinetic energy of its molecules.", "kinetic-theory");
  G("Boyle's law", "At a fixed temperature, the pressure of a gas is inversely proportional to its volume: halve the volume and the pressure doubles.", "gas-laws");
  G("atomic mass unit|dalton", "The unit for the masses of atoms (u or Da), one twelfth of the mass of a carbon-12 atom: 1.66053906892 × 10⁻²⁷ kg (CODATA 2022).", "kinetic-theory");
  G("caloric|caloric theory", "The old idea, abandoned in the mid-1800s, that heat is an invisible fluid flowing from hot to cold bodies.", "kinetic-theory");
  G("real gas", "A gas whose molecules take up room and attract each other, so it deviates from the ideal gas law at high density or low temperature.", "kinetic-theory");

  G("first law of thermodynamics", "Energy is conserved: the heat put into a system equals the rise of its internal energy plus the work it does, Q = ΔU + W.", "first-law-thermodynamics");
  G("internal energy", "The total energy stored inside a body by the motion and interactions of its molecules (symbol U); for an ideal gas it depends only on the temperature.", "first-law-thermodynamics");
  G("molar heat capacity|heat capacity", "The heat needed to warm a body (or one mole of a substance) by one kelvin; for a gas it is larger at constant pressure than at constant volume.", "first-law-thermodynamics");
  G("monatomic|monatomic gas", "Made of single atoms (helium, neon, argon); such a gas stores energy only as motion, 3/2 RT per mole.", "first-law-thermodynamics");
  G("diatomic|diatomic gas", "Made of two-atom molecules (nitrogen, oxygen); they can also spin, so they store 5/2 RT per mole near room temperature.", "first-law-thermodynamics");
  G("isobaric|constant-pressure process", "A change in which the pressure stays the same, such as heating a gas under a freely moving loaded piston.", "pv-processes");
  G("isochoric|constant-volume process", "A change in which the volume stays the same, so the gas does no work.", "pv-processes");
  G("isotherm|isothermal", "A line of constant temperature on a pressure–volume diagram, or a change that keeps the temperature fixed.", "pv-processes");
  G("quasi-static|quasistatic", "So slow that the system stays in balance at every moment, with a well-defined pressure and temperature.", "pv-processes");
  G("p–V diagram|pV diagram|pressure–volume diagram", "A graph of pressure against volume; the area under the path of a gas is the work it does.", "pv-processes");
  G("perpetual motion machine", "A machine that would make energy from nothing (first kind) or turn heat completely into work in a cycle (second kind); both are impossible.", "first-law-thermodynamics");
  G("Mayer's relation", "For an ideal gas the molar heat capacities differ by the gas constant: C_p − C_V = R.", "first-law-thermodynamics");
  G("standard atmosphere", "A reference pressure of exactly 101,325 Pa, close to the average air pressure at sea level.", "pressure-depth");

  G("entropy", "A measure of how many microscopic arrangements (microstates) look the same from outside: S = k ln Ω. In heat terms, heat Q put in slowly at temperature T raises it by Q/T.", "entropy-second-law");
  G("second law of thermodynamics", "The entropy of an isolated system does not decrease; so heat flows by itself only from hot to cold, and no engine turns all its heat into work.", "entropy-second-law");
  G("microstate|microstates", "One complete microscopic arrangement of a system, such as which side each particle of a gas is on.", "entropy-second-law");
  G("macrostate", "What can be seen from outside (pressure, temperature, how many particles are on each side), shared by many microstates.", "entropy-second-law");
  G("Boltzmann entropy|Boltzmann's entropy formula", "S = k ln Ω: entropy is Boltzmann's constant times the natural logarithm of the number of microstates.", "entropy-second-law");
  G("binomial coefficient", "The number of ways to choose n things out of N, written C(N, n) or N!/(n!(N−n)!).", "entropy-second-law");
  G("free expansion", "A gas rushing into an empty space without pushing anything; its entropy rises by Nk ln 2 when its volume doubles.", "entropy-second-law");
  G("reversible process|reversible change", "An idealised change so slow and gentle that it could be run backwards; the total entropy stays the same.", "entropy-second-law");
  G("irreversible|irreversible process", "A change that does not run backwards by itself, such as a gas spreading or heat flowing from hot to cold; the total entropy rises.", "entropy-second-law");
  G("arrow of time", "The one-way direction of everyday processes (eggs break, ink spreads), explained by the rise of entropy from an improbable start.", "entropy-second-law");
  G("Shannon entropy|information entropy", "The same logarithmic count used to measure information, introduced by Claude Shannon in 1948.", "entropy-second-law");

  G("electric charge", "A property of particles that makes them push or pull each other electrically; it comes in two kinds, positive and negative, and is measured in coulombs (C).", "electric-charge");
  G("Coulomb's law", "The rule for the electric force between two charges: proportional to each charge and to one over the distance squared, repulsive for like charges and attractive for unlike ones.", "coulombs-law");
  G("Coulomb constant|Coulomb's constant", "The constant k = 1/(4πε₀) ≈ 8.988 × 10⁹ N·m²/C² in Coulomb's law.", "coulombs-law");
  G("vacuum permittivity|electric constant|permittivity of free space", "The constant ε₀ ≈ 8.854 × 10⁻¹² F/m that sets the strength of electric forces in empty space.", "coulombs-law");
  G("elementary charge", "The charge of one proton, 1.602176634 × 10⁻¹⁹ C exactly; an electron carries minus this amount.", "coulombs-law");
  G("electron|electrons", "A very light particle with negative elementary charge; electrons form the outer part of every atom and carry current in metals.", "coulombs-law");
  G("proton|protons", "A particle in the atomic nucleus with positive elementary charge and a mass 1836 times that of an electron.", "coulombs-law");

  G("electric current", "The amount of electric charge passing a point each second, measured in amperes (one ampere is one coulomb per second).", "ohms-law");
  G("voltage|potential difference", "The energy a source gives each coulomb of charge, or the energy each coulomb releases between two points; one volt is one joule per coulomb.", "electric-potential");
  G("resistance|electrical resistance", "How strongly a part of a circuit holds back current: voltage divided by current, measured in ohms (Ω).", "ohms-law");
  G("Ohm's law", "For many materials at a steady temperature, the current is proportional to the voltage: I = V/R.", "ohms-law");
  G("ohm", "The SI unit of resistance: one volt per ampere (Ω).", "ohms-law");
  G("resistivity", "The resistance of a material itself, independent of the wire's shape: a 1 m cube between opposite faces; in ohm-metres (Ω·m).", "ohms-law");
  G("drift speed|drift velocity", "The slow average speed at which free electrons move along a wire carrying a current, usually under a millimetre per second.", "ohms-law");
  G("free electron|free electrons|conduction electron", "An electron in a metal that is not tied to one atom and can wander through the whole crystal; these electrons carry the current.", "ohms-law");
  G("temperature coefficient of resistance|temperature coefficient", "The fractional rise in resistance per degree of warming; about 0.004 per kelvin for copper.", "ohms-law");
  G("non-ohmic", "Describes a component whose current is not proportional to the voltage, such as a lamp filament or a diode.", "ohms-law");
  G("conventional current", "The direction of current agreed on before electrons were known: from plus to minus outside the source, opposite to the electrons' drift.", "ohms-law");
  G("thermocouple", "Two different metals joined at two points; a temperature difference between the junctions produces a small, steady voltage.", "ohms-law");

  G("electromagnetic induction", "The production of a voltage in a circuit by a changing magnetic flux through it.", "faradays-law");
  G("Faraday's law|Faraday's law of induction", "The induced voltage in a coil equals minus the number of turns times the rate of change of the magnetic flux through each turn.", "faradays-law");
  G("Lenz's law", "The current induced by a changing magnetic flux always flows so that its own magnetic field opposes the change.", "faradays-law");
  G("magnetic flux|flux linkage", "The amount of magnetic field passing through a loop: field strength times area for a uniform perpendicular field; measured in webers (Wb).", "faradays-law");
  G("magnetic field", "The field around magnets and currents that pushes on other magnets and on moving charges; its strength is measured in tesla (T).", "faradays-law");
  G("tesla", "The SI unit of magnetic field strength; the Earth's field is about 50 microtesla.", "faradays-law");
  G("weber", "The SI unit of magnetic flux: one tesla through one square metre, equal to one volt-second.", "faradays-law");
  G("electromotive force|EMF", "The voltage produced by a source such as a battery, generator or changing magnetic flux, which can drive a current round a circuit.", "faradays-law");
  G("magnetic moment|magnetic dipole moment", "A measure of a magnet's strength and direction, in A·m²; a small magnet acts like a tiny current loop with this moment.", "faradays-law");
  G("vacuum permeability|magnetic constant", "The constant μ₀ ≈ 1.2566 × 10⁻⁶ N/A² that sets the strength of magnetic forces in empty space.", "faradays-law");

  G("interference", "The adding up of two or more overlapping waves: where crests meet crests they reinforce, where crests meet troughs they cancel.", "superposition");
  G("interference fringe|fringe|fringes", "One of the alternating bright and dark bands produced where two waves interfere.", "double-slit");
  G("path difference", "The difference in the distances two waves travel to reach the same point; it decides whether they arrive in step or out of step.", "double-slit");
  G("diffraction", "The spreading of a wave as it passes through an opening or around an edge, strongest when the opening is close to the wavelength in size.", "double-slit");
  G("coherent|coherence", "Describes waves that keep a fixed phase relation, such as light from one laser split in two; only coherent waves make steady fringes.", "double-slit");
  G("constructive interference", "Overlapping waves arriving in step, so their crests add up to a larger wave.", "superposition");
  G("destructive interference", "Overlapping waves arriving half a wavelength out of step, so they cancel.", "superposition");
  G("order of a fringe|interference order", "The whole number m that counts bright fringes out from the central one: the path difference there is m wavelengths.", "double-slit");

  G("time dilation", "The slowing of a moving clock, as measured by an observer it moves past, by the Lorentz factor γ.", "time-dilation");
  G("length contraction|Lorentz contraction", "The shortening of a moving object, or a distance, along its direction of motion by the Lorentz factor γ.", "time-dilation");
  G("Lorentz factor", "γ = 1/√(1 − v²/c²): the factor by which moving clocks run slow and moving lengths shrink; 1 at rest, without limit near the speed of light.", "time-dilation");
  G("proper time", "The time shown by a clock that travels with the object, measured in its own rest frame.", "time-dilation");
  G("proper length", "The length of an object measured in the frame where it is at rest.", "time-dilation");
  G("speed of light", "The speed of light in empty space, c = 299 792 458 m/s exactly; the same for every observer moving steadily.", "time-dilation");
  G("special relativity|theory of special relativity", "Einstein's 1905 theory built on two principles: the laws of physics and the speed of light are the same for every steadily moving observer.", "time-dilation");
  G("light clock", "A thought-experiment clock in which a light pulse bounces between two mirrors, one tick per round trip.", "time-dilation");
  G("muon|muons", "An unstable heavier cousin of the electron (about 207 times its mass) that decays with a mean lifetime of 2.2 microseconds at rest.", "time-dilation");
  G("mean lifetime", "The average time an unstable particle survives before it decays; after one mean lifetime a fraction 1/e (about 37 percent) is left.", "time-dilation");
  G("light year|light-year", "The distance light travels in a Julian year, about 9.46 × 10¹⁵ m.", "time-dilation");
  G("twin paradox", "The puzzle that a travelling twin returns younger although each twin sees the other's clock run slow; it is resolved because only the traveller changes frame.", "time-dilation");

  G("rolling resistance", "The force that slows a rolling wheel or ball, mostly because the tyre and the ground squash a little and do not spring fully back.", "energy-conservation");

  G("photon|photons|light quantum|light quanta", "A packet of light energy. Light of frequency f is absorbed and emitted in whole photons of energy hf, never in fractions of one.", "photoelectric-effect");
  G("photoelectric effect|photoemission", "The release of electrons from a material when light falls on it; it happens only if each photon has more energy than the work function.", "photoelectric-effect");
  G("work function", "The least energy needed to pull one electron out through the surface of a material, typically 2 to 6 eV for metals.", "photoelectric-effect");
  G("threshold frequency|cut-off frequency", "The lowest frequency of light whose photons have enough energy to free electrons from a given surface: the work function divided by Planck's constant.", "photoelectric-effect");
  G("stopping voltage|stopping potential", "The reverse voltage that just stops the fastest photoelectrons; in volts it equals their maximum kinetic energy in electronvolts.", "photoelectric-effect");
  G("Planck constant|Planck's constant", "The constant h = 6.62607015 × 10⁻³⁴ J s (exact) that links a photon's energy to its frequency, E = hf; it sets the scale of all quantum effects.", "photoelectric-effect");
  G("electronvolt|electron volt|electronvolts", "A unit of energy: what one electron gains when it moves through a voltage of one volt, 1.602176634 × 10⁻¹⁹ J.", "photoelectric-effect");
  G("photoelectron|photoelectrons", "An electron knocked out of a material by a photon.", "photoelectric-effect");
  G("quantum efficiency", "The share of absorbed or incident photons that actually free an electron; well below 1 for clean metals.", "photoelectric-effect");
  G("photomultiplier|photomultiplier tube", "A vacuum tube that turns single photons into measurable pulses: a photon frees an electron, which is multiplied into millions by a chain of electrodes.", "photoelectric-effect");

  G("wavefunction|wave function|wavefunctions", "The wave ψ that describes a quantum particle; the square of its size, |ψ|², gives the probability of finding the particle at each place.", "particle-in-a-box");
  G("Schrödinger equation|Schrödinger's equation", "The basic equation of quantum mechanics (1926): it says how a particle's wavefunction curves and changes in time for a given potential energy, and which energies are allowed.", "particle-in-a-box");
  G("eigenfunction|eigenstate|energy eigenstate", "A wave that solves the Schrödinger equation for one allowed energy; its probability pattern does not change in time.", "particle-in-a-box");
  G("energy level|energy levels", "One of the allowed energies of a confined quantum system, such as an electron in an atom or in a box.", "particle-in-a-box");
  G("quantum number", "A whole number that labels an allowed state, such as n = 1, 2, 3 for the levels of a particle in a box or an atom.", "particle-in-a-box");
  G("zero-point energy", "The lowest energy a confined quantum particle can have; it is never zero, because a trapped wave must wiggle at least a little.", "particle-in-a-box");
  G("stationary state", "A state of a single energy level: its probability cloud stays the same for all time.", "particle-in-a-box");
  G("quantum superposition", "A mix of two or more quantum states at once; a mix of energy levels has a probability cloud that changes in time.", "particle-in-a-box");
  G("infinite square well|infinite potential well|particle in a box", "The simplest quantum model: a particle trapped between two walls it cannot enter, with energies proportional to n².", "particle-in-a-box");
  G("finite potential well|finite well", "A trap whose walls have a finite height; the wave leaks into the walls and only a limited number of levels are trapped.", "particle-in-a-box");
  G("quantum dot|quantum dots", "A semiconductor crystal a few nanometres across that traps electrons so tightly that its colour depends on its size.", "particle-in-a-box");
  G("reduced Planck constant|h-bar", "Planck's constant divided by 2π, ħ = 1.054571817 × 10⁻³⁴ J s.", "particle-in-a-box");
  G("probability density", "Probability per unit length (or volume): multiplied by a small length it gives the chance of finding the particle there.", "particle-in-a-box");
  G("femtosecond|femtoseconds", "One millionth of a billionth of a second, 10⁻¹⁵ s.", "si-units");

  G("Bohr model|Bohr atom", "Niels Bohr's 1913 picture of hydrogen: the electron can only be on certain levels and gives out or takes in light only when it jumps between them.", "bohr-hydrogen");
  G("Bohr radius", "The radius of the lowest Bohr orbit of hydrogen, a₀ = 5.29177210544 × 10⁻¹¹ m (CODATA 2022), the natural size of atoms.", "bohr-hydrogen");
  G("line spectrum|emission spectrum|emission line|spectral line|spectral lines", "Light made of a few sharp colours: each line comes from electrons jumping between two energy levels of an atom.", "bohr-hydrogen");
  G("absorption line|absorption lines|absorption spectrum", "A dark line in a spectrum where atoms have taken out photons whose energy matches one of their steps.", "bohr-hydrogen");
  G("Balmer series", "The lines of hydrogen from jumps down to level 2; four of them (656, 486, 434, 410 nm) are visible.", "bohr-hydrogen");
  G("Lyman series", "The ultraviolet lines of hydrogen from jumps down to the ground level, 121.6 nm and shorter.", "bohr-hydrogen");
  G("Paschen series", "The infrared lines of hydrogen from jumps down to level 3, 1876 nm and shorter.", "bohr-hydrogen");
  G("Rydberg constant|Rydberg formula", "The constant in the formula 1/λ = R (1/n_f² − 1/n_i²) for hydrogen's lines; R∞ = 10 973 731.568157 per metre (CODATA 2022).", "bohr-hydrogen");
  G("ground state|ground level", "The lowest energy level of an atom or other quantum system.", "bohr-hydrogen");
  G("excited state|excited level", "Any energy level above the ground state; an atom in it can drop down and emit a photon.", "bohr-hydrogen");
  G("ionisation energy|ionization energy", "The energy needed to remove an electron completely from an atom: 13.6 eV from hydrogen's ground state.", "bohr-hydrogen");
  G("principal quantum number", "The number n = 1, 2, 3, … that labels the energy levels of hydrogen.", "bohr-hydrogen");

  G("half-life|half-lives", "The time in which half of a sample is used up: half of the nuclei of a radioactive sample decay, or half of a reactant reacts. For radioactive decay and other first-order processes it is the same whatever the size or age of the sample.", "half-life");
  G("exponential decay", "A fall in which the amount shrinks in proportion to itself, so it is multiplied by the same factor in equal times.", "half-life");
  G("decay constant", "The probability per unit time that one unstable nucleus decays; the half-life is ln 2 divided by it.", "half-life");
  G("radioactivity|radioactive|radioactive decay", "The spontaneous change of an unstable atomic nucleus into another, giving out radiation (alpha or beta particles, gamma rays).", "half-life");
  G("nucleus|nuclei|atomic nucleus", "The tiny, dense centre of an atom, made of protons and neutrons, which holds almost all of its mass.", "nuclear-structure");
  G("radioactive activity", "The number of radioactive decays per second in a sample, measured in becquerels.", "half-life");
  G("becquerel", "The SI unit of radioactivity: one decay per second (Bq).", "half-life");
  G("curie", "An older unit of radioactivity, 3.7 × 10¹⁰ decays per second, about the activity of one gram of radium.", "half-life");
  G("radiocarbon dating|carbon dating|carbon-14 dating", "Finding the age of once-living material from how much of its carbon-14 (half-life 5700 years) has decayed.", "half-life");
  G("Geiger counter", "A detector that clicks for each ionising particle or gamma ray that passes through its gas-filled tube.", "half-life");

  G("periodic table|periodic table of the elements", "The chart of all chemical elements in order of atomic number, arranged in rows (periods) and columns (groups) so that elements in a column behave alike.", "periodic-table");
  G("atomic number", "The number of protons in an atom's nucleus, Z; it decides which element the atom is and its place in the periodic table.", "periodic-table");
  G("noble gas|noble gases", "The elements of group 18 (helium, neon, argon, krypton, xenon, radon): gases that hardly react, because their outer electron shells are full.", "periodic-table");
  G("alkali metal|alkali metals", "The soft, very reactive metals of group 1 (lithium, sodium, potassium, rubidium, caesium, francium).", "periodic-table");
  G("alkaline earth metal|alkaline earth metals", "The metals of group 2 (beryllium, magnesium, calcium, strontium, barium, radium).", "periodic-table");
  G("halogen|halogens", "The elements of group 17 (fluorine, chlorine, bromine, iodine, astatine), which take one electron to form salts.", "periodic-table");
  G("transition metal|transition metals", "The metals of groups 3 to 12, the wide middle block of the periodic table, such as iron, copper and gold.", "periodic-table");
  G("metalloid|metalloids", "An element between metals and non-metals in its properties, such as silicon or arsenic.", "periodic-table");
  G("lanthanide|lanthanides", "The 15 elements from lanthanum to lutetium, drawn as the first row underneath the periodic table.", "periodic-table");
  G("actinide|actinides", "The 15 elements from actinium to lawrencium, drawn as the second row underneath the periodic table; all are radioactive.", "periodic-table");
  G("standard atomic weight|atomic weight|relative atomic mass", "The average mass of an element's atoms in nature, in daltons, averaged over its isotopes (values from IUPAC's CIAAW).", "periodic-table");
  G("isotope|isotopes", "Atoms of the same element (same number of protons) with different numbers of neutrons, so different masses.", "atoms-isotopes");
  G("melting point", "The temperature at which a solid turns into a liquid (here at normal atmospheric pressure).", "periodic-table");
  G("boiling point", "The temperature at which a liquid boils into a gas at a given pressure (here normal atmospheric pressure, 101.325 kPa).", "periodic-table");
  G("sublimation|sublimes", "Turning straight from a solid into a gas without becoming liquid, as carbon and arsenic do at atmospheric pressure.", "periodic-table");
  G("s block|p block|d block|f block", "The four parts of the periodic table named after the kind of electron orbital (s, p, d, f) that fills along each part of a row.", "periodic-table");
  G("neutron|neutrons", "The uncharged particle in the atomic nucleus, slightly heavier than the proton.", "atoms-isotopes");

  G("orbital|orbitals|atomic orbital|atomic orbitals", "A standing-wave state of an electron in an atom, labelled by its quantum numbers; it holds at most two electrons and is a cloud of probability, not a path.", "electron-configuration");
  G("subshell|subshells", "The orbitals of one shell with the same type (s, p, d or f): 1, 3, 5 or 7 orbitals holding up to 2, 6, 10 or 14 electrons.", "electron-configuration");
  G("electron shell|electron shells", "All the orbitals with the same principal quantum number n; shell n holds up to 2n² electrons.", "electron-configuration");
  G("electron configuration|electron configurations|electronic configuration", "The list of which subshells of an atom hold how many electrons, such as iron's 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁶.", "electron-configuration");
  G("Pauli exclusion principle|Pauli principle|exclusion principle", "No two electrons in an atom can have all four quantum numbers the same, so one orbital holds at most two electrons, with opposite spins.", "electron-configuration");
  G("Aufbau principle|building-up principle", "The rule that an atom's electrons fill the lowest-energy free places first, one electron at a time.", "electron-configuration");
  G("Madelung rule|n + l rule", "The empirical filling order: subshells fill in order of increasing n + l, and for equal sums the smaller n first (4s before 3d).", "electron-configuration");
  G("Hund's rule|Hund's rules|Hund's first rule", "In a subshell, electrons occupy empty orbitals singly with parallel spins before any orbital takes a second electron.", "electron-configuration");
  G("electron spin|spin quantum number", "A built-in property of the electron with exactly two possible values along any direction, drawn as ↑ and ↓.", "electron-configuration");
  G("magnetic quantum number", "The number m_l, from −l to +l, that tells which orbital of a subshell an electron occupies.", "electron-configuration");
  G("angular momentum quantum number|azimuthal quantum number", "The number l (0, 1, 2, 3 for s, p, d, f) that gives an orbital's type and shape; it runs from 0 to n − 1.", "electron-configuration");
  G("noble-gas core|noble gas core", "The inner electrons of an atom that repeat the configuration of the previous noble gas, written in brackets, as in [Ar] 4s² 3d⁶.", "electron-configuration");
  G("valence electron|valence electrons", "The outer electrons of an atom, the ones that take part in chemical bonds.", "electron-configuration");
  G("unpaired electron|unpaired electrons", "An electron alone in its orbital; atoms and ions with unpaired electrons are pulled into a magnetic field.", "electron-configuration");

  G("chemical bond|chemical bonds", "The attraction that holds atoms together in a molecule or solid, made by electrons shared, transferred or pooled between them.", "chemical-bonds");
  G("covalent bond|covalent bonds|covalent", "A bond in which two atoms share a pair of electrons that sits between their nuclei.", "chemical-bonds");
  G("polar covalent bond|polar covalent|polar bond", "A covalent bond in which the shared electrons sit closer to the more electronegative atom, leaving small opposite charges at the two ends.", "chemical-bonds");
  G("ionic bond|ionic bonds", "The attraction between oppositely charged ions formed when one atom in effect hands electrons to another, as in sodium chloride.", "chemical-bonds");
  G("metallic bond|metallic bonding", "The bond in a metal: outer electrons leave their atoms and form a shared sea that holds a lattice of positive ions together.", "chemical-bonds");
  G("electronegativity|electronegativities", "A number for how strongly an atom in a bond pulls on the bonding electrons; on Pauling's scale from caesium (0.79) to fluorine (3.98).", "chemical-bonds");
  G("ion|ions", "An atom or group of atoms with more or fewer electrons than protons, so it carries an electric charge.", "chemical-bonds");
  G("cation|cations", "A positive ion: an atom that has lost electrons, such as Na⁺.", "chemical-bonds");
  G("anion|anions", "A negative ion: an atom that has gained electrons, such as Cl⁻.", "chemical-bonds");
  G("partial charge|partial charges", "A fraction of the elementary charge carried by an atom at one end of a polar bond, written δ+ or δ−.", "chemical-bonds");
  G("ionic character", "How far a bond is from equal sharing toward full transfer of the bonding electrons; Pauling estimated it as 1 − exp(−Δχ²/4).", "chemical-bonds");
  G("octet rule", "The bookkeeping rule that atoms of light elements tend to bond until they have eight outer electrons, the outer shell of a noble gas.", "chemical-bonds");
  G("bonding triangle|van Arkel–Ketelaar triangle|van Arkel-Ketelaar triangle", "A chart with the average electronegativity of two atoms across and their difference upwards; its corners are metallic, covalent and ionic bonding.", "chemical-bonds");
  G("bond dissociation energy|bond energy|bond energies", "The energy needed to break a particular bond and separate the two atoms.", "chemical-bonds");
  G("electron sea|sea of electrons", "The pooled outer electrons of a metal, free to move through the whole crystal.", "chemical-bonds");

  G("mole|moles", "The SI unit of amount of substance: exactly 6.022 140 76 × 10²³ particles (atoms, molecules, ions or whatever is counted).", "mole");
  G("molar mass|molar masses", "The mass of one mole of a substance, in grams per mole; numerically equal to its formula mass in daltons (water: 18.015 g/mol).", "mole");
  G("amount of substance", "The quantity measured in moles: how many particles a sample holds, counted in units of the Avogadro constant.", "mole");
  G("molar mass constant", "The constant M_u ≈ 1 g/mol that turns a relative formula mass into a molar mass; since 2019 it is measured, 1.000 000 001 05 × 10⁻³ kg/mol.", "mole");
  G("formula unit|formula units", "The smallest repeating group given by a formula of an ionic solid, such as one Na⁺ with one Cl⁻ for NaCl.", "mole");
  G("relative formula mass|relative molecular mass|molecular mass|formula mass", "The sum of the standard atomic weights of the atoms in a formula, a pure number (water: 18.015).", "mole");

  G("collision theory", "The model of reaction rates in which molecules react only when they collide with enough energy and in a suitable orientation.", "collision-theory");
  G("activation energy|activation energies", "The energy barrier a collision must overcome for a reaction to happen, usually given in kJ/mol.", "collision-theory");
  G("reaction rate|rate of reaction|reaction rates", "How fast reactants are used up or products made, for example in moles per litre per second.", "collision-theory");
  G("rate constant|rate constants", "The factor k in a rate law that sets how fast a reaction runs at given concentrations; it depends strongly on temperature.", "rate-laws");
  G("Arrhenius equation|Arrhenius law", "The rule k = A e^(−Ea/RT): a rate constant grows exponentially as the temperature rises, set by the activation energy Ea.", "arrhenius");
  G("pre-exponential factor|frequency factor", "The prefactor A in the Arrhenius equation: how often molecules meet in a reacting orientation.", "arrhenius");
  G("steric factor|orientation factor", "The fraction p of sufficiently energetic collisions in which the molecules hit each other the right way round to react.", "collision-theory");
  G("catalyst|catalysts", "A substance that speeds up a reaction by offering a path with a lower activation energy, without being used up.", "collision-theory");
  G("collision frequency|collision rate", "The number of collisions per second, for one molecule or between two kinds of molecules in a given volume.", "collision-theory");
  G("collision cross-section", "The target area for a collision between two molecules, π d² with d the distance between their centres at contact.", "collision-theory");
  G("reduced mass", "The combination μ = m₁m₂/(m₁ + m₂) that describes the relative motion of two colliding bodies.", "collision-theory");
  G("line of centres", "The straight line through the centres of two colliding molecules at the moment they touch.", "collision-theory");

  G("dynamic equilibrium", "The state of a reversible reaction in which the forward and reverse reactions still run but at equal rates, so the amounts no longer change.", "chemical-equilibrium");
  G("equilibrium constant", "The value K of the reaction quotient once equilibrium is reached: products over reactants, each concentration raised to its coefficient. It depends on temperature only.", "chemical-equilibrium");
  G("reaction quotient", "The same products-over-reactants ratio as the equilibrium constant, but taken at any moment. Below K the reaction runs forward, above K it runs back.", "chemical-equilibrium");
  G("law of mass action", "The rule that the rate of an elementary step is proportional to the concentrations of its reactants, which leads to a fixed ratio K at equilibrium (Guldberg and Waage, 1864).", "chemical-equilibrium");
  G("Le Chatelier's principle|Le Châtelier's principle", "A disturbed equilibrium shifts in the direction that partly undoes the disturbance, for example adding reactant makes more product.", "chemical-equilibrium");
  G("reversible reaction", "A chemical reaction that runs in both directions, reactants to products and products back to reactants.", "chemical-equilibrium");
  G("Gillespie algorithm|stochastic simulation algorithm", "A way to simulate reactions one molecular event at a time: draw a random waiting time from the total rate, then pick which reaction happens with probability proportional to its rate.", "chemical-equilibrium");

  G("pH", "A number that measures how acidic a water solution is: minus the power of ten of the hydronium concentration in mol/L. pH 7 is neutral at 25 °C, lower is acidic, higher is basic; one step is a factor of ten.", "ph-scale");
  G("pOH", "The same count as pH but for hydroxide: minus the power of ten of the hydroxide concentration. At 25 °C, pH + pOH = 14.", "ph-scale");
  G("hydronium ion|hydronium|oxonium ion", "H₃O⁺, a water molecule that has picked up an extra proton. It is what an acid's \"hydrogen ion\" really is in water.", "ph-scale");
  G("hydroxide ion|hydroxide", "OH⁻, an oxygen atom with one hydrogen and an extra electron, left behind when a water molecule loses a proton. Bases raise its concentration.", "ph-scale");
  G("self-ionisation of water|self-ionization of water|autoionisation of water|autoionization of water|autoprotolysis", "The reaction in which one water molecule hands a proton to another, making a hydronium and a hydroxide ion; it runs both ways and balances at a tiny level.", "ph-scale");
  G("ionic product of water|ion product of water|pKw", "Kw, the product of the hydronium and hydroxide concentrations in water at equilibrium: 1.0 × 10⁻¹⁴ at 25 °C (pKw = 14.00), larger in warm water.", "ph-scale");
  G("strong acid|strong acids", "An acid that gives up all its protons to water, such as hydrochloric acid: the hydronium concentration equals the amount of acid dissolved.", "ph-scale");
  G("strong base|strong bases", "A base that releases all its hydroxide in water, such as sodium hydroxide.", "ph-scale");
  G("neutral solution", "A water solution with equal concentrations of hydronium and hydroxide ions. Its pH is half of pKw: 7.00 at 25 °C but 6.13 at 100 °C.", "ph-scale");
  G("logarithmic scale|log scale", "A scale on which equal steps mean equal factors (often ten) rather than equal differences, used for quantities that range over many powers of ten.", "scientific-notation");
  G("pH meter", "An instrument that measures pH from the voltage of a glass electrode dipped in the solution, compared with a reference electrode.", "ph-scale");
  G("molar concentration|molarity", "The amount of a dissolved substance in moles per litre of solution (mol/L).", "ph-scale");
  G("activity coefficient|chemical activity|thermodynamic activity", "The correction for crowding between ions in real solutions: the activity is the concentration multiplied by an activity coefficient, close to 1 only in very dilute solutions. pH meters respond to activity.", "ph-scale");

  G("redox reaction|redox reactions|redox|oxidation–reduction|oxidation-reduction", "A reaction in which electrons move from one substance to another: one is oxidised (loses electrons) while the other is reduced (gains them).", "redox");
  G("oxidation|oxidised|oxidized", "The loss of electrons by an atom, ion or molecule; its oxidation number goes up. Originally: combining with oxygen.", "redox");
  G("oxidation state|oxidation states|oxidation number|oxidation numbers", "The charge an atom would carry if all its bonds to other elements were ionic: a bookkeeping number for following electrons in reactions (0 in elements, −2 for oxygen in most compounds).", "redox");
  G("oxidising agent|oxidizing agent|oxidising agents|oxidizing agents|oxidant", "A substance that takes electrons from another and is itself reduced, such as oxygen, chlorine or copper(II) ions.", "redox");
  G("reducing agent|reducing agents|reductant", "A substance that gives electrons to another and is itself oxidised, such as zinc metal, carbon or hydrogen.", "redox");
  G("half-equation|half-equations|half-reaction|half-reactions", "One side of a redox reaction written on its own, with the electrons shown, such as Zn → Zn²⁺ + 2e⁻. Adding the oxidation and reduction halves cancels the electrons.", "redox");
  G("reactivity series|activity series", "The list of metals in order of how easily they give up electrons: a metal pushes any metal below it out of solution.", "redox");
  G("standard electrode potential|standard reduction potential|standard potential|standard potentials|electrode potential", "The voltage E° of a metal and its ion (or another redox pair) measured against the standard hydrogen electrode at 25 °C and 1 mol/L; the higher it is, the more strongly the oxidised form takes electrons.", "galvanic-cells");
  G("spectator ion|spectator ions", "An ion that is present in a solution but does not change during the reaction, such as sulfate when zinc reacts with copper sulfate.", "redox");
  G("Faraday constant", "The charge of one mole of electrons: 96 485.332 C/mol, the Avogadro constant times the elementary charge.", "redox");
  G("displacement reaction|single displacement|single-displacement reaction|metal displacement", "A reaction in which a more reactive element pushes a less reactive one out of its compound, such as zinc taking the place of copper in copper sulfate.", "redox");
  G("phlogiston|phlogiston theory", "An 18th-century idea that burning materials give off a substance called phlogiston; Lavoisier replaced it by combination with oxygen.", "redox");

  G("functional group|functional groups", "A small group of atoms, such as –OH or –COOH, that gives an organic molecule its typical reactions and much of its physical behaviour.", "functional-groups");
  G("hydrocarbon|hydrocarbons", "A compound of carbon and hydrogen only, such as methane, propane or octane.", "functional-groups");
  G("alkane|alkanes", "A hydrocarbon with only single bonds, formula CₙH₂ₙ₊₂: methane, ethane, propane, butane…", "functional-groups");
  G("alcohol|alcohols", "An organic compound with an –OH group on a carbon atom, such as ethanol; names end in -ol.", "functional-groups");
  G("aldehyde|aldehydes", "An organic compound with a C=O group at the end of a carbon chain (–CHO), such as methanal; names end in -al.", "functional-groups");
  G("ketone|ketones", "An organic compound with a C=O group between two carbon atoms, such as propanone (acetone); names end in -one.", "functional-groups");
  G("carboxylic acid|carboxylic acids", "An organic acid with a –COOH group, such as ethanoic acid in vinegar; names end in -oic acid.", "functional-groups");
  G("amine|amines", "An organic compound with nitrogen bonded to carbon, such as –NH₂ in ethanamine; amines are weak bases and often smell fishy.", "functional-groups");
  G("hydroxyl group|hydroxyl", "The –OH group of alcohols and carboxylic acids, an oxygen atom bonded to a hydrogen atom and covalently to carbon (not a hydroxide ion).", "functional-groups");
  G("carbonyl group|carbonyl", "A carbon atom double-bonded to an oxygen atom, C=O, found in aldehydes, ketones, carboxylic acids and esters.", "functional-groups");
  G("carboxyl group|carboxyl", "The –COOH group: a carbonyl and a hydroxyl on the same carbon. It makes a molecule a carboxylic acid.", "functional-groups");
  G("amino group", "The –NH₂ group of amines and amino acids.", "functional-groups");
  G("homologous series", "A family of compounds with the same functional group, each member having one more CH₂ unit than the last, so properties change step by step.", "functional-groups");
  G("hydrogen bond|hydrogen bonds|hydrogen bonding", "A strong attraction between a hydrogen atom bonded to O, N or F (δ+) and a lone pair on another O, N or F atom (δ−). It holds water together and raises boiling points.", "functional-groups");
  G("dispersion force|dispersion forces|London dispersion force|London dispersion forces|London force", "The weak attraction between all molecules, caused by fleeting shifts of their electron clouds; it grows with molecular size.", "functional-groups");
  G("miscible|miscibility", "Able to mix in any proportion, like ethanol and water.", "functional-groups");
  G("organic chemistry|organic compound|organic compounds", "The chemistry of carbon compounds (apart from a few simple ones such as carbon dioxide and carbonates).", "functional-groups");

  G("nucleon|nucleons", "A proton or a neutron, the two kinds of particle that make up an atomic nucleus.", "nuclear-structure");
  G("nuclide|nuclides", "One particular kind of nucleus, fixed by its numbers of protons and neutrons, such as carbon-14 (6 protons, 8 neutrons).", "nuclear-structure");
  G("strong nuclear force|strong force|strong interaction|nuclear force", "The attraction between nucleons that holds a nucleus together; it beats the electric repulsion of protons at about 1 fm but fades within a few femtometres.", "nuclear-structure");
  G("weak force|weak interaction|weak nuclear force", "The fundamental interaction that can turn a neutron into a proton or back, which makes beta decay happen.", "nuclear-structure");
  G("beta decay|beta-minus decay|beta-plus decay|beta decays", "A radioactive decay that keeps the mass number: beta-minus turns a neutron into a proton and emits an electron and an antineutrino; beta-plus turns a proton into a neutron and emits a positron and a neutrino.", "nuclear-structure");
  G("electron capture", "A decay in which a proton-rich nucleus absorbs one of its atom's own electrons, turning a proton into a neutron and emitting a neutrino.", "nuclear-structure");
  G("alpha decay", "A radioactive decay in which a heavy nucleus emits an alpha particle (a helium-4 nucleus), lowering both its proton and neutron numbers by 2.", "nuclear-structure");
  G("alpha particle|alpha particles", "A helium-4 nucleus, two protons and two neutrons, as emitted in alpha decay; Rutherford used them to discover the nucleus.", "nuclear-structure");
  G("binding energy|binding energies|nuclear binding energy|binding energy per nucleon", "The energy needed to pull a bound system apart into its parts; for a nucleus, into free protons and neutrons. It equals the mass the nucleus lacks compared with its parts, times c².", "nuclear-structure");
  G("semi-empirical mass formula|liquid-drop model|liquid-drop formula|Weizsäcker formula", "Weizsäcker's 1935 formula for the binding energy of a nucleus from five terms (volume, surface, Coulomb, asymmetry, pairing) with coefficients fitted to measured masses.", "nuclear-structure");
  G("valley of stability|line of stability|band of stability", "The narrow band of stable nuclides on a chart of protons against neutrons: N ≈ Z for light nuclei, bending to more neutrons for heavy ones.", "nuclear-structure");
  G("drip line|drip lines|neutron drip line|proton drip line", "The limit beyond which a nucleus cannot hold one more neutron (or proton): the extra nucleon falls off at once.", "nuclear-structure");
  G("chart of nuclides|chart of the nuclides|Segrè chart", "A map of all nuclides with the neutron number on one axis and the proton number on the other.", "nuclear-structure");
  G("separation energy|neutron separation energy|proton separation energy", "The energy needed to remove one neutron (or one proton) from a nucleus; where it would be negative, the drip line is reached.", "nuclear-structure");
  G("magic number|magic numbers", "Numbers of protons or neutrons (2, 8, 20, 28, 50, 82, 126) that close a shell and make a nucleus extra stable.", "nuclear-structure");
  G("nuclear shell model|shell model", "The model in which protons and neutrons fill separate ladders of energy levels in the nucleus, like electrons in an atom; it explains the magic numbers.", "nuclear-structure");
  G("femtometre|femtometres|femtometer|femtometers", "One millionth of a billionth of a metre, 10⁻¹⁵ m, the size scale of nuclei (also called a fermi).", "nuclear-structure");
  G("pion|pions", "The lightest meson, predicted by Yukawa in 1935 as the carrier of the nuclear force and discovered in 1947.", "nuclear-structure");
  G("neutrino|neutrinos|antineutrino|antineutrinos", "A nearly massless, uncharged particle that barely interacts with matter; one is emitted in every beta decay.", "nuclear-structure");
  G("positron|positrons", "The antiparticle of the electron, with the same mass and the opposite charge; emitted in beta-plus decay.", "nuclear-structure");
  G("mass number", "The total number of protons and neutrons in a nucleus, A = Z + N; it is the number in a name like carbon-14.", "atoms-isotopes");
  G("natural abundance|natural abundances|isotopic abundance|isotopic abundances", "The share of an element's atoms in nature that belong to one isotope, such as 98.93 % carbon-12 and 1.07 % carbon-13.", "atoms-isotopes");
  G("mass spectrometer|mass spectrometers|mass spectrometry|mass spectrograph", "An instrument that separates charged atoms or molecules by mass and measures how much of each there is.", "atoms-isotopes");

  G("scientific notation|standard form|normalised scientific notation", "Writing a number as a front number between 1 and 10 times a power of ten, such as 1.5 × 10¹¹ for 150 000 000 000.", "scientific-notation");
  G("mantissa|significand", "The front number a in a × 10ⁿ, between 1 and 10 in scientific notation; its digits are the significant figures.", "scientific-notation");
  G("engineering notation", "Scientific notation with the exponent always a multiple of three, so that it matches an SI prefix: 47 × 10³ Ω is 47 kΩ.", "scientific-notation");
  G("E notation", "The way calculators and computers write scientific notation: 6.022E23 means 6.022 × 10²³.", "scientific-notation");
  G("base-ten logarithm|common logarithm", "The power you must raise 10 to, to get a number: log₁₀ 1000 = 3, log₁₀ 2 ≈ 0.301.", "scientific-notation");

  G("scientific method", "The cycle of science: make a simplified model, use it to predict something not yet measured, test the prediction against measurements with error bars, and keep or change the model accordingly.", "scientific-method");
  G("falsifiability|falsifiable", "Karl Popper's test for a scientific statement (1934): some possible observation must be able to show that it is false.", "scientific-method");
  G("hypothesis|hypotheses", "A proposed explanation or model that makes predictions which experiments can test.", "scientific-method");
  G("chi-squared|chi-squared test|χ² test", "The sum of the squared misses between measurements and a model, each in units of its error bar; for a correct model it comes out near the number of measurements.", "scientific-method");
  G("method of least squares|least squares|least-squares fit", "Choosing a model's unknown numbers so that the sum of the squared misses between model and measurements is as small as possible (Legendre 1805, Gauss 1809).", "scientific-method");
  G("terminal velocity|terminal speed", "The top speed of a falling object, reached when air drag has grown to balance its weight: about 55 m/s for a belly-down skydiver, 6.5 m/s for a 2 mm raindrop, 6.7 m/s for a badminton shuttlecock.", "drag-terminal-velocity");
  G("error bar|error bars", "A line drawn through a measured point to show its uncertainty: how far the true value could plausibly be from the reading.", "measurement-uncertainty");
  G("random error|random errors", "The part of a measurement error that changes from reading to reading, partly cancelling when readings are averaged.", "measurement-uncertainty");
  G("systematic error|systematic errors|systematic offset", "The part of a measurement error that is the same in every reading, such as a wrong zero; averaging does not reduce it, only calibration finds it.", "measurement-uncertainty");
  G("standard deviation", "A typical distance of single readings from their mean: the square root of the average squared distance (dividing by N − 1 for a sample).", "measurement-uncertainty");
  G("standard uncertainty|combined standard uncertainty", "A measurement's uncertainty expressed as a standard deviation; independent contributions combine as the square root of the sum of their squares.", "measurement-uncertainty");
  G("expanded uncertainty|coverage factor", "The standard uncertainty multiplied by a coverage factor k (about 2) to give an interval that holds the true value with about 95 % confidence.", "measurement-uncertainty");
  G("standard error|standard error of the mean", "The uncertainty of a mean of N readings, s/√N: four times as many readings halve it.", "measurement-uncertainty");
  G("significant figures|significant figure|significant digits", "The digits of a number that carry real information, from the first non-zero digit to the last digit justified by the uncertainty.", "measurement-uncertainty");
  G("normal distribution|Gaussian distribution|bell curve", "The bell-shaped spread of many random errors; about 68 % of values lie within one standard deviation of the mean and 95 % within two.", "measurement-uncertainty");
  G("Student's t|t-distribution|Student's t-distribution", "The spread used instead of the normal distribution when the scatter is estimated from only a few readings; it widens the error bar for small N (Gosset, 1908).", "measurement-uncertainty");
  G("Type A evaluation|Type B evaluation", "The two ways of evaluating an uncertainty in the GUM: Type A from the statistics of repeated readings, Type B from other knowledge such as the instrument's resolution or a calibration certificate.", "measurement-uncertainty");

  G("dimensional analysis", "Checking or finding a formula by making the dimensions (mass, length, time, …) match on both sides, as in T ∝ √(L/g) for a pendulum.", "dimensional-analysis");
  G("dimensionless|dimensionless number|dimensionless group|dimensionless quantity", "A quantity with no unit because its dimensions cancel, such as an angle in radians, a ratio of two lengths or the Reynolds number.", "dimensional-analysis");
  G("Buckingham pi theorem|pi theorem", "Buckingham's 1914 rule: a law relating n quantities built from k base dimensions can be written as a relation between n − k dimensionless groups.", "dimensional-analysis");
  G("dimensional homogeneity|dimensionally consistent", "The rule that every term added or equated in a correct equation has the same dimensions.", "dimensional-analysis");
  G("conversion factor|conversion factors", "A fraction equal to one, such as 1609.344 m per mile, used to change the unit of a quantity without changing the quantity.", "dimensional-analysis");
  G("Reynolds number", "The dimensionless ratio ρvL/μ that compares inertia with viscosity in a flow: pipe flow is laminar below about 2300 and turbulent above about 4000, and scale models behave like the real thing when it matches.", "bernoulli");

  G("galvanic cell|galvanic cells|voltaic cell|voltaic cells|electrochemical cell", "A device that keeps the two halves of a redox reaction apart so that the electrons must flow through an outside wire: a battery cell.", "galvanic-cells");
  G("half-cell|half-cells", "One electrode dipping into its solution, such as zinc in zinc sulfate: one half of a galvanic cell, where one half-reaction happens.", "galvanic-cells");
  G("salt bridge", "A tube or porous barrier holding a salt solution (such as potassium nitrate) that lets ions drift between the two half-cells, closing the circuit without mixing them.", "galvanic-cells");
  G("anode|anodes", "The electrode where oxidation happens. In a galvanic cell it is the negative terminal; in electrolysis it is the positive one.", "galvanic-cells");
  G("cathode|cathodes", "The electrode where reduction happens. In a galvanic cell it is the positive terminal; in electrolysis it is the negative one.", "galvanic-cells");
  G("electrode|electrodes", "A conductor, usually a metal or graphite, through which electrons enter or leave a solution or another medium.", "galvanic-cells");
  G("Daniell cell", "J. F. Daniell's 1836 battery cell: zinc in zinc sulfate and copper in copper sulfate, kept apart by a porous barrier; about 1.1 V.", "galvanic-cells");
  G("standard hydrogen electrode|hydrogen electrode", "The reference half-cell for electrode potentials: platinum in acid at 1 mol/L under hydrogen gas at 1 bar, given 0 V by convention.", "galvanic-cells");
  G("cell voltage|cell potential|standard cell potential|standard cell voltage", "The voltage between the two electrodes of a galvanic cell: the cathode's electrode potential minus the anode's.", "galvanic-cells");
  G("Nernst equation", "The rule for how an electrode potential or cell voltage changes with concentration: about 0.0592 V divided by the number of electrons for every factor of ten, at 25 °C.", "nernst-equation");
  G("Gibbs energy|Gibbs free energy|free energy change", "G = H − TS, the energy of a system that is available to do useful work at constant temperature and pressure; a reaction runs by itself when its change ΔG = ΔH − TΔS is negative, and ΔG = −nFE for a cell.", "gibbs-free-energy");
  G("concentration cell", "A galvanic cell with the same electrode on both sides but different ion concentrations; it runs until the concentrations are equal.", "galvanic-cells");
  G("electrolyte|electrolytes", "A substance that conducts electricity through moving ions, such as a salt solution or the paste inside a battery.", "galvanic-cells");

  G("equivalence principle|weak equivalence principle|universality of free fall", "The experimental fact that gravitational mass (how hard gravity pulls) equals inertial mass (how hard a body is to speed up), so all bodies fall with the same acceleration; tested to about one part in 10¹⁵.", "free-fall");
  G("standard gravity|standard acceleration of gravity|standard acceleration of free fall", "The agreed value of the acceleration of free fall at the Earth's surface, exactly 9.80665 m/s²; the real value varies from about 9.78 m/s² at the equator to 9.83 m/s² at the poles.", "free-fall");
  G("rule of odd numbers|law of odd numbers|odd-number rule", "Galileo's finding that a body falling from rest covers distances in the ratio 1 : 3 : 5 : 7 … in successive equal time intervals, because the total distance grows as the square of the time.", "free-fall");

  G("drag force|air drag|aerodynamic drag|fluid drag", "The force a fluid exerts against an object moving through it; for everyday objects in air it is ½ρC_dAv², growing with the square of the speed.", "drag-terminal-velocity");
  G("drag coefficient|drag coefficients", "A unitless number that measures how much drag a shape makes for its frontal area: about 0.47 for a smooth sphere, 1.2 for a flat plate face-on, 0.04 for a streamlined airfoil.", "drag-terminal-velocity");
  G("drag equation", "The formula F = ½ρC_dAv² for the drag on an object moving at speed v through a fluid of density ρ.", "drag-terminal-velocity");
  G("Stokes' law|Stokes's law|Stokes drag", "Stokes's 1851 result that a small sphere moving slowly through a viscous fluid feels a drag 6πμrv, proportional to its speed; it holds for Reynolds numbers below about 1, such as fog droplets and dust.", "drag-terminal-velocity");
  G("drag crisis", "The sudden drop of a sphere's drag coefficient, from about 0.47 to about 0.1, near a Reynolds number of 3 × 10⁵, when the thin layer of air around the ball turns turbulent; golf-ball dimples trigger it earlier.", "drag-terminal-velocity");
  G("frontal area", "The area of an object's shadow seen from the direction it moves in; the area A in the drag equation.", "drag-terminal-velocity");
  G("Magnus effect", "The sideways force on a spinning ball moving through air, which makes it swerve: the reason for curveballs, topspin and banana free kicks.", "drag-terminal-velocity");

  G("density|mass density", "Mass per unit volume, in kg/m³: about 998 for water at 20 °C, 13 546 for mercury, 1.2 for air at sea level.", "pressure-depth");
  G("gauge pressure", "Pressure measured above the surrounding air pressure, as a tyre gauge shows it; absolute pressure is gauge pressure plus atmospheric pressure.", "pressure-depth");
  G("absolute pressure", "Pressure measured from a perfect vacuum: the gauge pressure plus the atmospheric pressure.", "pressure-depth");
  G("hydrostatic pressure", "The pressure in a fluid at rest, p₀ + ρgh at depth h: it depends only on the depth, not on the shape of the container.", "pressure-depth");
  G("Pascal's principle|Pascal's law", "A pressure change applied to an enclosed fluid is transmitted undiminished to every part of the fluid and the walls of its container (Pascal, about 1653).", "pressure-depth");
  G("hydraulic press|hydraulic lift|hydraulic jack|hydraulics", "A machine of two connected liquid-filled cylinders: a small force on a small piston gives a large force on a large piston, which moves correspondingly less.", "pressure-depth");
  G("hydrostatic paradox", "The surprising fact that the pressure at the bottom of a liquid depends only on its depth, not on how much liquid there is or what shape the vessel has.", "pressure-depth");
  G("barometer|mercury barometer", "An instrument for measuring air pressure; Torricelli's 1643 version is a tube of mercury whose column the air holds up about 760 mm high.", "pressure-depth");
  G("atmospheric pressure|air pressure", "The pressure of the air around us, caused by the weight of the atmosphere above: on average about 101.3 kPa at sea level, less at altitude.", "pressure-depth");

  G("Bernoulli's equation|Bernoulli's principle|Bernoulli equation|Bernoulli's law", "For steady, frictionless, incompressible flow along a streamline, p + ½ρv² + ρgz stays constant: where the fluid flows faster, its pressure is lower.", "bernoulli");
  G("continuity equation|equation of continuity", "In steady flow of an incompressible fluid the volume per second Q = Av is the same through every cross-section, so a narrower pipe means faster flow.", "bernoulli");
  G("volume flow rate|flow rate", "The volume of fluid passing a cross-section per second, Q = Av, in m³/s or litres per second.", "bernoulli");
  G("streamline|streamlines", "The path a small parcel of fluid follows in a steady flow; Bernoulli's equation compares points on the same streamline.", "bernoulli");
  G("venturi meter|Venturi effect|venturi tube", "A pipe that narrows to a throat and widens again; the pressure drop in the throat measures the flow rate (Venturi 1797, Herschel's meter 1887).", "bernoulli");
  G("Pitot tube", "A tube facing into a flow that measures the pressure where the fluid is brought to rest; compared with the static pressure it gives the flow speed, as in aircraft airspeed indicators (Pitot, 1732).", "bernoulli");
  G("laminar flow|laminar", "Smooth flow in which the fluid moves in orderly layers that slide past each other; in a pipe it occurs below a Reynolds number of about 2300.", "bernoulli");
  G("turbulent flow|turbulence", "Chaotic, swirling flow full of eddies of many sizes; in a pipe it sets in above a Reynolds number of about 4000, and it is the normal state of household plumbing, rivers and wind.", "bernoulli");
  G("viscosity|viscous", "A fluid's resistance to flowing, its internal stickiness, in pascal-seconds: about 1.0 × 10⁻³ Pa s for water at 20 °C, 1.8 × 10⁻⁵ Pa s for air, about 1 Pa s for honey.", "bernoulli");
  G("cavitation", "The formation of vapour bubbles in a liquid where its pressure falls below the vapour pressure, for example in a fast throat or at a propeller; the bubbles collapse violently and erode metal.", "bernoulli");
  G("incompressible fluid|incompressible", "A fluid whose density stays the same under pressure: a very good model for liquids, and for air flowing well below the speed of sound.", "bernoulli");
  G("Torricelli's law", "Water flows out of a hole at depth h below the surface with speed √(2gh), the speed of a body falling from that height (Torricelli, 1643).", "bernoulli");

  G("standard Gibbs energy change|standard Gibbs energy|standard free energy change", "ΔG° of a reaction with every substance in its standard state (1 bar, or 1 mol/L in solution); it fixes the equilibrium constant through ΔG° = −RT ln K.", "gibbs-free-energy");
  G("enthalpy|enthalpy change|reaction enthalpy|enthalpy of reaction", "H = U + pV; its change ΔH is the heat a reaction takes in at constant pressure (negative when heat is given out).", "hess-law");
  G("exothermic|exothermic reaction|exothermic reactions", "A reaction that gives out heat to its surroundings, ΔH < 0, such as burning or neutralisation.", "exo-endothermic");
  G("endothermic|endothermic reaction|endothermic reactions", "A reaction that takes in heat from its surroundings, ΔH > 0, such as melting ice or dissolving ammonium nitrate.", "exo-endothermic");
  G("spontaneous reaction|spontaneous process|spontaneous change", "A change that can happen by itself, without outside work, because it increases the total entropy (ΔG < 0 at constant T and p); it may still be very slow.", "gibbs-free-energy");
  G("standard state|standard states", "The reference condition for thermodynamic tables: 1 bar for gases, 1 mol/L for solutes, the pure substance for liquids and solids, at a stated temperature, usually 25 °C.", "gibbs-free-energy");
  G("Helmholtz energy|Helmholtz free energy", "A = U − TS, the energy available as work at constant temperature and volume (Helmholtz, 1882); the constant-volume partner of the Gibbs energy.", "gibbs-free-energy");
  G("Thomsen–Berthelot principle|Berthelot's principle|Thomsen-Berthelot principle", "The 19th-century rule that only reactions which release heat run by themselves; disproved by endothermic spontaneous changes and replaced by the Gibbs energy.", "gibbs-free-energy");

  G("average bond energy|average bond energies|mean bond energy", "The energy needed to break one mole of a kind of bond (such as C–H), averaged over many different molecules; good for estimating reaction heats to within some tens of kJ.", "exo-endothermic");
  G("thermochemistry", "The study of the heat given out or taken in by chemical reactions and changes of state.", "exo-endothermic");
  G("Hess's law|law of constant heat summation", "The enthalpy change of a reaction is the same whether it happens in one step or several, so the enthalpy changes of steps that add up to a reaction add up to its enthalpy change (G. H. Hess, 1840).", "hess-law");
  G("calorimeter|calorimeters|calorimetry", "An insulated vessel in which a reaction or process changes the temperature of a known mass of water or solution, so that its heat can be worked out; calorimetry is the measurement itself.", "specific-heat");
  G("coffee-cup calorimeter", "A simple calorimeter of nested polystyrene cups with a lid, thermometer and stirrer; it works at constant pressure and so measures enthalpy changes.", "heat-transfer");
  G("bomb calorimeter", "A sealed steel vessel filled with oxygen, standing in a water bath, in which a sample is burnt to measure its heat of combustion (at constant volume).", "hess-law");
  G("state function|state functions", "A property that depends only on the present state of a system, not on how it got there, such as enthalpy, internal energy, entropy or altitude.", "hess-law");
  G("standard enthalpy of formation|standard enthalpies of formation|enthalpy of formation|enthalpies of formation|heat of formation", "The enthalpy change when one mole of a compound is made from its elements in their standard states; zero for the elements themselves.", "hess-law");
  G("enthalpy of solution|enthalpies of solution|heat of solution", "The heat taken in (positive) or given out (negative) when one mole of a substance dissolves in a solvent.", "hess-law");
  G("enthalpy of neutralisation|enthalpy of neutralization|heat of neutralisation|heat of neutralization", "The heat given out when an acid and a base react to form one mole of water; about −55.8 kJ/mol for a strong acid with a strong base.", "hess-law");
  G("specific heat capacity|specific heat", "The heat needed to warm one gram (or one kilogram) of a substance by one kelvin; 4.18 J/(g·K) for liquid water.", "specific-heat");
  G("Newton's law of cooling", "The rule that a warm object loses heat at a rate proportional to its temperature difference from its surroundings, so the difference decays exponentially.", "heat-transfer");

  G("Nernst potential|equilibrium potential|reversal potential", "The voltage across a membrane at which one kind of ion stops flowing in either direction, given by the Nernst equation from its concentrations inside and outside; about −90 mV for potassium in a nerve cell.", "nernst-equation");
  G("ion-selective electrode|ion-selective electrodes", "An electrode whose voltage responds mainly to one kind of ion, by about 59 mV divided by its charge for every factor of ten in concentration at 25 °C; the glass pH electrode is the best-known example.", "nernst-equation");

  G("rate law|rate laws|rate equation|rate equations", "The rule rate = k[A]^n (times further concentrations for more reactants) that tells how a reaction's rate depends on concentrations; the powers are found by experiment.", "rate-laws");
  G("order of reaction|reaction order|order of a reaction|overall order", "The power to which a concentration is raised in a rate law: 0, 1 and 2 are common, and it must be measured rather than read from the balanced equation.", "rate-laws");
  G("zero-order reaction|zero-order reactions|zero-order", "A reaction whose rate does not depend on the reactant's concentration, so the concentration falls in a straight line; typical when a crowded catalyst surface sets the pace.", "rate-laws");
  G("first-order reaction|first-order reactions|first-order kinetics", "A reaction whose rate is proportional to one concentration, so the amount falls exponentially with a constant half-life, ln 2 / k.", "rate-laws");
  G("second-order reaction|second-order reactions", "A reaction whose rate grows as the square of a concentration (or the product of two), typical when two molecules must meet; each half-life is longer than the one before.", "rate-laws");
  G("integrated rate law|integrated rate laws", "The formula for concentration against time that follows from a rate law, such as ln[A] = ln[A]₀ − kt for first order.", "rate-laws");
  G("polarimeter", "An instrument that measures how much a solution turns the plane of polarised light, used to follow the concentration of sugars and other chiral substances.", "rate-laws");

  G("Arrhenius plot|Arrhenius plots", "A graph of ln k against 1/T; for most reactions it is a straight line whose slope is −Ea/R, which is how activation energies are measured.", "arrhenius");
  G("transition state|transition states|activated complex", "The short-lived, highest-energy arrangement of atoms on the way from reactants to products, at the top of the activation-energy barrier.", "arrhenius");
  G("transition-state theory|transition state theory", "The 1935 theory of Eyring, Evans and Polanyi that calculates rate constants by treating the transition state as being in equilibrium with the reactants.", "arrhenius");

  G("interaction pair|action–reaction pair|action-reaction pair|action and reaction", "The two forces of one interaction between two bodies: equal in size, opposite in direction, of the same kind, and acting on different bodies, so they never cancel each other.", "newtons-third-law");
  G("apparent weight", "What a bathroom scale reads: the normal force supporting you. It differs from your true weight when you accelerate up or down, as in a lift, and is zero in free fall.", "free-body-diagrams");
  G("static friction", "Friction between surfaces that are not sliding: it matches the applied force exactly, in the opposite direction, up to a maximum of the static coefficient times the normal force.", "friction");
  G("kinetic friction|sliding friction", "Friction between surfaces that slide over each other: roughly the kinetic coefficient times the normal force, nearly independent of speed and of the area of contact.", "friction");
  G("coefficient of friction|coefficients of friction|coefficient of static friction|coefficient of kinetic friction|friction coefficient", "A measured number with no unit (μ) giving friction as a fraction of the normal force; it depends on both materials and their state (dry, wet, oily).", "friction");
  G("Coulomb friction", "The textbook model of dry friction: static friction up to μs N, then a constant kinetic friction μk N that does not depend on speed.", "friction");
  G("stick–slip|stick-slip", "Jerky motion in which surfaces alternately stick and slip, because static friction is larger than kinetic friction; it makes doors creak and violin strings sing.", "friction");
  G("work done|mechanical work", "Energy given to an object by a force acting along its motion: force times distance times the cosine of the angle between them, in joules. Negative when the force opposes the motion.", "work");
  G("dot product|scalar product", "A way of multiplying two vectors that gives a plain number: the sum of the products of their components, or their sizes times the cosine of the angle between them.", "work");
  G("thermal equilibrium", "The state two bodies in contact reach when they have the same temperature: heat no longer flows between them.", "temperature");
  G("calorie|calories|kilocalorie|thermochemical calorie", "An old unit of heat, about the energy that warms one gram of water by one degree; the thermochemical calorie is exactly 4.184 J, and a food Calorie is a kilocalorie.", "specific-heat");
  G("Dulong–Petit law|Dulong-Petit law|law of Dulong and Petit", "The rule (1819) that most solid elements need about 25 J per mole to warm by one kelvin (three times the gas constant), so specific heat times molar mass is nearly constant.", "specific-heat");
  G("method of mixtures", "Measuring a specific heat by mixing a sample at one temperature with water at another in an insulated cup and reading the final temperature.", "specific-heat");

  G("thermal conduction|heat conduction", "Heat passed on through a material by its particles bumping their neighbours, without the material itself moving.", "heat-transfer");
  G("convection|convective heat transfer", "Heat carried by a moving fluid: warmed fluid moves off, by itself (natural) or driven by wind, a pump or a fan (forced), and takes its energy along.", "heat-transfer");
  G("thermal radiation|heat radiation", "Light, mostly infrared, that every body sends out because of its temperature; it needs no material to travel through.", "heat-transfer");
  G("infrared", "Light with a wavelength longer than visible red, roughly 0.7 micrometres to 1 millimetre; bodies at everyday temperatures radiate mainly infrared.", "heat-transfer");
  G("thermal conductivity|thermal conductivities", "How well a material conducts heat, in W/(m K): about 390 for copper, 0.84 for brick, 0.023 for still air.", "heat-transfer");
  G("heat transfer coefficient|heat transfer coefficients", "The watts a surface exchanges with a fluid per square metre and per kelvin of temperature difference.", "heat-transfer");
  G("Stefan–Boltzmann law|Stefan-Boltzmann law", "The heat a body radiates grows as the fourth power of its absolute temperature: twice as hot in kelvins, sixteen times the radiation.", "heat-transfer");
  G("Stefan–Boltzmann constant|Stefan-Boltzmann constant", "The constant σ = 5.670 374 × 10⁻⁸ W/(m² K⁴) that gives the power radiated by each square metre of a black body at temperature T, σT⁴.", "heat-transfer");
  G("emissivity|emissivities", "How well a surface radiates compared with a perfect emitter, from 0 to 1: near 1 for soot and skin, a few hundredths for polished metal.", "heat-transfer");
  G("black body|blackbody|black bodies", "An ideal surface that absorbs all light falling on it and, when hot, radiates as strongly as any body at that temperature can.", "blackbody-greenhouse");
  G("vacuum flask|Dewar flask", "A double-walled bottle with the air pumped out of the gap and silvered faces, so that hardly any heat gets through.", "heat-transfer");

  G("uniform motion", "Motion in a straight line at constant speed; by Newton's first law it needs no net force.", "inertia");
  G("inertial mass", "Mass measured by how hard a body is to speed up or slow down: force divided by acceleration.", "inertia");

  G("centripetal force", "The net force towards the centre that keeps a body moving in a circle, mv²/r. It is not a new kind of force: tension, friction or gravity does the job.", "circular-motion");
  G("centripetal acceleration", "The acceleration towards the centre of a body moving in a circle, v²/r, caused by the constant turning of its velocity.", "circular-motion");
  G("centrifugal force", "The outward \"force\" that seems to act when you describe things from inside a turning vehicle; nothing exerts it, and it disappears when seen from the ground.", "circular-motion");
  G("uniform circular motion|circular motion", "Motion around a circle at constant speed; the velocity keeps changing direction, so the body is accelerating all the time.", "circular-motion");
  G("banked curve|banked road|banking angle", "A curve whose surface is tilted inwards, so that the road's own push supplies part or all of the pull towards the centre.", "circular-motion");

  G("work–energy theorem|work-energy theorem", "The total work done by all the forces on a body equals the change in its kinetic energy.", "work-energy-theorem");
  G("net work", "The sum of the work done by all the forces on a body, counting work against the motion as negative.", "work-energy-theorem");
  G("stopping distance|stopping distances", "The distance a moving body needs to come to rest; with the same braking force it grows with the square of the speed.", "work-energy-theorem");
  G("impulse–momentum theorem|impulse-momentum theorem", "The impulse on a body, force times time added up, equals the change of its momentum.", "momentum-impulse");
  G("crumple zone|crumple zones", "The front or rear part of a car built to fold up in a crash: it lengthens the stop in time and distance, so the forces on the people inside are smaller.", "momentum-impulse");
  G("newton second|newton seconds", "The unit of impulse, one newton acting for one second; the same as one kg m/s.", "momentum-impulse");
  G("peak force", "The largest value a changing force reaches, for example during an impact; it can be many times the average.", "momentum-impulse");

  G("conservation of charge|charge conservation|conservation of electric charge", "The rule that the total electric charge of an isolated system never changes: charge can move from one body to another, but is never created or destroyed.", "electric-charge");
  G("static electricity|electrostatic charge", "Electric charge that sits still on a body, usually after two materials have touched or been rubbed together, such as a balloon rubbed on wool.", "electric-charge");
  G("electrical conductor|electrical conductors|conductor of electricity", "A material in which charge can move freely, such as metals, salt water and the human body; extra charge spreads over it and flows away through it.", "electric-charge");
  G("electrical insulator|electrical insulators", "A material in which charge cannot move freely, such as rubber, glass, plastic and dry air; extra charge stays where it was put.", "electric-charge");
  G("triboelectric series|triboelectric effect|contact electrification|triboelectric charging", "A list of materials ordered by which one ends up positive and which negative when two of them touch or are rubbed together.", "electric-charge");
  G("electrostatic induction|charging by induction", "The shift of charge inside a conductor when a charged body comes near; earthing the far side for a moment leaves the conductor charged without being touched.", "electric-charge");
  G("electric polarisation|electric polarization|dielectric polarisation", "The slight shift of plus and minus charge inside the molecules of an insulator in an electric field, which leaves the opposite kind nearer the charge that caused it.", "electric-charge");
  G("relative permittivity|dielectric constant", "A number without unit (εr) for how strongly a material polarises and weakens an electric field inside it: 1 for vacuum, about 80 for water.", "capacitors");
  G("method of images|image charge|mirror charge", "A trick for charges near a conductor or flat surface: the surface acts as if a mirror-image charge of opposite sign sat behind it.", "electric-charge");
  G("electric field|electric fields|electric field strength", "The push per coulomb that charges create at every point around them: the force a small positive test charge would feel there, divided by its charge, in N/C or V/m.", "electric-field");
  G("field line|field lines|electric field line|electric field lines|lines of force|line of force", "A curve that follows the direction of the field at every point; electric field lines start on plus charges, end on minus ones and crowd where the field is strong.", "electric-field");
  G("test charge|test charges", "A charge small enough not to disturb the others, used to measure the field: the field is the force on it divided by its charge.", "electric-field");
  G("superposition principle|principle of superposition|superposition of fields", "The rule that the fields of several sources simply add as vectors at every point, each source acting as if the others were not there.", "electric-field");
  G("electric dipole|electric dipoles", "A pair of equal and opposite charges a short distance apart, such as a polar molecule; far away its field falls off with the cube of the distance.", "electric-field");

  G("electric potential|electrical potential|potential function", "The potential energy a small charge would have at a point, divided by its charge, in volts; like height in a landscape, plus charges make hills and minus charges pits.", "electric-potential");
  G("equipotential|equipotential line|equipotential lines|equipotential surface|equipotential surfaces|equipotentials", "A line or surface on which the electric potential is the same everywhere; moving a charge along it takes no work, and field lines cross it at right angles.", "electric-potential");
  G("volt|volts", "The SI unit of electric potential and voltage: one joule of energy for every coulomb of charge (V = J/C).", "electric-potential");
  G("voltmeter|voltmeters", "An instrument that measures the voltage between the two points its leads touch.", "electric-potential");

  G("chemical equation|chemical equations|balanced equation|balanced equations|balanced chemical equation", "A line such as CH₄ + 2 O₂ → CO₂ + 2 H₂O that shows which substances react and in what numbers; balanced when every element (and the charge) counts the same on both sides.", "balancing-equations");
  G("stoichiometric coefficient|stoichiometric coefficients|coefficients of the equation", "The number in front of a formula in a chemical equation: how many molecules (or moles) of that substance take part.", "balancing-equations");
  G("reactant|reactants", "A substance that is used up in a chemical reaction; it is written on the left of the arrow.", "balancing-equations");
  G("law of conservation of mass|conservation of mass|mass conservation", "In a chemical reaction the total mass stays the same, because atoms are only regrouped, never made or destroyed (Lavoisier, 1789).", "balancing-equations");
  G("chemical formula|chemical formulas|molecular formula|molecular formulas", "The symbols of the elements in a substance with subscripts for how many atoms of each, such as H₂O for water; it may not be changed when balancing.", "balancing-equations");

  G("Charles's law|Charles' law|Charles law", "At a fixed pressure, the volume of a gas is proportional to its absolute temperature: double the kelvins and the volume doubles.", "gas-laws");
  G("Gay-Lussac's law|pressure law|Amontons's law", "At a fixed volume, the pressure of a gas is proportional to its absolute temperature.", "gas-laws");
  G("Avogadro's law|Avogadro's hypothesis|Avogadro's principle", "Equal volumes of all gases at the same temperature and pressure hold the same number of molecules, so the volume is proportional to the amount of gas.", "gas-laws");
  G("Dalton's law|law of partial pressures|Dalton's law of partial pressures", "The total pressure of a gas mixture is the sum of the pressures each gas would exert alone.", "gas-laws");
  G("partial pressure|partial pressures", "The share of a mixture's pressure that comes from one of its gases: its mole fraction times the total pressure.", "gas-laws");
  G("molar volume|molar volumes", "The volume taken by one mole of a gas; for an ideal gas it depends only on temperature and pressure: 22.711 L at 0 °C and 1 bar.", "gas-laws");
  G("mole fraction|mole fractions", "The share of all the molecules in a mixture that belong to one substance; the mole fractions add up to 1.", "gas-laws");
  G("standard temperature and pressure|STP|standard conditions for gases", "Reference conditions for gases; IUPAC uses 273.15 K (0 °C) and 100 kPa (1 bar) since 1982, while older books use 101.325 kPa (1 atm).", "gas-laws");

  G("Fermi problem|Fermi question|Fermi questions|Fermi problems|Fermi estimate|back-of-the-envelope estimate", "A question answered by splitting it into a few rough guesses and multiplying them, aiming for the right order of magnitude rather than an exact number.", "fermi-estimation");
  G("geometric mean", "The middle value on a multiplying scale: the square root of the product of two numbers. The geometric mean of 1 and 100 is 10.", "fermi-estimation");
  G("Monte Carlo simulation|Monte Carlo method", "Working out how uncertain a result is by computing it many times with randomly chosen inputs and looking at the spread of the answers.", "fermi-estimation");
  G("lognormal distribution|lognormal", "A distribution whose logarithm follows a bell curve: being twice as large is as likely as being half as large. Products of many independent factors tend towards it.", "fermi-estimation");
  G("secant line|secant", "A straight line through two points of a curve; its slope is the average rate of change between them.", "graphs-slopes-areas");
  G("rate of change|rates of change", "How much one quantity changes per unit of another, for example litres per minute; on a graph it is the slope.", "graphs-slopes-areas");
  G("area under the curve|area under the graph|area under a curve", "The area between a graph and its horizontal axis, counted as negative below the axis. It is the total that has added up, with the unit (vertical unit) × (horizontal unit).", "graphs-slopes-areas");
  G("fundamental theorem of calculus|fundamental theorem", "The rule that finding slopes and finding areas are opposite operations: the slope of the area collected so far is the height of the original graph.", "graphs-slopes-areas");
  G("square-cube law", "When a body is enlarged k times in every direction, its areas grow by k² but its volume and weight by k³, so strength and surface fall behind weight.", "scaling-laws");
  G("scaling law|scaling laws|power law|power laws", "A relation in which one quantity grows as a fixed power of another; on a graph with two logarithmic axes it is a straight line whose slope is the power.", "scaling-laws");
  G("directly proportional|proportionality", "Two quantities are directly proportional if doubling one doubles the other: their ratio stays constant.", "scaling-laws");
  G("inversely proportional|inverse proportion", "Two quantities are inversely proportional if doubling one halves the other: their product stays constant.", "scaling-laws");
  G("Kleiber's law", "The observation that the energy an animal uses at rest grows roughly as its mass to the power 3/4 (Max Kleiber, 1932); the exact exponent is debated.", "scaling-laws");
  G("average velocity|mean velocity", "Displacement divided by the time taken, with a sign or direction; zero for any trip that ends where it began.", "position-velocity");
  G("average speed", "Distance travelled divided by the time taken; never negative, and never smaller than the size of the average velocity.", "position-velocity");
  G("instantaneous velocity", "The velocity at one moment: the displacement in a very short time divided by that time, or the slope of the position–time graph there.", "position-velocity");
  G("relative velocity|relative velocities", "The velocity of one object as measured by another; the difference of their velocities in any common frame of reference.", "relative-velocity");
  G("reference frame|reference frames|frame of reference|frames of reference", "The object treated as standing still, with axes and a clock, relative to which positions and velocities are measured.", "relative-velocity");
  G("Galilean transformation", "The rule for changing between two frames that move steadily relative to each other: subtract V·t from positions and V from velocities; accelerations stay the same. It holds for speeds far below that of light.", "relative-velocity");
  G("principle of relativity|Galilean relativity", "The laws of motion are the same in every frame moving at a constant velocity, so no experiment inside a steadily moving cabin can show that it moves (Galileo, 1632).", "relative-velocity");

  G("elastic potential energy|elastic energy", "The energy stored in a stretched or squeezed spring, ½kx² for a spring that obeys Hooke's law; it is given back when the spring returns to its natural length.", "springs-hookes-law");
  G("natural length", "The length of a spring when nothing pulls or pushes on it; stretch and compression are measured from here.", "springs-hookes-law");
  G("elastic limit", "The largest stretch after which a material still returns to its original shape; beyond it, it stays bent or stretched for good.", "springs-hookes-law");
  G("useful power|average power|mechanical power", "The rate at which work is done or energy is delivered, in watts (joules per second).", "power-efficiency");
  G("horsepower", "An old unit of power from the days of the steam engine: 745.7 W for the mechanical horsepower, 735.5 W for the metric one.", "power-efficiency");
  G("kilowatt-hour|kilowatt-hours|kWh", "An amount of energy: what 1000 W deliver in one hour, 3.6 million joules. Electricity bills count in it.", "power-efficiency");
  G("Sankey diagram|energy flow diagram", "A picture of flows in which the width of each arrow is proportional to the amount flowing, often used to show where energy goes.", "power-efficiency");
  G("efficiency", "The share of the energy put in that ends up doing the wanted job; it can never exceed 100 %.", "power-efficiency");
  G("centre of gravity|center of gravity|centres of gravity", "The point where the whole weight of an object can be taken to act; in the uniform gravity near the ground it is the same point as the centre of mass.", "centre-of-mass");
  G("internal force|internal forces", "A force that one part of an object or system exerts on another part; internal forces cancel in pairs and cannot move the centre of mass.", "centre-of-mass");
  G("barycentre|barycenter", "The common centre of mass around which two or more bodies in space orbit, such as the Earth and the Moon.", "centre-of-mass");
  G("radian|radians", "The natural unit of angle: the angle whose arc is as long as the radius, about 57.3°. A full turn is 2π radians.", "rotational-kinematics");
  G("angular velocity|angular velocities", "How fast an angle changes, in radians per second; it is the same for every point of a stiff turning object.", "rotational-kinematics");
  G("angular acceleration|angular accelerations", "How fast the angular velocity changes, in radians per second squared.", "rotational-kinematics");
  G("tangential acceleration", "The part of a circling point's acceleration that lies along its path and changes its speed: radius times angular acceleration.", "rotational-kinematics");
  G("revolutions per minute|rpm", "How many full turns something makes in a minute; 1 rpm is 2π/60, about 0.105 rad/s.", "rotational-kinematics");
  G("torque|torques|moment of force", "The turning effect of a force about a pivot: force times lever arm, in newton metres.", "torque-equilibrium");
  G("lever arm|lever arms|moment arm", "The distance from the pivot to the line along which a force acts, measured at right angles to that line.", "torque-equilibrium");
  G("static equilibrium", "The state of an object at rest on which both the forces and the torques add up to zero, so that it stays at rest.", "torque-equilibrium");
  G("law of the lever", "Two weights on a lever balance when weight times distance from the pivot is the same on both sides.", "torque-equilibrium");
  G("newton metre|newton metres|newton meter", "The unit of torque: one newton acting on a lever arm of one metre. It is not used for energy, which is measured in joules.", "torque-equilibrium");
  G("pivot|fulcrum", "The point or axis about which something turns, such as the support of a seesaw or the hinge of a door.", "torque-equilibrium");

  G("moment of inertia|moments of inertia|rotational inertia", "How hard an object is to spin up about an axis: the sum of each piece of mass times the square of its distance from the axis, in kg m².", "moment-of-inertia");
  G("rotational kinetic energy|rotational energy", "The energy of an object's spinning, half its moment of inertia times its angular velocity squared.", "moment-of-inertia");
  G("parallel-axis rule|parallel-axis theorem", "Moving the axis a distance d away from the centre of mass adds mass times d² to the moment of inertia.", "moment-of-inertia");
  G("rolling without slipping|roll without slipping|rolls without slipping", "Rolling in which the point touching the ground is at rest for an instant, so the speed is radius times angular velocity.", "moment-of-inertia");
  G("flywheel|flywheels", "A heavy wheel that stores energy in its spin or smooths out a jerky drive; its mass is placed far from the axis.", "moment-of-inertia");
  G("angular momentum", "The amount of turning of a body: moment of inertia times angular velocity, or lever arm times momentum, in kg m²/s. Only a torque from outside changes it.", "angular-momentum");
  G("conservation of angular momentum|angular momentum conservation", "Without a torque from outside, the total angular momentum of a system stays the same, whatever its parts do to each other.", "angular-momentum");
  G("neutron star|neutron stars", "The collapsed core of a massive star, a ball of neutrons only 10 to 20 km across with more mass than the Sun; it often spins many times a second.", "angular-momentum");
  G("ellipse|ellipses", "A stretched circle. For every point on it the distances to two fixed points, the foci, add up to the same length.", "kepler-orbits");
  G("semi-major axis", "Half of the longest diameter of an ellipse; it measures the size of an orbit and alone sets its period.", "kepler-orbits");
  G("eccentricity", "How stretched an orbit is: 0 for a circle, between 0 and 1 for an ellipse, 1 or more for a path that never closes.", "kepler-orbits");
  G("Kepler's laws|Kepler's three laws", "Planets move on ellipses with the Sun at one focus; the line to the Sun sweeps equal areas in equal times; the square of the period grows as the cube of the semi-major axis.", "kepler-orbits");
  G("Kepler's third law", "The square of an orbit's period is proportional to the cube of its semi-major axis, with the same factor for everything that orbits the same body.", "kepler-orbits");
  G("escape speed|escape velocity", "The speed at which a body without an engine gets away from a planet or star for good: √2 times the circular speed at that distance, 11.2 km/s from the Earth's surface.", "kepler-orbits");
  G("circular speed", "The speed at which a body moves round a planet or star on a circle at a given distance, √(GM/r).", "kepler-orbits");
  G("astronomical unit|astronomical units", "The mean distance between the Earth and the Sun, about 149.6 million km (symbol AU).", "kepler-orbits");
  G("buoyant force|buoyancy", "The upward push of a fluid on anything in it, equal to the weight of the fluid displaced; it arises because the pressure is higher at the bottom than at the top.", "buoyancy");
  G("Archimedes' principle", "The buoyant force on a body equals the weight of the fluid it displaces.", "buoyancy");
  G("displaced fluid|fluid displaced|displaced water", "The fluid that had to make room for a body, with the same volume as the part of the body below the surface.", "buoyancy");
  G("submerged fraction", "The part of a floating body that lies below the surface; it equals the body's density divided by the fluid's.", "buoyancy");
  G("pendulum|pendulums", "A weight that swings from a fixed point. For small swings its period depends only on its length and on gravity.", "pendulum");
  G("small-angle approximation|small-angle formula", "Replacing the sine of a small angle by the angle itself in radians; at 10° the error is 0.5%.", "pendulum");
  G("physical pendulum|compound pendulum", "A swinging rigid body whose mass is spread out; its period follows from its moment of inertia and the distance of its centre of mass from the pivot.", "pendulum");
  G("cycloid", "The curve traced by a point on the rim of a rolling wheel; a bob moving along an upside-down cycloid keeps the same period for every size of swing.", "pendulum");

  G("damping|damped", "The draining of energy from a swinging thing, by friction or a brake, so that each swing is smaller than the last.", "damped-oscillations");
  G("damper|shock absorber|shock absorbers", "A device that brakes a motion, usually a piston pushed through oil; its force grows with the speed.", "damped-oscillations");
  G("damping ratio", "How strong the damping is compared with critical damping: below 1 the thing swings, at 1 or above it does not.", "damped-oscillations");
  G("critical damping|critically damped", "The damping at which a displaced mass comes back as quickly as it can without crossing the middle.", "damped-oscillations");
  G("underdamped", "Damped so lightly that it still swings back and forth while it fades.", "damped-oscillations");
  G("overdamped", "Damped so strongly that it creeps back to rest without swinging.", "damped-oscillations");
  G("quality factor|Q factor", "A number that tells how little energy an oscillator loses: 2π times the energy stored divided by the energy lost per cycle. A high value means a long ring and a sharp resonance.", "damped-oscillations");
  G("natural frequency|natural frequencies", "The frequency at which something swings when it is left alone after a push.", "resonance");
  G("resonance|resonances|resonant frequency", "The strong response of a thing that can swing when it is pushed at, or very near, its natural frequency.", "resonance");
  G("driven oscillation|driven oscillations|forced oscillation|forced oscillations", "An oscillation kept going by a push that itself swings back and forth; once settled, it has the frequency of the push.", "resonance");
  G("phase lag", "How far a motion runs behind the force that drives it, as an angle; a full cycle is 360 degrees.", "resonance");
  G("flutter", "A swinging of a wing or bridge deck that the wind feeds because the motion itself steers the air flow.", "resonance");
  G("superposition of waves|wave superposition", "The rule that overlapping waves simply add at every point, and then go on unchanged.", "superposition");
  G("phase difference|phase shift", "How far one wave is ahead of or behind another, as an angle; 360 degrees is a full cycle and 180 degrees is exactly out of step.", "superposition");
  G("beat frequency", "The number of times per second that two tones of slightly different pitch swell and fade together; it is the difference of their frequencies.", "superposition");
  G("standing wave|standing waves", "A wave pattern that swings in place, made by two equal waves running against each other.", "standing-waves");
  G("node|nodes", "A point of a standing wave that never moves.", "standing-waves");
  G("antinode|antinodes", "A point of a standing wave that swings the most, halfway between two nodes.", "standing-waves");
  G("harmonics|overtone|overtones", "The evenly spaced frequencies at which a string or an air column vibrates; the lowest is the fundamental, the higher ones are its overtones.", "standing-waves");
  G("fundamental frequency", "The lowest frequency at which a string or an air column vibrates by itself; it gives a note its pitch.", "standing-waves");
  G("wave number", "How tightly a wave is packed: 2π divided by the wavelength, in radians per metre.", "standing-waves");
  G("sound wave|sound waves", "A travelling pattern of slightly higher and lower pressure in a gas, a liquid or a solid.", "sound-waves");
  G("speed of sound", "How fast sound travels: about 343 m/s in air at 20 °C, some 1480 m/s in water and almost 6000 m/s in steel.", "sound-waves");
  G("bulk modulus", "The resistance of a material to being squeezed: the extra pressure divided by the fraction by which the volume shrinks, in pascals.", "sound-waves");
  G("decibel|decibels", "The unit of sound level. Every 20 decibels more means a pressure swing ten times as large.", "sound-waves");

  G("Doppler effect|Doppler shift|Doppler shifts", "The change in the frequency you receive when the source of a wave and you move towards each other (higher) or apart (lower); a car horn at 30 m/s goes from 482 to 405 Hz as it passes.", "doppler-effect");
  G("Mach number", "The speed of an object divided by the speed of sound in the medium around it; above Mach 1 the flight is supersonic.", "doppler-effect");
  G("shock wave|shock waves|Mach cone", "The thin front of suddenly higher pressure that forms when a source moves faster than its own waves; the crests pile up on a cone whose half-angle θ obeys sin θ = 1/M.", "doppler-effect");
  G("sonic boom|sonic booms", "The bang heard on the ground when the shock cone of a supersonic aircraft sweeps over; it lasts as long as the flight stays supersonic, not just the moment it passes Mach 1.", "doppler-effect");
  G("supersonic", "Faster than the speed of sound in the surrounding medium, so at a Mach number above 1.", "doppler-effect");

  G("zeroth law of thermodynamics|zeroth law", "If two bodies are each in thermal equilibrium with a third, they are in equilibrium with each other; it is why a thermometer can compare temperatures.", "temperature");
  G("thermometer|thermometers", "An instrument that reads its own temperature after it has come into thermal equilibrium with what it touches.", "temperature");
  G("degree Celsius|degrees Celsius|Celsius scale", "The everyday temperature scale: water freezes at 0 °C and boils near 100 °C at normal air pressure; a step of 1 °C equals 1 K, and 0 °C = 273.15 K.", "temperature");
  G("degree Fahrenheit|degrees Fahrenheit|Fahrenheit scale", "A temperature scale with degrees 5/9 the size of a kelvin, on which water freezes at 32 °F and boils at 212 °F.", "temperature");
  G("absolute zero", "The lowest possible temperature, 0 K = −273.15 °C, where the jiggling energy of particles is as small as it can be.", "temperature");
  G("equipartition of energy|equipartition theorem|equipartition", "In thermal equilibrium every independent way a particle can move carries on average an energy ½kT; a gas atom moving in three directions has 3/2 kT.", "temperature");

  G("latent heat|latent heats", "The energy per kilogram a substance takes in to change phase (melt or boil) without changing its temperature, and gives back when it freezes or condenses.", "latent-heat");
  G("latent heat of fusion|heat of fusion|enthalpy of fusion", "The energy needed to melt one kilogram (or one mole) of a solid at its melting point: 334 kJ/kg, or 6.01 kJ/mol, for ice.", "latent-heat");
  G("latent heat of vaporisation|latent heat of vaporization|heat of vaporisation|heat of vaporization|enthalpy of vaporisation|enthalpy of vaporization", "The energy needed to turn one kilogram (or one mole) of liquid into vapour at its boiling point: 2257 kJ/kg, or 40.7 kJ/mol, for water at 100 °C.", "latent-heat");
  G("phase change|phase changes|phase transition|phase transitions", "A change between solid, liquid and gas (melting, freezing, boiling, condensing, sublimation); at fixed pressure it happens at one temperature while latent heat goes in or out.", "latent-heat");
  G("sensible heat", "Heat that changes the temperature of a body, as opposed to latent heat, which changes its phase.", "latent-heat");
  G("heating curve", "A graph of temperature against time (or energy added) for a substance heated steadily; it rises while one phase warms and is flat during each phase change.", "latent-heat");

  G("Maxwell–Boltzmann distribution|Maxwell-Boltzmann distribution|Maxwell–Boltzmann speed distribution|Maxwell-Boltzmann speed distribution|Maxwell distribution", "The spread of molecular speeds in a gas in thermal equilibrium, f(v) ∝ v² e^(−mv²/2kT): it rises from zero, peaks at √(2kT/m) and has a long tail of fast molecules.", "maxwell-boltzmann");
  G("most probable speed", "The peak of the Maxwell–Boltzmann curve, √(2kT/m): 422 m/s for nitrogen at 300 K.", "maxwell-boltzmann");
  G("Boltzmann factor", "The factor e^(−E/kT) by which a state of energy E is less likely than a state of zero energy in thermal equilibrium at temperature T.", "boltzmann-factor");
  G("H-theorem", "Boltzmann's 1872 proof that collisions drive any distribution of molecular velocities towards the Maxwell–Boltzmann distribution, the first molecular view of the second law.", "maxwell-boltzmann");

  G("Brownian motion", "The endless jiggling of small grains in a liquid or gas, caused by uneven kicks from the molecules around them; Einstein's theory of it (1905) and Perrin's measurements proved that atoms are real.", "diffusion-random-walk");
  G("random walk|random walks", "A path made of steps in random directions, each independent of the last; after N steps the typical distance from the start is only √N steps.", "diffusion-random-walk");
  G("diffusion coefficient|diffusion coefficients|diffusion constant|diffusivity", "The constant D in ⟨x²⟩ = 2Dt that says how fast particles spread by random motion, in m²/s; about 5 × 10⁻¹⁰ m²/s for sugar in water.", "diffusion-random-walk");
  G("mean square displacement|mean squared displacement", "The average of the squared distance particles have moved from their start; for diffusion it grows in proportion to time.", "diffusion-random-walk");
  G("Einstein relation|Stokes–Einstein relation|Stokes-Einstein relation", "D = kT/(6πηr): the diffusion coefficient of a sphere of radius r in a liquid of viscosity η at temperature T.", "diffusion-random-walk");
  G("Fick's law|Fick's laws|Fick's first law", "A dissolved substance flows from high to low concentration at a rate proportional to the concentration gradient, with the diffusion coefficient as the constant (Fick, 1855).", "diffusion-random-walk");
  G("diffusion", "The spreading of particles by their random thermal motion, from where they are concentrated to where they are not; the spread grows as the square root of time.", "diffusion-random-walk");

  G("adiabatic|adiabatic process|adiabat|adiabats", "A change in which no heat flows into or out of the system, because it is insulated or too quick; the work then comes out of (or goes into) the internal energy, so the temperature changes.", "pv-processes");
  G("adiabatic index|heat capacity ratio|ratio of specific heats", "γ = C_p/C_V, the ratio of a gas's heat capacities at constant pressure and constant volume: 5/3 for a monatomic gas, 7/5 for a diatomic gas near room temperature.", "pv-processes");
  G("indicator diagram|steam indicator", "The pressure-against-volume loop drawn by a pen attached to an engine's cylinder (Watt and Southern, 1796); its enclosed area is the work of one cycle.", "pv-processes");
  G("compression ratio", "How many times smaller an engine's cylinder volume becomes when the piston squeezes the gas: largest volume divided by smallest.", "pv-processes");

  G("heat engine|heat engines", "A machine that runs in a cycle, takes heat from a hot place, turns part of it into work and gives the rest to a colder place.", "heat-engines-carnot");
  G("Carnot cycle|Carnot engine", "The ideal reversible engine cycle of two isotherms and two adiabats; no engine between the same two temperatures can be more efficient.", "heat-engines-carnot");
  G("Carnot efficiency|Carnot limit", "The highest possible efficiency of a heat engine between absolute temperatures T_h and T_c: 1 − T_c/T_h.", "heat-engines-carnot");
  G("coefficient of performance|COP", "Heat delivered (heat pump) or heat removed (refrigerator) per unit of work put in; often larger than 1, because the machine moves heat rather than making it.", "heat-engines-carnot");
  G("heat pump|heat pumps", "A heat engine run backwards: work moves heat from a cold place (outdoor air, the ground) to a warmer one (a house).", "heat-engines-carnot");
  G("thermal reservoir|heat reservoir|hot reservoir|cold reservoir", "A body so large that taking heat from it or giving heat to it does not change its temperature, such as a furnace, a river or the outdoor air.", "heat-engines-carnot");
  G("Stirling cycle|Stirling engine", "An engine cycle of two isotherms and two constant-volume strokes (Robert Stirling, 1816); with an ideal regenerator it reaches the Carnot efficiency.", "heat-engines-carnot");
  G("Otto cycle", "The idealised petrol-engine cycle: adiabatic compression, heating at constant volume (combustion), adiabatic expansion and cooling at constant volume (exhaust).", "heat-engines-carnot");

  G("Einstein solid|Einstein model|Einstein's model of a solid", "A model of a crystal (Einstein, 1907) in which every atom is a quantum oscillator holding a whole number of equal energy quanta.", "boltzmann-factor");
  G("energy quantum|energy quanta|quantum of energy|quanta of energy", "The smallest packet of energy a quantum system can take or give, such as hf for an oscillator of frequency f.", "boltzmann-factor");
  G("partition function", "Z, the sum of the Boltzmann factors e^(−E/kT) over all states of a system; dividing by it turns Boltzmann factors into probabilities.", "boltzmann-factor");
  G("statistical mechanics|statistical physics", "The theory that explains heat, temperature and entropy by counting the microscopic states of very many particles and their probabilities.", "boltzmann-factor");

  G("Planck's law|Planck radiation law|Planck's radiation law", "The formula (Planck, 1900) for how much light a black body emits at each wavelength; its derivation needed light to come in packets of energy hf.", "blackbody-greenhouse");
  G("Wien's displacement law|Wien's law|Wien's displacement constant", "The peak of a black body's spectrum lies at the wavelength b/T, with b = 2.898 mm·K: hotter bodies glow bluer.", "blackbody-greenhouse");
  G("greenhouse effect", "The warming of a planet's surface because gases in its atmosphere absorb infrared from the surface and send part of it back down.", "blackbody-greenhouse");
  G("greenhouse gas|greenhouse gases", "A gas that absorbs and emits infrared radiation, such as water vapour, carbon dioxide, methane and nitrous oxide; nitrogen and oxygen are not.", "blackbody-greenhouse");
  G("albedo", "The fraction of incoming sunlight that a surface or planet reflects; about 0.3 for the Earth as a whole, near 0.9 for fresh snow.", "blackbody-greenhouse");
  G("radiative forcing|effective radiative forcing", "A change in the energy flowing into the climate system, in W/m², caused by a change such as more CO₂; about 3.9 W/m² for doubled CO₂ (IPCC AR6).", "blackbody-greenhouse");
  G("climate sensitivity|equilibrium climate sensitivity", "The eventual warming of the Earth's surface for a doubling of CO₂; IPCC AR6 best estimate 3 °C, likely 2.5 to 4 °C.", "blackbody-greenhouse");
  G("IPCC|Intergovernmental Panel on Climate Change", "The UN body, founded in 1988, that assesses the published research on climate change in regular reports.", "blackbody-greenhouse");
  G("effective temperature|effective emission temperature", "The temperature a black body would need to emit the same total radiation as a planet or star; about 255 K for the Earth, 5772 K for the Sun.", "blackbody-greenhouse");
  G("total solar irradiance|solar constant", "The power of sunlight on one square metre facing the Sun at Earth's distance, above the air: about 1361 W/m².", "blackbody-greenhouse");

  G("capacitor|capacitors|parallel-plate capacitor", "A component made of two conductors separated by an insulator; it stores equal and opposite charges, and energy in the field between them.", "capacitors");
  G("capacitance", "The charge a capacitor holds for each volt between its plates, C = Q/V, measured in farads.", "capacitors");
  G("farad|farads|picofarad|picofarads|microfarad|microfarads", "The SI unit of capacitance: one coulomb of charge per volt. Everyday capacitors hold picofarads to millifarads.", "capacitors");
  G("dielectric|dielectrics", "An electrical insulator placed in an electric field, especially between the plates of a capacitor, where its polarisation raises the capacitance.", "capacitors");
  G("Leyden jar|Leyden jars", "The first capacitor (1745–1746): a glass jar coated inside and outside with metal, which stores charge on the two coatings.", "capacitors");
  G("dielectric breakdown|breakdown field|dielectric strength", "The field at which an insulator stops insulating and a spark or current passes through it; about 3 MV/m for dry air.", "capacitors");
  G("bound charge|bound charges", "Charge that appears on the faces of a polarised insulator because its molecules' charges shift slightly; it cannot flow away.", "capacitors");
  G("supercapacitor|supercapacitors", "A capacitor that stores charge in extremely thin layers at the surface of porous electrodes, reaching thousands of farads.", "capacitors");

  window.GLOSSARY = out;
})();
