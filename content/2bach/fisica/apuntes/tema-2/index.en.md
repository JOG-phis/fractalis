---
title: "Topic 2: Electric field"
description: "Topic 2 of Physics in the 2nd year of Bachillerato: electric charge and Coulomb's law, electric field and potential, points of zero field and potential, work, moving charges and uniform fields, comparison with the gravitational field and how it comes up in the PAU in Andalusia."
summary: "Coulomb's law, electric field and potential, charges in uniform fields and comparison with gravity, with PAU exam questions."
date: 2026-11-29
weight: 20
tema: 2
materia: ["fisica"]
pdf: "apuntes-campo-electrico.pdf"
paginas: 16
tags: ["Coulomb's law", "electric field", "electric potential", "electronvolt", "uniform field"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "How does a charge “know” there is another one a metre away, if nothing touches them?"
  texto: "Faraday imagined that every charge fills space with lines of force. That idea, the *field*, solved the mystery of action at a distance and is now the basis of all of physics. In this topic we apply it to charges at rest."
  figura: "apertura.svg"
  figura_alt: "Two charges of opposite sign, a positive one on the left and a negative one on the right. Field lines leave the positive charge and curve round to the negative one; around each charge, dashed circles show the equipotential surfaces."
  figura_pie: "Field lines (orange) and equipotential surfaces (grey, dashed) of two charges of opposite sign."
  cita:
    texto: "Nothing is too wonderful to be true, if it be consistent with the laws of nature."
    autor: "Michael Faraday"
    obra: "Laboratory diary, 1849"
  pau:
    n: 50
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic. Two charges and a point, and charges in a uniform field, are the most common."
---

{{< katex >}}

## 2.1 Electric charge and Coulomb’s law

{{< margen >}}The word *electricity* comes from the Greek *élektron*, “amber”.{{< /margen >}}

The Greeks already knew that rubbed amber attracts bits of straw. It was not until the 18th century that people understood there are two kinds of charge, which Franklin called positive and negative, and that charge is neither created nor destroyed: it only passes from one body to another. In 1785 Coulomb used a torsion balance to measure how the force between two charges depends on distance, and in 1909 Millikan showed that every charge is a multiple of the electron’s charge.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 600 BC, Thales, rubbed amber attracts; 1600, Gilbert, the word electric, from élektron; 1733, Du Fay, two kinds of electricity; 1747, Franklin, positive and negative charges and conservation of charge; 1785, Coulomb, torsion balance; 1837, Faraday, field lines; 1909, Millikan measures the charge of the electron." pie="From straw and amber to the charge of the electron." >}}

### Properties of charge

{{< margen nota "Elementary charge" >}}<span class="nw">\(e = 1.6\cdot 10^{-19}\ \mathrm{C}\).</span> The proton has charge \(+e\) and the electron <span class="nw">\(-e\).</span>{{< /margen >}}

- There are two kinds of charge. Like charges repel and unlike charges attract.
- Charge is **conserved**: in an isolated system the total charge does not change.
- Charge is **quantised**: every charge is a whole-number multiple of the elementary charge <span class="nw">\(e\).</span>
- In SI units it is measured in coulombs (C). A coulomb is a huge charge: problems use µC and nC.

### Coulomb’s law

{{< margen nota "Coulomb’s constant" >}}\(K = \dfrac{1}{4\pi\varepsilon_0} = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\) in a vacuum. \(\varepsilon_0\) is the permittivity of free space.{{< /margen >}}

Two point charges \(Q\) and \(q\) a distance \(r\) apart exert on each other a force proportional to the product of the charges and inversely proportional to the square of the distance:

{{< formula >}}F = K\,\frac{|Q\,q|}{r^2} \qquad \vec F = K\,\frac{Q\,q}{r^2}\,\vec u_r{{< /formula >}}

In vector form, \(\vec u_r\) points from the charge exerting the force to the charge feeling it, and the charges are written with their signs: if \(Q\,q > 0\) the force is in the direction of \(\vec u_r\) (repulsion) and if \(Q\,q < 0\), the opposite (attraction).

{{< figura src="coulomb-en.svg" alt="Top, two positive charges repelling each other; bottom, a positive and a negative charge attracting each other. In each pair the two forces are equal and opposite." ancho="420" pie="Like charges repel and unlike charges attract. The two forces in each pair are equal and opposite." >}}

{{< margen error >}}Putting the signs of the charges into the magnitude and getting a “negative force”. Work out the magnitude with absolute values; decide the direction from the diagram.{{< /margen >}}
{{< margen pau >}}Forces of two charges on a third: P14, P16 and P21.{{< /margen >}}

For several charges, apply the **superposition principle**: the force on a charge is the vector sum of the forces the others exert on it, each worked out as if it were on its own.

{{< margen nota "Electric versus gravitational" >}}In a hydrogen atom, with the electron \(5.3\cdot 10^{-11}\) m from the proton, the electric force <span class="nw">(\(8.2\cdot 10^{-8}\)</span> N) is about \(2\cdot 10^{39}\) times the gravitational force. Inside the atom, gravity counts for nothing.{{< /margen >}}

## 2.2 The electric field

A charge \(Q\) creates an **electric field** around it. Its strength at a point is the force that would act on a unit positive charge placed there:

{{< formula >}}\vec E = \frac{\vec F}{q} = K\,\frac{Q}{r^2}\,\vec u_r \qquad E = K\,\frac{|Q|}{r^2}{{< /formula >}}

{{< margen error >}}Forgetting that the force on a negative charge points *opposite* to the field: \(\vec F = q\,\vec E\) with \(q < 0\).{{< /margen >}}

It is measured in N/C, which is the same as V/m. The field of a positive charge points away from it; that of a negative charge, towards it. Once the field is known, the force on a charge \(q\) is <span class="nw">\(\vec F = q\,\vec E\).</span>

### Field lines

{{< margen >}}Faraday thought lines of force were something real, like stretched elastic bands in space. Maxwell later gave them mathematical form.{{< /margen >}}

They are lines tangent at each point to <span class="nw">\(\vec E\).</span> **They start on positive charges and end on negative ones**, never cross and are closer together where the field is stronger. This is the big difference from the gravitational field, whose lines always point inwards.

{{< figura src="lineas-campo-en.svg" alt="Three drawings: the field lines of a positive charge point outwards; those of a negative charge point inwards; those of two equal positive charges spread apart, leaving a point between them with no field." ancho="480" pie="Field lines of a positive charge, a negative charge and two equal positive charges. Between the two equal charges there is a point where the field is zero." >}}

### The field of two charges

{{< margen nota "The diagram earns marks" >}}Draw each vector from the point: away from the charge if it is positive and towards it if it is negative.{{< /margen >}}
{{< margen pau >}}The field of two charges at a point: P11, P12, P16 and P17.{{< /margen >}}

The method is the same as for the gravitational field: a diagram with both vectors, the magnitude of each, components and sum. The only difference is that the direction of each vector now depends on the sign of the charge.

{{< figura src="superposicion.svg" alt="A positive charge at A(0,0) and a negative one at B(3,0). At P(3,4), the field of A points away from A along the line AP, the field of B points down towards B, and the total field is almost horizontal." ancho="280" pie="Example 2.2. \(\vec E_A\) points away from A (positive charge) and \(\vec E_B\) points towards B (negative charge)." >}}

{{< resuelto "2.2" "The field of two charges of opposite sign" >}}
A +4 µC charge is at A(0, 0) m and a −2 µC charge at B(3, 0) m. Find the electric field at P(3, 4) m.
<!-- resolucion -->
Distances: \(r_A = \sqrt{3^2 + 4^2} = 5\ \mathrm{m}\) and <span class="nw">\(r_B = 4\ \mathrm{m}\).</span> Magnitudes:

\[
\begin{aligned}
E_A &= 9\cdot 10^9\,\frac{4\cdot 10^{-6}}{25} = 1440\ \mathrm{N/C}\\
E_B &= 9\cdot 10^9\,\frac{2\cdot 10^{-6}}{16} = 1125\ \mathrm{N/C}
\end{aligned}
\]

Check that the vectors in the diagram point the right way before giving signs to the components. \(\vec E_A\) points from A to P, along <span class="nw">\((3,4)/5\);</span> \(\vec E_B\) points from P towards B, that is, along <span class="nw">\(-\vec j\):</span>

\[
\begin{aligned}
\vec E_A &= 1440\,(0.6\,\vec i + 0.8\,\vec j) = 864\,\vec i + 1152\,\vec j\\
\vec E_B &= -1125\,\vec j\\
\vec E &= 864\,\vec i + 27\,\vec j\ \ \mathrm{N/C} \qquad E = 864\ \mathrm{N/C}
\end{aligned}
\]
{{< /resuelto >}}

### Where is the field zero?

{{< margen >}}The point of zero field is always closer to the charge with the smaller absolute value.{{< /margen >}}

On the line through two charges, the field can be zero where the two vectors have equal magnitude and opposite directions:

- **Like charges:** between them, closer to the smaller one. With \(q\) and \(n\,q\) a distance \(d\) apart, at a distance \(x = d/(1 + \sqrt n)\) from <span class="nw">\(q\),</span> as for the gravitational field.
- **Unlike charges:** outside the segment, on the side of the smaller charge. Between the charges both fields point the same way and cannot cancel.
- **Equal and opposite charges:** the field is not zero anywhere at a finite distance.

{{< figura src="campo-nulo-en.svg" alt="Left: two positive charges and the point of zero field between them, closer to the smaller one. Right: a small positive charge and a larger negative one; the point of zero field is outside the segment, next to the positive charge." ancho="500" pie="Point of zero field for like charges (between them) and unlike charges (outside, next to the smaller one)." >}}

{{< margen pau >}}Point of zero field: P3, P6, P8 and P14.{{< /margen >}}

{{< resuelto "2.3" "Zero field with charges of opposite sign" >}}
A +1 µC charge is at the origin and a −9 µC charge at \(x = 4\) m. Where on the X axis is the field zero?
<!-- resolucion -->
Outside the segment, on the side of the smaller charge: at a point a distance \(x\) to the left of the origin.

\[
\begin{aligned}
K\,\frac{1}{x^2} &= K\,\frac{9}{(x + 4)^2}\\
x + 4 &= 3\,x \;\Longrightarrow\; x = 2\ \mathrm{m}
\end{aligned}
\]

The field is zero at the point (−2, 0) m.
{{< /resuelto >}}

{{< ampliacion "Gauss’s law" >}}
The *flux* of the electric field through a surface counts how many field lines cross it. Gauss’s law says that the flux through any closed surface equals the enclosed charge divided by <span class="nw">\(\varepsilon_0\):</span> <span class="nw">\(\Phi = Q_{\text{int}}/\varepsilon_0\).</span> For a point charge and a sphere centred on it, <span class="nw">\(E\cdot 4\pi r^2 = Q/\varepsilon_0\),</span> which is Coulomb’s law. With this law it is easy to work out the field of charged spheres, wires and planes.
{{< /ampliacion >}}

## 2.3 Electric potential energy and potential

### Electric potential energy

The electric force is central and therefore conservative: it has an associated potential energy. For two charges \(Q\) and \(q\) a distance \(r\) apart, with the zero at infinity:

{{< formula >}}E_p = K\,\frac{Q\,q}{r}{{< /formula >}}

{{< margen error >}}Dropping the signs of the charges in potential energy or potential. Here charges *always* keep their signs.{{< /margen >}}

The charges are written with their signs. If they have the same sign, <span class="nw">\(E_p > 0\):</span> work is needed to push them together, and when released they fly apart, gaining kinetic energy. If they have opposite signs, \(E_p < 0\), as in the gravitational case.

### Electric potential

The potential at a point is the potential energy of a unit positive charge placed there:

{{< formula >}}V = \frac{E_p}{q} = K\,\frac{Q}{r}{{< /formula >}}

It is measured in volts (1 V = 1 J/C). It is a **scalar**: the potential of several charges is the algebraic sum of each one’s potential, with its sign:

\[
V = V_1 + V_2 = K\left(\frac{Q_1}{r_1} + \frac{Q_2}{r_2}\right)
\]

{{< figura src="potencial.svg" alt="Graph of potential against distance: for a positive charge it is positive and falls towards zero; for a negative charge it is negative and rises towards zero." ancho="300" pie="The potential of a positive and a negative charge against distance. At infinity it is zero." >}}

{{< margen >}}Zero field and zero potential need not coincide: with equal charges the field is zero at the midpoint, but the potential there is <span class="nw">\(2KQ/r\).</span>{{< /margen >}}
{{< margen pau >}}The potential of two charges at a point: P6, P11, P13 and P17.{{< /margen >}}

**Where is the potential zero?** With like charges, the potential is never zero at a finite distance. With unlike charges, \(V = 0\) wherever <span class="nw">\(|Q_1|/r_1 = |Q_2|/r_2\).</span> On the line through them there are two such points: one between the charges and one outside, on the side of the smaller charge. For example, with +2 µC at the origin and −1 µC at \(x = 6\) m, the potential is zero at \(x = 4\) m and at \(x = 12\) m.

### Work and potential difference

{{< margen nota "Sign of the work" >}}If the field does positive work, the charge moves spontaneously and its potential energy decreases.{{< /margen >}}

The work done by the field to take a charge \(q\) from A to B is

{{< formula >}}W_{A\to B} = -\,\Delta E_p = q\,(V_A - V_B){{< /formula >}}

{{< margen pau >}}Work done by the field between two points: P7, P12, P13, P16, P17 and P19.{{< /margen >}}

Positive charges move spontaneously towards lower potentials, and negative charges towards higher potentials: in both cases the field does positive work and the potential energy decreases.

{{< resuelto "2.5" "Potential and work" >}}
For the charges in example 2.2, find the potential at P(3, 4) m and the work done by the field when a +1 nC charge comes from infinity to P.
<!-- resolucion -->
\[
\begin{aligned}
V_P &= K\left(\frac{4\cdot 10^{-6}}{5} + \frac{-2\cdot 10^{-6}}{4}\right)\\
&= 9\cdot 10^9\,(0.8 - 0.5)\cdot 10^{-6} = 2700\ \mathrm{V}
\end{aligned}
\]

\[
\begin{aligned}
W_{\infty\to P} &= q\,(V_\infty - V_P) = 10^{-9}\,(0 - 2700)\\
&= -2.7\cdot 10^{-6}\ \mathrm{J}
\end{aligned}
\]

It is negative: the positive charge does not reach P on its own, because the potential there is positive. An external agent has to do \(2.7\cdot 10^{-6}\) J of work.
{{< /resuelto >}}

### Equipotential surfaces and the field–potential relation

{{< margen >}}Moving a charge along an equipotential takes no work: <span class="nw">\(\Delta V = 0\).</span>{{< /margen >}}
{{< margen pau >}}Equipotential surfaces: P5.{{< /margen >}}

Points with the same potential form **equipotential surfaces**; for a point charge they are spheres centred on it. Field lines cross them at right angles. In one dimension, <span class="nw">\(E = -\,dV/dx\):</span> the field points towards decreasing potential. In a **uniform field**, the potential changes linearly: \(\Delta V = -\,E\,\Delta x\) along the field. If the potential is constant in a region, the field there is zero.

{{< ampliacion "Conductors and the Faraday cage" >}}
In a conductor in equilibrium, the free charges move until the field inside is zero. All the charge ends up on the surface and the whole conductor is at the same potential. That is why a closed metal enclosure, a *Faraday cage*, shields its interior from external electric fields: it is what protects the passengers of a car or a plane struck by lightning.
{{< /ampliacion >}}

## 2.4 Charges moving in an electric field

### Energy balance

{{< margen >}}The electric field is conservative: if only the electric force acts, \(E_c + E_p\) is constant <span class="nw">(\(E_c\),</span> as in the Spanish PDF, is kinetic energy).{{< /margen >}}

If only the electric force acts on a charged particle, its mechanical energy is conserved:

\[
\begin{aligned}
\tfrac12\,m\,v_A^2 + q\,V_A &= \tfrac12\,m\,v_B^2 + q\,V_B\\
\Delta E_c = -\,\Delta E_p &= q\,(V_A - V_B)
\end{aligned}
\]

{{< margen pau >}}Charges released or thrown: P1, P10 and P21.{{< /margen >}}

This is how to solve charges released from rest that move apart, or charges thrown towards another that slow down until they stop.

**The electronvolt.** It is the energy an electron gains when accelerated through a potential difference of 1 V: 1 eV = \(1.6\cdot 10^{-19}\) J. It is widely used in atomic and nuclear physics.

{{< resuelto "2.6" "An accelerated electron" >}}
An electron starts from rest and is accelerated through a potential difference of 1000 V. What speed does it reach? <span class="nw">\(m_e = 9.1\cdot 10^{-31}\ \mathrm{kg}\).</span>
<!-- resolucion -->
As it accelerates, the electron moves towards *higher* potentials: \(q\,\Delta V = (-e)(+1000) < 0\), so \(\Delta E_p < 0\) and it gains kinetic energy. The kinetic energy it gains equals the potential energy it loses, \(e\,\Delta V\):

\[
\begin{aligned}
\tfrac12\,m_e\,v^2 &= e\,\Delta V\\
v &= \sqrt{\frac{2\,e\,\Delta V}{m_e}} = \sqrt{\frac{2\cdot 1.6\cdot 10^{-19}\cdot 1000}{9.1\cdot 10^{-31}}}\\
&= 1.88\cdot 10^{7}\ \mathrm{m/s}
\end{aligned}
\]
{{< /resuelto >}}

### A charge in a uniform electric field

Between two parallel plates with opposite charges the field is practically **uniform**: the same at every point, pointing from the positive plate to the negative one, with <span class="nw">\(E = \Delta V/d\).</span> A charge \(q\) feels the constant force <span class="nw">\(\vec F = q\,\vec E\),</span> and its acceleration is constant: <span class="nw">\(\vec a = q\,\vec E/m\).</span>

{{< margen error >}}Including the weight in problems with particles (electrons, protons). It is negligible compared with the electric force, unless the problem is about drops or “large” particles.{{< /margen >}}

- **Initial velocity parallel to the field:** uniformly accelerated (or decelerated) straight-line motion. A positive charge accelerates in the direction of the field; a negative one, in the opposite direction.
- **Initial velocity perpendicular to the field:** the force acts only along the field and the path is a parabola, like a horizontal projectile.

{{< figura src="campo-uniforme-en.svg" alt="An electron enters horizontally between two plates, the top one positive and the bottom one negative. The field points down and the force on the electron points up; its path is a parabola curving towards the positive plate." ancho="420" pie="An electron enters perpendicular to a uniform field. The force, opposite to the field, deflects it towards the positive plate along a parabola." >}}

{{< margen pau >}}Charges in a uniform field: P2, P4, P9, P15, P18 and P20.{{< /margen >}}

{{< resuelto "2.7" "Deflection of an electron between two plates" >}}
An electron enters a 1000 N/C uniform field at \(2\cdot 10^{7}\) m/s, perpendicular to the field, between two plates 5 cm long. How far is it deflected when it leaves?
<!-- resolucion -->
Horizontally it moves at constant speed: it takes \(t = 0.05/(2\cdot 10^7) = 2.5\cdot 10^{-9}\) s. Vertically, uniformly accelerated motion from rest with

\[
\begin{aligned}
a &= \frac{e\,E}{m_e} = \frac{1.6\cdot 10^{-19}\cdot 1000}{9.1\cdot 10^{-31}} = 1.76\cdot 10^{14}\ \mathrm{m/s^2}\\
y &= \tfrac12\,a\,t^2 = 5.5\cdot 10^{-4}\ \mathrm{m}
\end{aligned}
\]

It is deflected just over half a millimetre towards the positive plate. This is the principle of the old cathode-ray tube.
{{< /resuelto >}}

## 2.5 Gravitational field and electric field

{{< margen >}}The PAU may ask for similarities and differences in a short question. This table sums them up.{{< /margen >}}

Both fields are central, conservative and fall off with the square of the distance, so their expressions look very similar. But there are important differences.

|  | Gravitational | Electric |
| :--- | :--- | :--- |
| **Source** | Mass (always positive) | Charge (positive or negative) |
| **Interaction** | Always attractive | Attractive or repulsive |
| **Constant** | \(G =\) <span class="nw">\(6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> universal | \(K =\) <span class="nw">\(9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\),</span> depends on the medium |
| **Strength** | Very weak | Very strong <span class="nw">(\(\sim 10^{39}\)</span> times in the atom) |
| **Field** | \(\vec g = -G\,\dfrac{M}{r^2}\,\vec u_r\) | \(\vec E = K\,\dfrac{Q}{r^2}\,\vec u_r\) |
| **Field lines** | Always inwards | Leave \(+\) and end on \(-\) |
| **Potential** | <span class="nw">\(V = -G\,M/r\),</span> always negative | <span class="nw">\(V = K\,Q/r\),</span> with the sign of \(Q\) |
| **Shielding** | Cannot be shielded | Shielded by conductors |

## 2.6 How to solve an electric field problem

{{< margen error >}}Not converting charges to coulombs: 1 µC = \(10^{-6}\) C, 1 nC = \(10^{-9}\) C, 1 mC = \(10^{-3}\) C.{{< /margen >}}

**Two charges and a point.**

- A diagram with coordinates, distances and the vectors pointing the right way (according to the sign of each charge).
- Field and force: magnitudes with <span class="nw">\(|Q|\),</span> components from the diagram, vector sum.
- Potential and potential energy: with the signs of the charges, algebraic sum.
- Work done by the field: <span class="nw">\(W_{A\to B} = q\,(V_A - V_B)\).</span> Interpret the sign: if it is positive, the motion is spontaneous.

**Moving charges.**

- If only the electric force acts, conservation of energy: <span class="nw">\(\Delta E_c = q\,(V_A - V_B)\).</span>
- In a uniform field: <span class="nw">\(F = |q|\,E\),</span> \(a = F/m\) and kinematics (uniform acceleration or horizontal projectile). The work is \(W = q\,E\,d\) along the field.

**Questions on zero field and zero potential.** Draw both vectors in each region of the line (to the left, between the charges and to the right) and see where they can point in opposite directions. For the potential, see where the two terms have opposite signs.

## How the PAU asks it {.pau}

Five of the 21 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, <span class="nw">\(K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\),</span> \(e = 1.6\cdot 10^{-19}\) C and \(m_e = 9.1\cdot 10^{-31}\) kg. Try them before opening the answer.

{{< pau n="3" ref="July 2025 · Reserve 2" apartado="Block B, part a)" >}}
Two charges of \(+q\) and \(-4q\) are a distance \(d\) apart. *i)* Explain, with a diagram, whether the electric field can be zero at any point on the line through both charges. *ii)* If so, find its position in terms of the distance <span class="nw">\(d\).</span>
<!-- solucion -->
*i)* Yes, outside the segment, on the side of \(+q\) (the smaller charge): between the charges both fields point towards \(-4q\) and cannot cancel. *ii)* With \(x\) the distance to <span class="nw">\(+q\):</span> <span class="nw">\(q/x^2 = 4q/(x + d)^2\),</span> so \(x + d = 2x\) and <span class="nw">\(x = d\).</span> The point is a distance \(d\) from \(+q\) and \(2d\) from <span class="nw">\(-4q\).</span>
{{< /pau >}}

