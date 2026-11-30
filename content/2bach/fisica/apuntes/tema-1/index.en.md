---
title: "Topic 1: Gravitational field"
description: "Topic 1 of Physics in the 2nd year of Bachillerato: from epicycles to Newton, Kepler's laws and angular momentum, the law of universal gravitation, gravitational field and potential, satellites, escape velocity and how it comes up in the PAU in Andalusia."
summary: "Kepler and angular momentum, universal gravitation, field and potential, satellites and escape velocity, with PAU exam questions."
date: 2026-11-29
weight: 10
tema: 1
materia: ["fisica"]
pdf: "apuntes-campo-gravitatorio.pdf"
paginas: 20
tags: ["gravitation", "Kepler's laws", "angular momentum", "satellites", "escape velocity"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block A"
  pregunta: "Why does the same force that makes an apple fall keep the Moon going round without ever falling?"
  texto: "Newton dared to think that the physics of the heavens and the physics of the Earth are the same. With a single law he explained the orbits Kepler had described, the weight of bodies and the tides. Today we use it to put satellites into orbit."
  figura: "apertura-en.svg"
  figura_alt: "Elliptical orbit of a planet with the Sun at one focus. Two shaded sectors, one long and narrow near aphelion and one short and wide near perihelion, have the same area; the speed at perihelion is much greater than at aphelion."
  figura_pie: "Kepler's second law: in equal times, the radius vector sweeps out equal areas. The planet moves faster near the Sun."
  cita:
    texto: "Hitherto we have explained the phenomena of the heavens and of our sea by the power of gravity, but have not yet assigned the cause of this power."
    autor: "Isaac Newton"
    obra: "*Principia*, General Scholium, 1713 (trans. Motte, 1729)"
  pau:
    n: 38
    de: 39
    texto: "Andalusian PAU papers since 2020 include at least one part on this topic. It is the most frequent topic in block A."
---

{{< katex >}}

## 1.1 From epicycles to gravitation

For almost fourteen centuries Ptolemy’s model was accepted: a motionless Earth at the centre and the planets moving in circles on top of other circles, the *epicycles*. With them he explained *retrograde motion*: seen from the Earth, every so often a planet seems to slow down, move backwards for a few weeks and then move forward again. The model worked for predicting positions, but it kept needing more circles to match what was observed.

{{< margen >}}Copernicus published his model in 1543, the year he died. His heliocentric system still used circular orbits and epicycles.{{< /margen >}}

In 1543 Copernicus proposed putting the Sun at the centre. Retrograde motion could then be explained without epicycles: it is a perspective effect seen when the Earth overtakes an outer planet, or when an inner planet overtakes the Earth. Tycho Brahe, without a telescope, spent twenty years measuring the positions of the planets with unprecedented precision. Using those data, Kepler discovered that orbits are not circles but ellipses. Galileo, with a telescope, saw moons going round Jupiter and observed that Venus shows a full set of phases, like the Moon: that is impossible if Venus goes round the Earth, so Ptolemy’s model was ruled out.

{{< margen >}}Kepler *described* how the planets move; Newton explained *why* they move that way.{{< /margen >}}

The cause was still missing. In 1687 Newton found it: the same force that makes bodies fall on Earth keeps the Moon in its orbit and the planets going round the Sun. Kepler’s laws became consequences of a single law, the law of universal gravitation. A century later, Cavendish measured in the laboratory the constant \(G\) that appears in it.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 150, Ptolemy, the Almagest with the Earth at the centre; 1543, Copernicus, the Sun at the centre; 1601, Tycho Brahe, very precise observations; 1609, Kepler, elliptical orbits; 1610, Galileo, moons of Jupiter; 1687, Newton, universal gravitation; 1798, Cavendish measures G." pie="Two thousand years of astronomy up to the law of gravitation. Dates are those of the publication of each work or of the discovery." >}}

## 1.2 Kepler’s laws and angular momentum

### Kepler’s three laws

Kepler derived his laws from Tycho Brahe’s observations. They describe how the planets move round the Sun, but they apply to any body orbiting another because of gravity: the Moon round the Earth or an artificial satellite.

- **First law (of orbits).** Planets move in elliptical orbits with the Sun at one focus.
- **Second law (of areas).** The radius vector joining the Sun and a planet sweeps out equal areas in equal times.
- **Third law (of periods).** The square of the period is proportional to the cube of the semi-major axis of the orbit: <span class="nw">\(T^2 = K\,a^3\),</span> with the same constant \(K\) for every planet.

{{< figura src="elipse-en.svg" alt="Elliptical orbit with the Sun at one focus and the other focus empty. P is perihelion and A aphelion; the semi-major axis a, the semi-minor axis b and the distances rP and rA to the Sun are marked. Two shaded areas are swept out in the same time." ancho="400" pie="Elliptical orbit. P is perihelion (the point closest to the Sun) and A is aphelion (the farthest); \(a\) is the semi-major axis. The two shaded areas are swept out in the same time." >}}

{{< margen >}}Planetary orbits are nearly circular ellipses: the Earth’s differs from a circle by less than 2 %. That is why problems treat them as circles, with <span class="nw">\(a = r\).</span>{{< /margen >}}

A consequence of the second law: near the Sun the radius vector is short, so the planet has to cover more arc in the same time. The planet moves **fastest at perihelion** and slowest at aphelion.

### Angular momentum of a particle

{{< margen nota "Vector product" >}}<span class="nw">\(|\vec r\times\vec v| = r\,v\sin\theta\).</span> Its direction is perpendicular to the plane of \(\vec r\) and <span class="nw">\(\vec v\);</span> its sense is given by the right-hand rule.{{< /margen >}}

The angular momentum of a particle of mass \(m\) about a point O is the vector product of its position vector and its momentum:

{{< formula >}}\vec L = \vec r\times m\,\vec v \qquad L = m\,r\,v\sin\theta{{< /formula >}}

where \(\theta\) is the angle between \(\vec r\) and <span class="nw">\(\vec v\).</span> It is measured in kg·m²·s⁻¹. In a circular orbit, and at perihelion and aphelion in an elliptical one, \(\vec r\) and \(\vec v\) are perpendicular: <span class="nw">\(L = m\,r\,v\).</span>

{{< figura src="momento-angular.svg" alt="A particle with position vector r relative to point O and velocity v, both in one plane; the angular momentum L is perpendicular to that plane." ancho="280" pie="Angular momentum is perpendicular to the plane formed by \(\vec r\) and \(\vec v\)." >}}

### Central forces and conservation of angular momentum

{{< margen >}}Torque: <span class="nw">\(\vec M = \vec r\times\vec F\).</span> It is to rotation what force is to translation.{{< /margen >}}

Angular momentum changes if a torque acts on the particle: <span class="nw">\(d\vec L/dt = \vec r\times\vec F\).</span> A **central force** always points towards the same point, the centre of force. If we take O at that centre, \(\vec r\) and \(\vec F\) are parallel and their vector product is zero:

{{< clave "Conservation of angular momentum" >}}
If only a central force acts on a particle, its angular momentum about the centre of force is constant. The gravitational force is central, so a planet’s angular momentum about the Sun is conserved.
{{< /clave >}}

{{< margen pau >}}Relating the speeds at perihelion and aphelion: P4. The angular momentum of a satellite: P16.{{< /margen >}}

A constant \(\vec L\) has three consequences:

- **Constant direction:** \(\vec r\) and \(\vec v\) always lie in the same plane. The orbit is flat.
- **Constant magnitude:** at perihelion and aphelion, <span class="nw">\(m\,r_P\,v_P = m\,r_A\,v_A\),</span> that is, <span class="nw">\(r_P\,v_P = r_A\,v_A\).</span> Since \(r_P < r_A\), the speed is greater at perihelion.
- **Kepler’s second law:** the area swept out by the radius vector per unit time is \(L/(2m)\). If \(L\) is constant, equal areas are swept out in equal times.

{{< resuelto "1.1" "Halley’s comet" >}}
Halley’s comet passes perihelion at \(8.8\cdot 10^{10}\ \mathrm{m}\) from the Sun at a speed of 54.5 km/s. Its aphelion is at <span class="nw">\(5.25\cdot 10^{12}\ \mathrm{m}\).</span> How fast does it move at aphelion?
<!-- resolucion -->
The gravitational force is central: the comet’s angular momentum is conserved. At perihelion and aphelion, <span class="nw">\(\vec r\perp\vec v\):</span>

\[
v_A = \frac{r_P\,v_P}{r_A} = \frac{8.8\cdot 10^{10}\cdot 54.5}{5.25\cdot 10^{12}} = 0.914\ \mathrm{km/s}
\]

It moves about 60 times more slowly than at perihelion. Its period is about 76 years.
{{< /resuelto >}}

## 1.3 The law of universal gravitation

{{< margen nota "Gravitational constant" >}}<span class="nw">\(G = 6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\).</span> It is so small that the attraction between everyday objects cannot be noticed.{{< /margen >}}

Any two bodies attract each other with a force proportional to the product of their masses and inversely proportional to the square of the distance between them:

{{< formula >}}F = G\,\frac{M\,m}{r^2} \qquad \vec F = -\,G\,\frac{M\,m}{r^2}\,\vec u_r{{< /formula >}}

In vector form, \(\vec u_r\) is a unit vector pointing from the mass that exerts the force towards the mass that feels it; the minus sign means the force is attractive.

{{< figura src="fuerza-gravitatoria.svg" alt="Two masses, M and m, a distance r apart; each attracts the other with a force of the same magnitude and opposite direction." ancho="330" pie="Each mass attracts the other with a force of the same magnitude and opposite direction (Newton’s third law)." >}}

### Features of the gravitational force

{{< margen error >}}Saying the force is proportional to the distance or its square. It is *inversely* proportional to the square: at twice the distance, a quarter of the force.{{< /margen >}}
{{< margen pau >}}The features of the gravitational force are asked as a short question: P3.{{< /margen >}}

- It is always **attractive**.
- It is **central**: it acts along the line joining the two masses.
- It acts **at a distance** and has infinite range, although it decreases with the square of the distance.
- It is **conservative**: its work does not depend on the path (section 1.5).
- It is the weakest of the fundamental interactions, but it dominates on large scales because masses always add up.

### Several masses: the superposition principle

The force that several masses exert on a mass \(m\) is the *vector* sum of the forces each would exert on its own: \(\vec F = \vec F_1 + \vec F_2 + \dots\) Each force is worked out as if the others did not exist, and then they are added by components. In the PAU there are at most two masses acting on a third.

## 1.4 The gravitational field

{{< margen >}}The field is how we explain action at a distance: the mass \(M\) changes the space around it, and any other mass that arrives there feels a force.{{< /margen >}}

A mass \(M\) creates a **gravitational field** around it. The **field strength** at a point is the force that would act on a unit mass placed there:

{{< formula >}}\vec g = \frac{\vec F}{m} = -\,G\,\frac{M}{r^2}\,\vec u_r \qquad g = G\,\frac{M}{r^2}{{< /formula >}}

It is measured in N/kg, which is the same as m/s². Once the field is known, the force on any mass \(m\) is <span class="nw">\(\vec F = m\,\vec g\).</span>

### Field lines

{{< margen error >}}Drawing field lines coming out of the mass. The gravitational field points *towards* the mass that creates it: the lines go inwards.{{< /margen >}}

The field is represented by lines that are tangent to \(\vec g\) at every point. For a point mass they are radial straight lines pointing towards the mass. They are closer together where the field is stronger and never cross: at each point the field has a single value.

{{< figura src="lineas-campo-en.svg" alt="A point mass M with radial field lines pointing towards it and dashed concentric circles, the equipotential surfaces." ancho="330" pie="Field lines (radial and inward) and equipotential surfaces (spheres centred on the mass) of a point mass. The lines cross the equipotentials at right angles." >}}

### The field of several masses

{{< margen >}}The PAU almost always says “using a diagram” or “draw the field”. A diagram with correctly oriented vectors earns marks.{{< /margen >}}
{{< margen pau >}}The field of two masses at a point: P10, P12 and P14. It is the most common problem in block A.{{< /margen >}}

Like the force, the field obeys the superposition principle: \(\vec g = \vec g_1 + \vec g_2 + \dots\) The method is always the same:

1. A diagram with the masses, the point and the vectors \(\vec g_1\) and <span class="nw">\(\vec g_2\),</span> each pointing towards its mass.
2. The distance from each mass to the point and the magnitude of each field, <span class="nw">\(g_i = G\,M_i/r_i^2\).</span>
3. The components of each vector (with the cosines and sines given by the geometry of the diagram).
4. Add the components and, if asked, find the magnitude and direction of the total field.

{{< figura src="superposicion.svg" alt="Two equal masses at A(0,0) and B(6,0) and the point P(3,4). From P, the field of A points towards A and the field of B towards B; their sum, the total field, points straight down." ancho="290" pie="Example 1.3. By symmetry, the horizontal components cancel and the total field points downwards." >}}

{{< resuelto "1.3" "The field of two masses at a point" >}}
Two 5 kg masses are at A(0, 0) m and B(6, 0) m. Find the gravitational field at P(3, 4) m.
<!-- resolucion -->
Look for symmetry before calculating: it halves the work. Both masses are the same distance from P, <span class="nw">\(r = \sqrt{3^2 + 4^2} = 5\ \mathrm{m}\).</span> Each field is

\[
\begin{aligned}
g_A = g_B &= G\,\frac{M}{r^2} = 6.67\cdot 10^{-11}\cdot\frac{5}{25}\\
&= 1.334\cdot 10^{-11}\ \mathrm{N/kg}
\end{aligned}
\]

The \(x\) components are equal and opposite. The \(y\) components point downwards and are <span class="nw">\(g\cos\varphi\),</span> with <span class="nw">\(\cos\varphi = 4/5\):</span>

\[
\begin{aligned}
\vec g &= -\,2\cdot 1.334\cdot 10^{-11}\cdot\tfrac45\;\vec j\\
&= -2.13\cdot 10^{-11}\,\vec j\ \ \mathrm{N/kg}
\end{aligned}
\]
{{< /resuelto >}}

### Point of zero field between two masses

{{< margen >}}On the line through two masses, the field can only be zero *between* them, because outside that segment both fields point the same way.{{< /margen >}}

Between two masses, their fields point in opposite directions. There is a point P where they have the same magnitude and the total field is zero. If the masses are \(m\) and <span class="nw">\(M = n\,m\),</span> a distance \(d\) apart, and P is a distance \(x\) from <span class="nw">\(m\):</span>

{{< figura src="campo-nulo.svg" alt="A mass m on the left and a mass M = n m on the right, a distance d apart. At point P, a distance x from m, the fields of the two masses are equal and opposite." ancho="400" pie="Zero field: the fields of the two masses have equal magnitude and opposite directions." >}}

\[
\begin{aligned}
G\,\frac{m}{x^2} &= G\,\frac{n\,m}{(d - x)^2}\\
(d - x)^2 &= n\,x^2 \;\Longrightarrow\; d - x = \sqrt n\,x
\end{aligned}
\]

{{< formula >}}x = \frac{d}{1 + \sqrt n}{{< /formula >}}

{{< margen pau >}}Point of zero field: P1, P13 and P22 (the Orion spacecraft between the Earth and the Moon).{{< /margen >}}

The point is always closer to the smaller mass. If \(n\) is a perfect square, the calculation is immediate: with <span class="nw">\(M = 9\,m\),</span> <span class="nw">\(x = d/4\).</span>

### The field at the surface and at a height

{{< margen pau >}}You are not asked to derive the expression for the Earth’s field: just apply \(g = G\,M/r^2\) with \(r\) measured from the centre.{{< /margen >}}

A spherical planet of mass \(M\) and radius \(R\) creates outside it the same field as if all its mass were at the centre. At the surface and at a height <span class="nw">\(h\):</span>

\[
\begin{aligned}
g_0 &= G\,\frac{M}{R^2}\\
g(h) &= G\,\frac{M}{(R + h)^2} = g_0\,\frac{R^2}{(R + h)^2}
\end{aligned}
\]

{{< margen error >}}Using the height \(h\) instead of the distance to the centre, <span class="nw">\(r = R + h\).</span>{{< /margen >}}

From \(g_0 = G\,M/R^2\) we get a very useful relation, <span class="nw">\(G\,M = g_0\,R^2\),</span> which lets you solve problems without knowing \(G\) or the planet’s mass.

{{< margen pau >}}Comparing planets, or the Earth with the Moon: P8 and P21.{{< /margen >}}

**Comparing planets.** If a planet has \(k\) times the mass and \(j\) times the radius of another, the gravity at its surface is \(k/j^2\) times the other’s. Write the ratio of the two expressions and simplify: \(G\) disappears.

{{< margen >}}On the Space Station, about 400 km up, gravity is almost 90 % of its value at the surface: <span class="nw">\(g = 9.8\cdot(6370/6770)^2 = 8.68\ \mathrm{m/s^2}\).</span>{{< /margen >}}

{{< ampliacion "What about inside the Earth?" >}}
If the Earth were a sphere of uniform density, as you went down towards the centre only the mass “below” you would attract you, and that mass is proportional to <span class="nw">\(r^3\).</span> The field would be <span class="nw">\(g = g_0\,r/R\):</span> it grows linearly from zero at the centre to \(g_0\) at the surface, and outside it falls off as <span class="nw">\(1/r^2\).</span>

![Graph of g against r: a straight line from the origin up to g0 at r = R and, beyond that, a curve falling off as 1/r²](g-interior.svg)
{{< /ampliacion >}}

## 1.5 Gravitational potential energy and potential

### Gravitational potential energy

{{< margen >}}Remember from topic 0: <span class="nw">\(W_{\text{cons}}(A\to B) = -\,\Delta E_p\).</span>{{< /margen >}}

The gravitational force is conservative: the work it does when taking a mass \(m\) from A to B depends only on the distances \(r_A\) and \(r_B\) to the centre of <span class="nw">\(M\).</span> It has an associated potential energy:

{{< formula >}}E_p = -\,G\,\frac{M\,m}{r}{{< /formula >}}

{{< margen error >}}Using \(E_p = m\,g\,h\) for satellites. That expression only works near the surface, where \(g\) is constant.{{< /margen >}}

The zero <span class="nw">(\(E_p = 0\))</span> is at infinity. That is why gravitational potential energy is **always negative**: separating the two masses to infinity takes energy. As the masses get closer, \(E_p\) becomes more negative (decreases); as they move apart, it increases towards zero.

**Link with <span class="nw">\(m\,g\,h\).</span>** Near the surface, for a height \(h\) much smaller than <span class="nw">\(R\),</span> the potential energy difference between the surface and height \(h\) is <span class="nw">\(\Delta E_p \approx m\,g_0\,h\).</span> The expression from topic 0 is a special case of this one.

### Gravitational potential

The **gravitational potential** at a point is the potential energy a unit mass would have there:

{{< formula >}}V = \frac{E_p}{m} = -\,G\,\frac{M}{r}{{< /formula >}}

It is measured in J/kg. It is a **scalar**: the potential of several masses is the algebraic sum of the potentials of each, with no vectors or components:

\[
V = V_1 + V_2 = -\,G\left(\frac{M_1}{r_1} + \frac{M_2}{r_2}\right)
\]

{{< margen pau >}}The potential is never zero at a finite distance: questions P1 and P2.{{< /margen >}}

Since every term is negative, the potential created by masses **is not zero anywhere** at a finite distance. Notice the difference with the field: between two masses there is a point of zero field, but the potential there is negative.

{{< figura src="potencial-en.svg" alt="Graph of the potential V against the distance r from the centre of a planet of radius R: it is minus G M over R at the surface and rises towards zero without reaching it." ancho="330" pie="The potential of a planet against the distance from its centre. It is negative and tends to zero at infinity." >}}

### Work and potential difference

{{< margen nota "Sign of the work" >}}If \(m\) moves towards \(M\) on its own, the field does positive work and \(E_p\) decreases. To move it away, work must be done from outside.{{< /margen >}}

The work done by the field when taking a mass \(m\) from A to B is

{{< formula >}}W_{A\to B} = -\,\Delta E_p = m\,(V_A - V_B){{< /formula >}}

The work an external agent must do to move it, without changing its kinetic energy, is the opposite.

### Equipotential surfaces and the field–potential relation

{{< margen >}}Two equipotential surfaces cannot cross: at the crossing point the potential would have two values.{{< /margen >}}

Points with the same potential form **equipotential surfaces**. For a point mass they are spheres centred on it (figure in section 1.4). Moving a mass along an equipotential takes no work, because <span class="nw">\(\Delta V = 0\),</span> which is why field lines cross them at right angles.

In one dimension, field and potential are related by <span class="nw">\(g = -\,dV/dr\):</span> the field points towards decreasing potential. If the potential is the same at two points, we cannot conclude anything about the field: we have to look at how \(V\) changes around them.

{{< resuelto "1.5" "Potential and work with two masses" >}}
For the two 5 kg masses in example 1.3, find the potential at P(3, 4) m and the work done by the field when a 1 kg mass comes from infinity to P.
<!-- resolucion -->
Each mass is 5 m from P. The potential is the sum of the two:

\[
V_P = -\,G\,\frac{5}{5} - G\,\frac{5}{5} = -1.33\cdot 10^{-10}\ \mathrm{J/kg}
\]

Work done by the field, with <span class="nw">\(V_\infty = 0\):</span>

\[
W_{\infty\to P} = m\,(V_\infty - V_P) = 1.33\cdot 10^{-10}\ \mathrm{J}
\]

It is positive: the mass comes in on its own, attracted by the other two.
{{< /resuelto >}}

## 1.6 Satellites and orbits

### Orbital speed and period

A satellite of mass \(m\) in a circular orbit of radius \(r\) round a planet of mass \(M\) feels only the gravitational force, which acts as the centripetal force:

{{< figura src="orbita.svg" alt="A satellite in a circular orbit of radius r = R + h round a planet of radius R. The gravitational force points to the centre and the velocity is tangent to the orbit." ancho="270" pie="A satellite in a circular orbit. The gravitational force points to the centre and the velocity is tangent to the orbit." >}}

\[
G\,\frac{M\,m}{r^2} = m\,\frac{v^2}{r}
\;\Longrightarrow\;
\boxed{v = \sqrt{\frac{G\,M}{r}}}
\]

{{< margen error >}}Thinking a heavier satellite needs more speed. The satellite’s mass cancels: orbital speed depends only on \(M\) and <span class="nw">\(r\).</span>{{< /margen >}}

Orbital speed does not depend on the satellite’s mass and is smaller the farther out the orbit is. Since in uniform circular motion <span class="nw">\(v = 2\pi r/T\):</span>

\[
\frac{2\pi r}{T} = \sqrt{\frac{G\,M}{r}}
\;\Longrightarrow\;
T^2 = \frac{4\pi^2}{G\,M}\,r^3
\]

{{< margen >}}This is Kepler’s third law with the value of the constant: <span class="nw">\(K = 4\pi^2/(G\,M)\).</span> It depends on the mass of the central body.{{< /margen >}}
{{< margen pau >}}Kepler’s third law: P5. Radius and speed from the period: P16 and P18.{{< /margen >}}

This is **Kepler’s third law**, now derived. For two satellites of the same planet, <span class="nw">\(T_1^2/T_2^2 = r_1^3/r_2^3\).</span>

### Geostationary satellites

{{< margen >}}With the sidereal day, 23 h 56 min, the actual rotation period, you get \(r = 42\,200\) km. The PAU uses \(T = 24\) h.{{< /margen >}}

A **geostationary** satellite always stays above the same point on the equator. To do so it must orbit in the plane of the equator, in the same direction as the Earth and with the same period, one day. With \(T = 24\) h:

\[
\begin{aligned}
r &= \sqrt[3]{\frac{G\,M_T\,T^2}{4\pi^2}} = 4.23\cdot 10^{7}\ \mathrm{m}\\
h &= r - R_T \approx 35\,900\ \mathrm{km}
\end{aligned}
\]

All geostationary satellites are at the same height. They are used for communications and weather forecasting. By height, Earth satellite orbits are classified as follows; notice how the period grows with height, as Kepler’s third law says.

{{< margen pau >}}A stationary orbit round Jupiter: P17.{{< /margen >}}

| Orbit | Height | Period | Uses |
| :--- | :--- | :--- | :--- |
| **Low** (LEO) | 200–2000 km | 1.5–2 h | Earth observation, the International Space Station (about 400 km), satellite internet |
| **Medium** (MEO) | 2000–35 000 km | 2–24 h | Navigation: GPS (about 20 200 km) and Galileo (about 23 200 km) |
| **Geostationary** (GEO) | 35 900 km | 24 h | Communications, television, weather (Meteosat) |

### The energy of a satellite

{{< margen >}}\(E_c = -\,\tfrac12 E_p\) and <span class="nw">\(E_m = \tfrac12 E_p = -\,E_c\),</span> for any circular orbit. <span class="nw">(\(E_c\),</span> as in the Spanish PDF, is kinetic energy.){{< /margen >}}

From \(v^2 = G\,M/r\) we get the satellite’s kinetic energy, and from it its mechanical energy:

\[
\begin{aligned}
E_c &= \tfrac12\,m\,v^2 = \frac{G\,M\,m}{2\,r} \qquad E_p = -\,\frac{G\,M\,m}{r}\\
E_m &= E_c + E_p = -\,\frac{G\,M\,m}{2\,r}
\end{aligned}
\]

The mechanical energy is negative: the satellite is *bound* to the planet. As the orbital radius increases, \(E_c\) decreases, \(E_p\) increases and \(E_m\) increases (becomes less negative).

{{< figura src="energias-satelite.svg" alt="Graph of a satellite’s energies against orbital radius: kinetic energy is positive and decreases; potential and mechanical energy are negative and rise towards zero; mechanical energy is half the potential energy." ancho="290" pie="Energies of a satellite in a circular orbit against radius. \(E_c\) decreases farther out; \(E_p\) and \(E_m\) rise towards zero." >}}

{{< margen error >}}Working out the energy needed to put a satellite into orbit as the change in potential energy. The satellite also has to gain the orbit’s kinetic energy: use <span class="nw">\(E_m\).</span>{{< /margen >}}
{{< margen pau >}}The energy of a satellite in its orbit: P6 and P15.{{< /margen >}}

**Putting a satellite into orbit or changing its orbit.** The energy needed is the difference in mechanical energy between the final and initial states. From the surface (ignoring the Earth’s rotation) to an orbit of radius <span class="nw">\(r\),</span> it is called the **launch energy** (in Spanish, *energía de satelización*):

\[
\begin{aligned}
E_s &= -\,\frac{G\,M\,m}{2\,r} + \frac{G\,M\,m}{R}\\
&= G\,M\,m\left(\frac{1}{R} - \frac{1}{2\,r}\right)
\end{aligned}
\]

And to go from an orbit \(r_1\) to a farther one <span class="nw">\(r_2\):</span> <span class="nw">\(\Delta E = \dfrac{G\,M\,m}{2}\left(\dfrac{1}{r_1} - \dfrac{1}{r_2}\right)\).</span>

### Escape velocity

{{< margen >}}For the Earth, \(v_e = 11.2\) km/s. It does not depend on the mass of the body launched or on the launch direction.{{< /margen >}}

The **escape velocity** is the minimum speed a body must be given to move away from the planet for ever: to reach infinity with zero speed. Using mechanical energy, from the surface:

\[
\begin{aligned}
\tfrac12\,m\,v_e^2 - G\,\frac{M\,m}{R} &= 0\\
v_e &= \boxed{\sqrt{\frac{2\,G\,M}{R}} = \sqrt{2\,g_0\,R}}
\end{aligned}
\]

{{< margen pau >}}Escape velocity: P8, P18, P19, P20 and P21. Its relation to orbital speed: P7.{{< /margen >}}

From an orbit of radius <span class="nw">\(r\),</span> the escape velocity is <span class="nw">\(\sqrt{2\,G\,M/r}\),</span> which is \(\sqrt2\) times the orbital speed: <span class="nw">\(v_e = \sqrt2\;v_{\text{orbit}}\).</span>

{{< resuelto "1.6" "A navigation satellite" >}}
A 1000 kg satellite goes round the Earth twice a day. Find the radius of its orbit, its speed and its mechanical energy. Data: <span class="nw">\(G = 6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> <span class="nw">\(M_T = 5.98\cdot 10^{24}\ \mathrm{kg}\).</span>
<!-- resolucion -->
Period: <span class="nw">\(T = 12\ \mathrm{h} = 43\,200\ \mathrm{s}\).</span> From Kepler’s third law:

\[
\begin{aligned}
r &= \sqrt[3]{\frac{G\,M_T\,T^2}{4\pi^2}}\\
&= \sqrt[3]{\frac{6.67\cdot 10^{-11}\cdot 5.98\cdot 10^{24}\cdot 43\,200^2}{4\pi^2}}\\
&= 2.66\cdot 10^{7}\ \mathrm{m}
\end{aligned}
\]

\[
\begin{aligned}
v &= \sqrt{\frac{G\,M_T}{r}} = 3.87\cdot 10^{3}\ \mathrm{m/s}\\
E_m &= -\,\frac{G\,M_T\,m}{2\,r} = -7.49\cdot 10^{9}\ \mathrm{J}
\end{aligned}
\]

GPS satellites orbit with a period of about 12 hours.
{{< /resuelto >}}

{{< ampliacion "Why do astronauts float?" >}}
On the Space Station gravity is 8.7 m/s², yet the astronauts float. The station and everything inside it are in continuous free fall: they fall towards the Earth with the same acceleration, while their horizontal speed means they never reach the ground. Because the floor falls at the same rate as they do, it does not push on them and they do not feel their weight. This is *apparent weightlessness*: the gravitational force is still there, and it is exactly what keeps them in orbit.
{{< /ampliacion >}}

{{< ampliacion "Open and closed orbits" >}}
The sign of the mechanical energy decides the type of path. If \(E_m < 0\), the body is bound and follows an ellipse (or a circle). If \(E_m = 0\), it just escapes, with zero speed at infinity: a parabolic path. If \(E_m > 0\), it escapes with speed to spare: a hyperbolic path, like some comets that pass close to the Sun only once.
{{< /ampliacion >}}

## 1.7 How to solve a gravitation problem

Almost every gravitation problem in block A is one of these three types.

**Two masses and a point.** Field, force, potential or work at a point.

- A diagram with coordinates, distances and vectors. Field and force are vectors: add them by components.
- Potential and potential energy are scalars: add them with their signs, no components.
- Work done by the field: <span class="nw">\(W_{A\to B} = m\,(V_A - V_B)\).</span> Check the sign: positive if the mass moves towards the others.

{{< margen error >}}Leaving the period in hours or the height in kilometres. \(T\) in seconds and \(r\) in metres, measured from the centre.{{< /margen >}}

**Satellites.**

- Starting point: <span class="nw">\(F_g = F_c\),</span> which gives <span class="nw">\(v\),</span> \(T\) (or <span class="nw">\(r\))</span> and Kepler’s third law.
- Energies: <span class="nw">\(E_c = G M m/(2r)\),</span> <span class="nw">\(E_p = -G M m/r\),</span> <span class="nw">\(E_m = -G M m/(2r)\).</span>
- Energy to launch or change orbit: the difference in mechanical energies.

**Comparing planets or satellites (short questions).**

- Write the expression for the quantity <span class="nw">(\(g\),</span> <span class="nw">\(v_e\),</span> <span class="nw">\(v\),</span> <span class="nw">\(T\)…)</span> in both cases.
- Divide one by the other: \(G\) and whatever is the same cancels.
- Substitute the relations given in the question and explain the result.

{{< resuelto "1.8" "A comparison question" >}}
A planet has twice the mass and twice the radius of the Earth. How does the escape velocity from its surface compare with the Earth’s?
<!-- resolucion -->
\[
\frac{v_{e,P}}{v_{e,T}} = \sqrt{\frac{M_P}{M_T}\cdot\frac{R_T}{R_P}} = \sqrt{2\cdot\tfrac12} = 1
\]

The escape velocity is the same as on the Earth: the extra mass is offset by the extra radius.
{{< /resuelto >}}

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, the data are <span class="nw">\(G = 6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> \(M_T = 5.98\cdot 10^{24}\) kg and \(R_T = 6370\) km. Try them before opening the answer.

{{< pau n="1" ref="June 2025 · Main exam" apartado="Block A, part a)" >}}
Consider two equal point masses a certain distance apart. Reason whether the following statements are true: *i)* the gravitational field is zero only at the midpoint between the two masses; *ii)* the gravitational potential is zero only at an infinite distance.
<!-- solucion -->
*i)* True, at a finite distance: between the masses the two fields point in opposite directions, and only at the midpoint do they have the same magnitude; outside the segment they point the same way. *ii)* True: \(V = -G\,m\,(1/r_1 + 1/r_2) < 0\) at every point at a finite distance.
{{< /pau >}}

