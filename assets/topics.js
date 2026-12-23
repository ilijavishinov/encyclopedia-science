// Site settings: written by tools/new_site.py (JSON between the SITE markers; the tools read it too).
//   title, brand (topbar HTML), tagline, key (prefix of the browser's saved settings), timeline (true, false, or
//   { segs: [[from, to, share], ...], ticks: [...], eras: [[from, to, "name"], ...] }), python, safetyFirst
window.SITE = /*SITE*/{
  "title": "Interactive Science Atlas",
  "brand": "Interactive <span>Science</span> Atlas",
  "tagline": "Physics and chemistry from the ground up, one idea per page, each with a live lab.",
  "key": "science",
  "timeline": true,
  "python": true,
  "safetyFirst": false,
  "skill": "science-page",
  "subject": "Physics and chemistry from the ground up, from units and motion to the quantum atom, from the periodic table to electrochemistry",
  "github": "ilijavishinov"
}/*SITE*/;

// Areas in learning order: written by tools/import_curriculum.py from research/curriculum.md (JSON between the CATS markers).
//   key: { name, short (timeline lanes and buttons), dir (folder under topics/), color (theme series slot "s1".."s8") }
window.CATS = /*CATS*/{
  "found": {"name": "Foundations: units, measurement and the language of physics", "short": "Foundations: units", "dir": "01-foundations", "color": "s1"},
  "motion": {"name": "Motion and forces", "short": "Motion and forces", "dir": "02-motion-forces", "color": "s2"},
  "mech": {"name": "Energy, momentum, rotation and gravity", "short": "Energy", "dir": "03-energy-momentum-rotation", "color": "s3"},
  "waves": {"name": "Fluids, oscillations, waves and sound", "short": "Fluids", "dir": "04-fluids-oscillations-waves", "color": "s4"},
  "thermo": {"name": "Heat, thermodynamics and statistical physics", "short": "Heat", "dir": "05-heat-thermodynamics", "color": "s5"},
  "em": {"name": "Electricity, magnetism and circuits", "short": "Electricity", "dir": "06-electricity-magnetism", "color": "s6"},
  "optics": {"name": "Light and optics", "short": "Light and optics", "dir": "07-light-optics", "color": "s7"},
  "quantum": {"name": "Relativity and quantum mechanics", "short": "Relativity", "dir": "08-relativity-quantum", "color": "s8"},
  "nuclear": {"name": "Atoms, nuclei, particles and the cosmos", "short": "Atoms", "dir": "09-atoms-nuclei-cosmos", "color": "s1"},
  "atoms": {"name": "Matter, atoms and the periodic table", "short": "Matter", "dir": "10-matter-periodic-table", "color": "s2"},
  "bond": {"name": "Bonding and molecular shape", "short": "Bonding", "dir": "11-bonding-shape", "color": "s3"},
  "stoich": {"name": "Reactions, the mole, gases and solutions", "short": "Reactions", "dir": "12-reactions-mole-solutions", "color": "s4"},
  "kinetics": {"name": "Energy, rates and equilibrium in reactions", "short": "Energy", "dir": "13-thermochem-kinetics-equilibrium", "color": "s5"},
  "acidredox": {"name": "Acids, bases, redox and electrochemistry", "short": "Acids", "dir": "14-acids-redox", "color": "s6"},
  "organic": {"name": "Organic chemistry, polymers and biochemistry", "short": "Organic chemistry", "dir": "15-organic-biochem", "color": "s7"},
  "materials": {"name": "Spectroscopy, nuclear chemistry and materials", "short": "Spectroscopy", "dir": "16-spectroscopy-materials", "color": "s8"}
}/*CATS*/;