{{< pau n="9" ref="June 2023 · Main exam" apartado="Block B, question B1 a)" >}}
In a region of space there is a uniform electric field. A negative charge enters the region with velocity <span class="nw">\(\vec v\),</span> in the same direction as the field, and stops after travelling a distance <span class="nw">\(d\).</span> Reason whether the following are positive, negative or zero: *i)* the work done by the electric field; *ii)* the change in kinetic, potential and mechanical energy.
<!-- solucion -->
On the negative charge the force is opposite to the field, and therefore to the motion. *i)* Negative work. *ii)* \(\Delta E_c = W < 0\) (it slows down); \(\Delta E_p = -W > 0\); <span class="nw">\(\Delta E_m = 0\),</span> because only the electric force, which is conservative, does work.
{{< /pau >}}

{{< pau n="11" ref="July 2026 · Main exam" apartado="Block B, part b2)" >}}
Two equal charges \(q_1 = q_2 = +2\) µC are placed at A(2, 0) and B(0, 3) m, respectively. *i)* Draw a diagram and calculate the electric field vector at point C(2, 3) m. *ii)* Calculate the electric potential at the midpoint between the charges.
<!-- solucion -->
*i)* A is 3 m below C and creates 2000 N/C upwards; B is 2 m to the left and creates 4500 N/C to the right: \(\vec E = 4500\,\vec i + 2000\,\vec j\) N/C. *ii)* The midpoint is \(\sqrt{13}/2 = 1.80\) m from each charge: \(V = 2\,K\,q/r = 2.00\cdot 10^{4}\) V.
{{< /pau >}}