{{< pau n="6" ref="July 2026 · Main exam" apartado="Block A, part a2)" >}}
Discuss whether the following statements are true. When the orbital radius of a satellite going round the Earth increases: *i)* its kinetic energy increases; *ii)* its mechanical energy increases.
<!-- solucion -->
*i)* False: \(E_c = G\,M\,m/(2r)\) decreases as \(r\) increases. *ii)* True: \(E_m = -G\,M\,m/(2r)\) becomes less negative, that is, it increases.
{{< /pau >}}

{{< pau n="12" ref="June 2026 · Reserve 2" apartado="Block A, part b1)" >}}
Two point masses \(m_1 = m_2 = 3\) kg are at A(0, 2) m and B(0, −2) m. *i)* Draw the fields created by each mass and the total field at point C(3, 0) m, and calculate the total gravitational field at that point. *ii)* Find the work done by the gravitational field when a third mass of 1.5 kg is moved from C to infinity.
<!-- solucion -->
*i)* Each mass is \(r = \sqrt{13}\) m from C and creates \(g = 1.54\cdot 10^{-11}\) N/kg. The \(y\) components cancel by symmetry and the \(x\) components point towards the Y axis: \(\vec g = -2.56\cdot 10^{-11}\,\vec i\) N/kg. *ii)* \(W = m\,(V_C - V_\infty) = -1.66\cdot 10^{-10}\) J: negative, because the mass moves away from the other two.
{{< /pau >}}