// Registry of every topic page, appended by tools/newpage.py. Array order = the learning path (prev/next links).
// Area `dir` = its folder: topics/<dir>/<slug>/ holds the page (index.html) and, on sites with Python, its script.
// `year` (or null) places the page on the timeline; `who` and `paper` are the historical anchors (may be empty).
window.TOPICS = [
  { slug: "si-units", cat: "found", year: 1960, title: "SI units and prefixes",
    who: "11th General Conference on Weights and Measures (1960); SI revision (2019)", paper: "The International System of Units (SI Brochure, BIPM, 9th edition 2019)",
    blurb: "Seven base units, fixed by constants of nature, build every other unit; prefixes from pico to tera scale them in steps of a thousand." },
  { slug: "vectors", cat: "found", year: null, title: "Scalars and vectors",
    who: "Simon Stevin (1586); J. Willard Gibbs and Oliver Heaviside (1880s)", paper: "S. Stevin, De Beghinselen der Weeghconst (1586); J. W. Gibbs, Elements of Vector Analysis (1881–1884)",
    blurb: "Some quantities need a direction as well as a size: draw them as arrows, add them tip to tail and split them into x and y components." },
  { slug: "motion-graphs", cat: "motion", year: null, title: "Motion graphs: x–t, v–t and a–t",
    who: "Nicole Oresme (c. 1350); Galileo Galilei (1638)", paper: "N. Oresme, Tractatus de configurationibus qualitatum et motuum (c. 1350s)",
    blurb: "Three graphs of one motion, linked by slopes and areas: the slope of position is velocity, and the area under velocity is displacement." },
  { slug: "constant-acceleration", cat: "motion", year: null, title: "Acceleration and the constant-acceleration equations",
    who: "Merton College scholars (1330s); Galileo Galilei (1638)", paper: "Galileo Galilei, Discorsi e dimostrazioni matematiche intorno a due nuove scienze (1638), Third Day",
    blurb: "What acceleration is, and the four equations that tie distance, time, starting speed, final speed and acceleration together when the acceleration stays constant." },
  { slug: "projectile-motion", cat: "motion", year: 1638, title: "Projectile motion",
    who: "Galileo Galilei (1638)", paper: "Discorsi e dimostrazioni matematiche intorno a due nuove scienze (1638), Fourth Day",
    blurb: "A thrown ball moves sideways at a constant velocity while it falls freely up and down; together the two motions make a parabola." },
  { slug: "newtons-second-law", cat: "motion", year: 1687, title: "Newton's second law: F = ma",
    who: "Isaac Newton (1687)", paper: "Philosophiae Naturalis Principia Mathematica (1687)",
    blurb: "Add up every force on an object: the net force, divided by the mass, is the acceleration, and it points the same way." },
  { slug: "energy-conservation", cat: "mech", year: 1847, title: "Potential energy and conservation of energy",
    who: "Julius Robert Mayer (1842), James Prescott Joule (1843–1850), Hermann von Helmholtz (1847)", paper: "H. von Helmholtz, Über die Erhaltung der Kraft (1847)",
    blurb: "Height turns into speed and back again; friction turns some of it into heat, but the total amount of energy never changes." },
  { slug: "momentum-collisions", cat: "mech", year: 1668, title: "Conservation of momentum and collisions",
    who: "John Wallis, Christopher Wren and Christiaan Huygens (1668–1669)", paper: "A summary account of the general laws of motion, Philosophical Transactions of the Royal Society (1668–1669)",
    blurb: "In a collision the two bodies push each other equally hard for the same time, so the total momentum never changes; kinetic energy survives only if the collision is elastic." },
  { slug: "universal-gravitation", cat: "mech", year: 1687, title: "Newton's law of universal gravitation",
    who: "Isaac Newton (1687); Henry Cavendish (1798)", paper: "Philosophiae Naturalis Principia Mathematica, Book III (1687)",
    blurb: "Every mass pulls on every other with a force proportional to both masses and falling off with the square of the distance; the same law makes apples fall and keeps the Moon in orbit." },
  { slug: "simple-harmonic-motion", cat: "waves", year: 1678, title: "Simple harmonic motion",
    who: "Robert Hooke (1678), Christiaan Huygens (1673)", paper: "R. Hooke, Lectures de Potentia Restitutiva, or of Spring (1678)",
    blurb: "A pull back that grows in step with the stretch makes a mass swing in a perfect sine wave, and big swings take exactly as long as small ones." },
  { slug: "traveling-waves", cat: "waves", year: 1747, title: "Travelling waves",
    who: "Jean le Rond d'Alembert (1747)", paper: "Recherches sur la courbe que forme une corde tendue mise en vibration (1747)",
    blurb: "A shake at one end of a rope runs along it as a wave: the pattern and the energy travel, while each bit of rope only bobs in place." },
  { slug: "kinetic-theory", cat: "thermo", year: 1857, title: "Kinetic theory of gases",
    who: "Daniel Bernoulli (1738), Rudolf Clausius (1857), James Clerk Maxwell (1860)", paper: "R. Clausius, Über die Art der Bewegung, welche wir Wärme nennen (1857)",
    blurb: "A gas presses on its container because countless molecules drum against the walls, and its temperature measures how hard they hit." },
  { slug: "first-law-thermodynamics", cat: "thermo", year: 1850, title: "Internal energy, heat and work: the first law",
    who: "Rudolf Clausius (1850), after J. R. Mayer, J. P. Joule and H. von Helmholtz", paper: "R. Clausius, Über die bewegende Kraft der Wärme (1850)",
    blurb: "Heat put into a gas is never lost: it either warms the gas or makes it push something, and the two parts always add up." },
  { slug: "entropy-second-law", cat: "thermo", year: 1865, title: "Entropy and the second law",
    who: "Rudolf Clausius (1865), Ludwig Boltzmann (1877)", paper: "R. Clausius, Über verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie (1865)",
    blurb: "A gas spreads into an empty space and never gathers back by itself, simply because spread-out arrangements outnumber gathered ones beyond imagination." },
];

// The learning path follows the area order above; within an area, the order written here.
(function () {
  const order = Object.keys(window.CATS);
  const pos = new Map(window.TOPICS.map((t, i) => [t, i]));
  window.TOPICS.sort((a, b) => order.indexOf(a.cat) - order.indexOf(b.cat) || pos.get(a) - pos.get(b));
})();