{{< pau n="13" ref="June 2025 · Main exam" apartado="Block B, part b2)" >}}
Two point charges of \(+10^{-6}\) C and \(-10^{-6}\) C are placed at A(0, −4) m and B(0, 4) m, respectively. *i)* Calculate the potential at C(6, 0) m and D(0, 8) m. *ii)* Find the work done by the field in moving a \(+4\cdot 10^{-4}\) C charge from C to D. Interpret the sign of the work. Justify all your answers.
<!-- solucion -->
*i)* C is the same distance from both charges, which are equal and opposite: <span class="nw">\(V_C = 0\).</span> D is 12 m from A and 4 m from B: \(V_D = 9\cdot 10^{9}\cdot 10^{-6}\,(1/12 - 1/4) = -1500\) V. *ii)* \(W = q\,(V_C - V_D) = 0.60\) J: positive, the motion is spontaneous (a positive charge moves towards lower potentials).
{{< /pau >}}

{{< pau n="18" ref="July 2024 · Reserve" apartado="Block B, question B2 b)" datos="g = 9.8\ \mathrm{m\,s^{-2}}" >}}
The electric field at the Earth’s surface is about 100 N·C⁻¹, pointing vertically downwards. *i)* Find the sign and value of the charge a 5 g particle must have to stay suspended in equilibrium. Draw the forces acting on the particle. *ii)* If the charge is doubled, what speed would the particle have after rising 10 cm from rest?
<!-- solucion -->
*i)* The electric force must point upwards, against the field: the charge is negative. <span class="nw">\(|q|\,E = m\,g\),</span> so \(q = -4.9\cdot 10^{-4}\) C. *ii)* With twice the charge, the net upward force is \(2mg - mg = mg\) and <span class="nw">\(a = g\):</span> \(v = \sqrt{2\,g\,h} = 1.40\) m/s.
{{< /pau >}}