{{< pau n="15" ref="June 2025 · Main exam" apartado="Block A, part b2)" >}}
In the 1960s, a satellite used to orbit \(1.6\cdot 10^{4}\) km above the Earth’s surface. Calculate, giving reasons: *i)* the potential energy of a 1000 kg satellite in this orbit; *ii)* the satellite’s speed in that orbit; *iii)* the satellite’s energy in that orbit.
<!-- solucion -->
With \(r = R_T + h = 2.24\cdot 10^{7}\) m: *i)* \(E_p = -G\,M_T\,m/r = -1.78\cdot 10^{10}\) J. *ii)* \(v = \sqrt{G\,M_T/r} = 4.22\cdot 10^{3}\) m/s. *iii)* \(E_m = E_p/2 = -8.92\cdot 10^{9}\) J.
{{< /pau >}}

{{< pau n="22" ref="June 2023 · Main exam" apartado="Block A, question A2 b)" >}}
NASA recently sent the ORION-Artemis spacecraft close to the Moon. Given that the Earth’s mass is 81 times the Moon’s and the distance between their centres is \(3.84\cdot 10^{5}\) km: *i)* find the point between the Earth and the Moon where the total force from both bodies on the spacecraft is zero; *ii)* find the spacecraft’s potential energy at that point, given that its mass is 5000 kg.
<!-- solucion -->
*i)* With <span class="nw">\(n = 81\),</span> \(x = d/(1 + 9) = 3.84\cdot 10^{7}\) m from the Moon’s centre, that is, \(3.46\cdot 10^{8}\) m from the Earth’s centre. *ii)* Add the two potential energies: \(E_p = -6.41\cdot 10^{9}\) J.
{{< /pau >}}