All 21 PAU questions, 16 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Force and field (vectors)**

\(\vec F = K\dfrac{Q q}{r^2}\,\vec u_r\)&emsp;\(\vec E = K\dfrac{Q}{r^2}\,\vec u_r\)&emsp;\(\vec F = q\vec E\)

\(K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\)&emsp;\(e = 1.6\cdot 10^{-19}\) C

Lines: leave <span class="nw">\(+\),</span> end on \(-\)

Superposition: add by components

Zero field: like charges, between them; unlike charges, outside, next to the smaller one

**Energy and potential (scalars, with sign)**

\(E_p = K\dfrac{Q q}{r}\)&emsp;\(V = K\dfrac{Q}{r}\)&emsp;\(V = V_1 + V_2\)

\(W_{A\to B} = q\,(V_A - V_B) = -\Delta E_p\)

<span class="nw">\(E = -\dfrac{dV}{dx}\);</span> uniform: \(\Delta V = -E\,\Delta x\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Conservation of energy</p><p>\(\tfrac12 m v_A^2 + q V_A = \tfrac12 m v_B^2 + q V_B\)<br>Uniform field: \(a = |q|\,E/m\)</p></div>

<span class="nw">\(v_0 \parallel \vec E\):</span> uniform acceleration&emsp;<span class="nw">\(v_0 \perp \vec E\):</span> parabola

1 eV = \(1.6\cdot 10^{-19}\) J

**Ideas that often come up**

- Equal charges: zero field at the midpoint; potential never zero.
- Equal and opposite charges: field never zero; zero potential on the perpendicular bisector.
- No work is done along an equipotential.
- \(+\) charges move towards lower <span class="nw">\(V\);</span> \(-\) charges, towards higher <span class="nw">\(V\).</span>
- The force on a negative charge is opposite to the field.
{{< /resumen >}}