All 22 PAU questions, 18 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Kepler and angular momentum**

Elliptical orbits · equal areas in equal times · \(T^2 = \dfrac{4\pi^2}{G M}\,r^3\)

<span class="nw">\(\vec L = \vec r\times m\vec v\);</span> central force \(\Rightarrow\) \(\vec L\) constant

\(r_P\,v_P = r_A\,v_A\)

**Force and field (vectors)**

\(\vec F = -G\dfrac{M m}{r^2}\,\vec u_r\)&emsp;\(\vec g = -G\dfrac{M}{r^2}\,\vec u_r\)

Superposition: add by components

Zero field between \(m\) and <span class="nw">\(n\,m\):</span> \(x = \dfrac{d}{1 + \sqrt n}\)

\(g_0 = G M/R^2\)&emsp;\(G M = g_0 R^2\)

**Energy and potential (scalars)**

\(E_p = -G\dfrac{M m}{r}\)&emsp;\(V = -G\dfrac{M}{r}\)

\(W_{A\to B} = m\,(V_A - V_B)\)&emsp;\(g = -\dfrac{dV}{dr}\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Circular orbit</p><p>\(v = \sqrt{G M/r}\)&emsp;\(T = 2\pi\sqrt{r^3/(G M)}\)<br>\(E_c = \dfrac{G M m}{2r}\)&emsp;\(E_p = -\dfrac{G M m}{r}\)&emsp;\(E_m = -\dfrac{G M m}{2r}\)</p></div>

Escape: <span class="nw">\(v_e = \sqrt{2 G M/R}\);</span> from an orbit, \(v_e = \sqrt2\,v\)

Geostationary: \(T = 24\) h, \(h \approx 35\,900\) km

**Ideas that often come up**

- The potential of masses is never zero; the field can be, between two masses.
- Orbital speed does not depend on the satellite’s mass.
- Farther orbit: \(E_c\) goes down, \(E_p\) and \(E_m\) go up.
- Faster at perihelion than at aphelion.
- Distances from the centre: <span class="nw">\(r = R + h\).</span>
{{< /resumen >}}
