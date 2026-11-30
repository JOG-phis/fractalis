---
title: "Topic 3: Magnetic field"
description: "Topic 3 of Physics in the 2nd year of Bachillerato: magnets and currents, the Lorentz force, charges moving in circles, the velocity selector, the field of straight currents, forces on and between currents, comparison with the electric field and how it comes up in the PAU in Andalusia."
summary: "The Lorentz force, charges in magnetic fields, the field of currents and forces between currents, with PAU exam questions."
date: 2026-11-29
weight: 30
tema: 3
materia: ["fisica"]
pdf: "apuntes-campo-magnetico.pdf"
paginas: 17
tags: ["Lorentz force", "magnetic field", "velocity selector", "currents", "force between currents"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "Why do a proton, an electron and a neutron that enter a magnet in the same way come out along such different paths?"
  texto: "Magnets and electric currents are two sides of the same thing: the magnetic field is created by moving charges and acts only on moving charges. It bends the paths of particles and makes wires attract or repel each other."
  figura: "apertura-en.svg"
  figura_alt: "Three particles enter, at the same speed, a region with a magnetic field into the page: the proton follows a large half-circle upwards, the electron a small one downwards and the neutron carries straight on."
  figura_pie: "Three particles with the same velocity enter a uniform magnetic field pointing into the page."
  cita:
    texto: "I experienced a wonder of this kind … when my father showed me a compass."
    autor: "Albert Einstein"
    obra: "Autobiographical Notes, 1949 (own translation)"
  pau:
    n: 48
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic. Charges moving in circles and the field of two wires are the most common."
---

{{< katex >}}

## 3.1 Magnets and currents

{{< margen >}}*Magnetism* comes from Magnesia, the region of Asia Minor where magnetite was plentiful.{{< /margen >}}

Magnetite, an iron mineral, attracts small pieces of iron: the Greeks already knew that. In the Middle Ages the compass was used for navigation, and in 1600 Gilbert explained why it works: the Earth behaves like a giant magnet. For centuries electricity and magnetism seemed to be separate phenomena, until in 1820 Oersted noticed that an electric current deflects a compass needle.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 600 BC, Thales, magnetite attracts iron; 1088, Shen Kuo describes the compass; 1600, Gilbert, the Earth is a giant magnet; 1820, Oersted, a current deflects the compass; 1820, Ampère, forces between currents; 1895, Lorentz, force on a moving charge; 1897, Thomson measures e/m with E and B fields." pie="From natural magnets to measuring the electron’s charge with electric and magnetic fields." >}}

### Poles and magnets

{{< margen nota "Unit of field" >}}The magnetic field \(\vec B\) is measured in teslas (T). The Earth’s field is about \(5\cdot 10^{-5}\) T; a fridge magnet, about \(10^{-2}\) T.{{< /margen >}}

- Every magnet has two poles, north and south. Like poles repel and unlike poles attract.
- The poles cannot be separated: if a magnet is broken, each piece is a complete magnet with its own north and south.
- Magnetic field lines leave the north pole and enter the south pole; inside the magnet they carry on from south to north. They are **closed lines**: there are no “magnetic charges” for them to start or end on.

### Currents create magnetic fields

{{< margen >}}Ampère suggested that the magnetism of magnets is due to tiny currents inside matter. Today we know they are the electrons in atoms.{{< /margen >}}

After Oersted’s experiment, Ampère showed that two currents attract or repel each other just like two magnets. The conclusion is the central idea of the topic:

{{< clave >}}
The magnetic field is created by **moving charges** (currents) and acts only on **moving charges**. A magnet behaves like a set of currents.
{{< /clave >}}

{{< margen pau >}}Questions on the origin of the field ask for exactly this idea and the parallel between magnets and currents.{{< /margen >}}

{{< figura src="imanes-en.svg" alt="Left, a bar magnet with its field lines, which leave the north pole and enter the south pole; right, a current coming out of the page surrounded by circular field lines." ancho="460" pie="Magnetic field lines are closed, both for a magnet and for a straight current." >}}

## 3.2 Force on a charge: the Lorentz force

A charge \(q\) moving with velocity \(\vec v\) in a magnetic field \(\vec B\) feels the force

{{< formula >}}\vec F = q\,\vec v\times\vec B \qquad F = |q|\,v\,B\,\sin\theta{{< /formula >}}

{{< margen nota "The tesla" >}}From <span class="nw">\(F = qvB\):</span> 1 T = 1 N·s·C⁻¹·m⁻¹ = 1 N·A⁻¹·m⁻¹.{{< /margen >}}
{{< margen pau >}}Stating the Lorentz force and applying it: P1, P4, P10, P11 and P13.{{< /margen >}}

where \(\theta\) is the angle between \(\vec v\) and <span class="nw">\(\vec B\).</span> This is the **Lorentz force**; if there is also an electric field, the total force is <span class="nw">\(\vec F = q\,(\vec E + \vec v\times\vec B)\).</span>

{{< figura src="lorentz-en.svg" alt="A positive charge with velocity v and a field B at an angle theta in a plane; the force F is perpendicular to that plane." ancho="330" pie="The magnetic force is perpendicular to both the velocity and the field." >}}

{{< margen error >}}Using the right-hand rule for an electron and forgetting to reverse the direction: for \(q < 0\), \(\vec F\) is opposite to \(\vec v\times\vec B\).{{< /margen >}}

**Features of the magnetic force.**

- It is **perpendicular** to \(\vec v\) and to <span class="nw">\(\vec B\).</span> Its direction is that of \(\vec v\times\vec B\) (right-hand rule) if <span class="nw">\(q > 0\),</span> and the opposite if \(q < 0\).
- It is **zero** if the charge is at rest or moves parallel to the field (\(\theta = 0\) or 180°), and greatest if it moves perpendicular to it.
- Because it is perpendicular to the velocity, it **does no work**: it changes the direction of the velocity, not its magnitude. The charge’s kinetic energy does not change.

**Vector products you need.** With the unit vectors: \(\vec i\times\vec j = \vec k\), \(\vec j\times\vec k = \vec i\), \(\vec k\times\vec i = \vec j\), and swapping the order changes the sign (\(\vec j\times\vec i = -\vec k\)). The product of a vector with itself is zero.

{{< resuelto "3.1" "The Lorentz force on a proton and an electron" >}}
A proton moves with \(\vec v = 2\cdot 10^5\,\vec i\) m/s in a field \(\vec B = 0.5\,\vec j\) T. Find the magnetic force. What if it were an electron?
<!-- resolucion -->
\[
\begin{aligned}
\vec F &= q\,\vec v\times\vec B = 1.6\cdot 10^{-19}\cdot 2\cdot 10^5\cdot 0.5\;(\vec i\times\vec j)\\
&= 1.6\cdot 10^{-14}\,\vec k\ \ \mathrm{N}
\end{aligned}
\]

On an electron the force has the same magnitude and the opposite direction: \(\vec F = -1.6\cdot 10^{-14}\,\vec k\) N. When <span class="nw">\(\vec v \perp \vec B\),</span> \(F = |q|vB\) gives the magnitude and the right-hand rule the direction.
{{< /resuelto >}}

## 3.3 Charges moving in a magnetic field

### Velocity perpendicular to the field: circular motion

{{< margen >}}If \(\vec v \parallel \vec B\) there is no force and the charge carries on in a straight line at constant velocity.{{< /margen >}}

If a charge enters a uniform field at right angles, the magnetic force has constant magnitude and is always perpendicular to the velocity: it acts as a centripetal force and the charge moves in a **circle** at constant speed:

{{< margen error >}}Saying the magnetic force speeds the particle up “because it changes its energy”. There is an acceleration (centripetal), but the kinetic energy does not change.{{< /margen >}}
{{< margen pau >}}Radius, period and comparing particles: P1, P2, P3, P6, P14, P16, P20 and P21.{{< /margen >}}

\[
|q|\,v\,B = m\,\frac{v^2}{R}
\]

{{< formula >}}R = \frac{m\,v}{|q|\,B} \qquad T = \frac{2\pi R}{v} = \frac{2\pi m}{|q|\,B}{{< /formula >}}

The period does not depend on the speed: faster particles move in bigger circles but take the same time to go round once.

{{< figura src="circular-en.svg" alt="Magnetic field into the page, shown as crosses. A positive charge moves anticlockwise round a circle; at two points its velocity, tangent to the circle, and the force, towards the centre, are drawn." ancho="300" pie="A positive charge in a field into the page turns anticlockwise. The force always points to the centre." >}}

**Direction of rotation.** Use the Lorentz force at one point: the force points towards the centre. A positive and a negative charge turn in opposite directions. In the opening figure, the proton and the electron curve in opposite directions and the electron, with much less mass, follows a much smaller circle; the neutron is not deflected.

{{< margen pau >}}The path depending on how \(\vec v\) and \(\vec B\) are oriented: P8 and P9.{{< /margen >}}

**Oblique velocity.** If \(\vec v\) is at an angle to <span class="nw">\(\vec B\),</span> the component parallel to the field does not change and the perpendicular one rotates: the path is a *helix*.

{{< margen pau >}}Acceleration through a potential difference first: P14, P16 and P20.{{< /margen >}}

{{< resuelto "3.2" "An accelerated proton entering a field" >}}
A proton starts from rest, is accelerated through a potential difference of 2000 V and enters a 0.4 T field at right angles. Find the radius and period of its path. <span class="nw">\(m_p = 1.67\cdot 10^{-27}\ \mathrm{kg}\).</span>
<!-- resolucion -->
First, conservation of energy in the electric field (topic 2); then, the magnetic force as the centripetal force. The energy gained in the electric field becomes kinetic energy:

\[
\begin{aligned}
e\,\Delta V &= \tfrac12\,m_p\,v^2\\
v &= \sqrt{\frac{2\cdot 1.6\cdot 10^{-19}\cdot 2000}{1.67\cdot 10^{-27}}} = 6.19\cdot 10^{5}\ \mathrm{m/s}
\end{aligned}
\]

\[
\begin{aligned}
R &= \frac{m_p\,v}{e\,B} = \frac{1.67\cdot 10^{-27}\cdot 6.19\cdot 10^5}{1.6\cdot 10^{-19}\cdot 0.4}\\
&= 1.62\cdot 10^{-2}\ \mathrm{m}\\
T &= \frac{2\pi\,m_p}{e\,B} = 1.64\cdot 10^{-7}\ \mathrm{s}
\end{aligned}
\]
{{< /resuelto >}}

### Crossed electric and magnetic fields: the velocity selector

If a region has both an electric and a magnetic field, perpendicular to each other and to the velocity, the two forces can cancel. The particle then carries on in a straight line:

{{< formula >}}|q|\,E = |q|\,v\,B \;\Longrightarrow\; v = \frac{E}{B}{{< /formula >}}

{{< margen >}}The result does not depend on charge or mass: the selector lets through, undeflected, any particle with <span class="nw">\(v = E/B\).</span> With \(E = 3\cdot 10^4\) N/C and \(B = 0.1\) T, those at \(3\cdot 10^5\) m/s get through.{{< /margen >}}
{{< margen pau >}}Velocity selector: P5, P18, P19 and P20.{{< /margen >}}

Faster particles feel a bigger magnetic force and are deflected that way; slower ones, in the direction of the electric force. This is how particles of a particular speed are selected.

{{< figura src="selector-en.svg" alt="A positive charge between two plates, the top one positive and the bottom one negative, with a magnetic field into the page. The electric force points down and the magnetic force up, with the same magnitude." ancho="400" pie="Velocity selector: the electric and magnetic forces are equal and opposite." >}}

{{< ampliacion "The mass spectrometer and the cyclotron" >}}
After a selector, all the ions have the same speed. If they then enter a magnetic field, the radius \(R = mv/(qB)\) depends only on <span class="nw">\(m/q\):</span> the isotopes of an element land at different points and can be separated. This is the *mass spectrometer*. In a *cyclotron*, particles go round in a magnetic field and get a small electric kick every half-turn. Since the period does not depend on the speed, the kicks can be given at a fixed rate while the radius grows.
{{< /ampliacion >}}

## 3.4 The magnetic field of currents

### A long straight current

{{< margen nota "Permeability of free space" >}}<span class="nw">\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\).</span>{{< /margen >}}

Measurements show that the field of a long straight wire is proportional to the current and inversely proportional to the distance from the wire:

{{< formula >}}B = \frac{\mu_0\,I}{2\pi\,d}{{< /formula >}}

{{< margen >}}5 cm from a wire carrying 10 A, \(B = 4\cdot 10^{-5}\) T: about the same as the Earth’s field. That is why Oersted saw the compass move.{{< /margen >}}
{{< margen error >}}Drawing \(\vec B\) towards the wire or away from it, as if it were an electric field. The field of a wire is always tangent to a circle centred on the wire.{{< /margen >}}

The field lines are circles centred on the wire, in planes perpendicular to it. The direction is given by the **right-hand grip rule**: with your thumb along the current, your fingers curl in the direction of <span class="nw">\(\vec B\).</span> Seen from above, a current coming out of the page <span class="nw">(\(\odot\))</span> creates an anticlockwise field and one going into the page <span class="nw">(\(\otimes\)),</span> a clockwise field.

{{< figura src="hilo-en.svg" alt="Two wires seen end-on with their circular field lines: the left one, with the current out of the page, has an anticlockwise field; the right one, with the current into the page, a clockwise field. At a point P a distance d away the field vector is drawn, tangent to the circle." ancho="380" pie="The field of a straight current at a point P a distance \(d\) from the wire." >}}

### Two parallel currents

{{< margen nota "The diagram earns marks" >}}Draw the wires end-on <span class="nw">(\(\odot\)</span> or <span class="nw">\(\otimes\))</span> and at each point the field vector of each one, tangent to its circle.{{< /margen >}}
{{< margen pau >}}The field of two wires: P11, P12, P13, P15 and P18. Zero field: P7 and P15.{{< /margen >}}

The total field is the vector sum of the fields of each wire. On the line through two parallel wires, both fields lie along the same direction:

- **Currents in the same direction:** between the wires the fields are opposite. They cancel at a point between the wires, closer to the wire with the smaller current.
- **Currents in opposite directions:** between the wires the fields add. They only cancel outside, on the side of the wire with the smaller current (if the currents are different).

{{< figura src="dos-hilos-en.svg" alt="Left: two currents coming out of the page; at the midpoint their fields are opposite. Right: one current comes out and the other goes in; at the midpoint their fields point the same way." ancho="430" pie="Example 3.5. The field at the midpoint of two parallel currents." >}}

{{< resuelto "3.5" "The field of two wires and the point of zero field" >}}
Two wires parallel to the Z axis pass through \(x = 0\) and \(x = 0.1\) m and carry currents of 4 A and 6 A, both in the \(+\vec k\) direction. Find the field at the midpoint and the point on the X axis where it is zero.
<!-- resolucion -->
At the midpoint, 0.05 m from each wire:

\[
\begin{aligned}
B_1 &= \frac{4\pi\cdot 10^{-7}\cdot 4}{2\pi\cdot 0.05} = 1.6\cdot 10^{-5}\ \mathrm{T}\\
B_2 &= \frac{4\pi\cdot 10^{-7}\cdot 6}{2\pi\cdot 0.05} = 2.4\cdot 10^{-5}\ \mathrm{T}
\end{aligned}
\]

Both currents come out of the page. The midpoint is to the right of wire 1 (field upwards) and to the left of wire 2 (field downwards): \(\vec B_1\) points along \(+\vec j\) and \(\vec B_2\) along <span class="nw">\(-\vec j\),</span> so \(\vec B = -8\cdot 10^{-6}\,\vec j\) T. The field is zero between the wires, a distance \(x\) from the first:

\[
\begin{aligned}
\frac{\mu_0\cdot 4}{2\pi\,x} &= \frac{\mu_0\cdot 6}{2\pi\,(0.1 - x)}\\
4\,(0.1 - x) &= 6\,x \;\Longrightarrow\; x = 0.04\ \mathrm{m}
\end{aligned}
\]
{{< /resuelto >}}

### Loops and solenoids

{{< margen >}}The PAU guidelines do not require the expressions for the field of a loop or a solenoid.{{< /margen >}}

A loop (a wire closed into a circle) creates a field like that of a small magnet: it has a north face and a south face. A **solenoid** or coil is a wire wound into many loops; inside, the field is nearly uniform and parallel to the axis, and outside it looks like that of a bar magnet. With an iron core you get an *electromagnet*.

{{< figura src="solenoide-en.svg" alt="Cross-section of a solenoid: at the top the currents come out of the page and at the bottom they go in; inside, the field lines are straight and parallel, and outside they close up like those of a bar magnet, with north on the right." ancho="340" pie="The field lines of a solenoid are like those of a bar magnet." >}}

{{< ampliacion "The field of a loop and of a solenoid" >}}
At the centre of a loop of radius <span class="nw">\(R\),</span> <span class="nw">\(B = \mu_0 I/(2R)\).</span> Inside a solenoid with \(N\) turns and length <span class="nw">\(L\),</span> <span class="nw">\(B = \mu_0 N I/L\).</span> Both expressions come from the Biot–Savart law or from Ampère’s law, which relates the circulation of the magnetic field round a closed line to the current passing through it.
{{< /ampliacion >}}

## 3.5 Forces on currents and between currents

### The force on a wire in a magnetic field

A current is made of moving charges, so a straight wire of length \(L\) carrying a current \(I\) in a uniform field feels a force

{{< margen >}}This is the basis of the electric motor: a loop carrying a current in a magnetic field feels a pair of forces that makes it turn.{{< /margen >}}
{{< margen pau >}}A wire in equilibrium between the magnetic force and its weight: P22.{{< /margen >}}

{{< formula >}}\vec F = I\,\vec L\times\vec B \qquad F = I\,L\,B\,\sin\theta{{< /formula >}}

where \(\vec L\) points along the current. As with the Lorentz force, the force is perpendicular to the wire and to the field, and is zero if the wire is parallel to the field. For example, a 50 cm wire carrying 3 A at right angles to a 0.2 T field feels a 0.3 N force.

{{< figura src="fuerza-hilo-en.svg" alt="A horizontal wire with the current to the right in a magnetic field into the page; the force on the wire points upwards." ancho="380" pie="A wire with the current to the right in a field into the page feels an upward force." >}}

### The force between two parallel currents

Each wire is in the other’s field and feels a force. For two parallel wires a distance \(d\) apart, the force per unit length is

{{< margen error >}}Thinking that currents in the same direction repel, by analogy with like charges. It is the other way round.{{< /margen >}}
{{< margen pau >}}The force between currents: P12 and P17.{{< /margen >}}

{{< formula >}}\frac{F}{L} = \frac{\mu_0\,I_1\,I_2}{2\pi\,d}{{< /formula >}}

**Currents in the same direction attract** and those in opposite directions repel. The two forces are equal and opposite (Newton’s third law), even if the currents are different.

{{< figura src="fuerza-corrientes-en.svg" alt="Left: two wires with currents in the same direction attract. Right: two wires with currents in opposite directions repel." ancho="380" pie="The force between two parallel currents." >}}

**Definition of the ampere.** Until 2019 the ampere was defined using this force: it is the current that, flowing in two parallel wires 1 m apart, produces a force of \(2\cdot 10^{-7}\) N per metre of length between them.

{{< resuelto "3.7" "The force between two wires" >}}
Two parallel wires 10 cm apart carry currents of 10 A and 20 A in the same direction. Find the force per unit length.
<!-- resolucion -->
\[
\frac{F}{L} = \frac{4\pi\cdot 10^{-7}\cdot 10\cdot 20}{2\pi\cdot 0.1} = 4\cdot 10^{-4}\ \mathrm{N/m}
\]

It is attractive, because the currents are in the same direction.
{{< /resuelto >}}

{{< ampliacion "The aurora" >}}
Charged particles in the solar wind that reach the Earth with a velocity at an angle to the Earth’s magnetic field spiral along the field lines. These guide them towards the poles, where they collide with atoms in the upper atmosphere and make them emit light: these are the northern and southern lights.
{{< /ampliacion >}}

## 3.6 Magnetic field and electric field

{{< margen >}}\(\vec B\) field lines are closed; \(\vec E\) field lines start and end on charges.{{< /margen >}}

**A non-conservative field.** The magnetic force does no work and depends on the velocity, not just on the position. So no potential energy, and no potential, can be associated with the magnetic field: **it is not conservative**.

**A single electromagnetic field.** Whether a force is electric or magnetic depends on the observer. For an observer moving along with a charge, the charge is at rest and feels no magnetic force; what another observer sees as a magnetic force, this one sees as an electric force. Electricity and magnetism are two aspects of a single interaction, the **electromagnetic** one.

|  | Electric | Magnetic |
| :--- | :--- | :--- |
| **Created by** | Charges (at rest or moving) | Moving charges (currents, magnets) |
| **Acts on** | Any charge | Only moving charges |
| **Force** | <span class="nw">\(\vec F = q\,\vec E\),</span> along the field | <span class="nw">\(\vec F = q\,\vec v\times\vec B\),</span> perpendicular to the field |
| **Work** | Can do work | Does no work |
| **Field lines** | Open: leave \(+\) and end on \(-\) | Closed |
| **Sources** | Isolated charges | No isolated poles |
| **Character** | Conservative: \(E_p\) and \(V\) | Not conservative |

## 3.7 How to solve a magnetic field problem

{{< margen error >}}Writing \(\vec v\times\vec B\) the wrong way round. The order matters: <span class="nw">\(\vec B\times\vec v = -\,\vec v\times\vec B\).</span>{{< /margen >}}

**Charges in fields.**

- A diagram with axes, \(\vec v\) and <span class="nw">\(\vec B\).</span> The force from <span class="nw">\(\vec F = q\,\vec v\times\vec B\),</span> with the sign of the charge.
- If <span class="nw">\(\vec v \perp \vec B\):</span> a circle with \(R = mv/(|q|B)\) and <span class="nw">\(T = 2\pi m/(|q|B)\).</span> The centre is where the force points.
- If it is accelerated first: <span class="nw">\(|q|\,\Delta V = \tfrac12 m v^2\).</span>
- For it not to be deflected: the electric force must be opposite to the magnetic one, <span class="nw">\(v = E/B\).</span> Find \(\vec F_m\) first and then <span class="nw">\(\vec E = -\vec F_m/q\).</span>
- To compare two particles, write \(R\) or \(T\) for each and divide.

**Straight currents.**

- Draw the wires end-on. Each field tangent to its circle, in the direction given by the right-hand rule; magnitude <span class="nw">\(\mu_0 I/(2\pi d)\).</span>
- Vector sum by components. For zero field, find the region where the two fields are opposite and equate the magnitudes.
- Force on a charge in the wire’s field: Lorentz. Force between wires: <span class="nw">\(F/L = \mu_0 I_1 I_2/(2\pi d)\);</span> attractive if the currents are in the same direction.

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, <span class="nw">\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\),</span> \(e = 1.6\cdot 10^{-19}\) C, \(m_p = 1.7\cdot 10^{-27}\) kg and \(m_e = 9.1\cdot 10^{-31}\) kg. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Reserve 2" apartado="Block B, part a2)" >}}
An electron and a proton enter, at the same velocity, a region with a constant, uniform magnetic field perpendicular to that velocity. *i)* Explain, with a diagram, which particle feels the larger force. *ii)* Explain which one follows a path with the larger radius.
<!-- solucion -->
*i)* Both feel a force of the same magnitude, <span class="nw">\(F = e\,v\,B\),</span> because their charges are equal in absolute value; the directions are opposite. *ii)* Since <span class="nw">\(R = m\,v/(e\,B)\),</span> the proton, with much more mass, follows the circle with the larger radius (about 1800 times larger).
{{< /pau >}}

{{< pau n="7" ref="June 2023 · Main exam" apartado="Block B, question B2 a)" >}}
Two parallel straight wires a certain distance apart carry currents of equal size. Explain, with a diagram, whether the magnetic field can be zero at any point between the wires if the currents flow: *i)* in the same direction; *ii)* in opposite directions.
<!-- solucion -->
*i)* Yes: between the wires the two fields are opposite and, since the currents are equal, they have the same magnitude at the midpoint, where the field is zero. *ii)* No: between the wires both fields point the same way and add.
{{< /pau >}}

{{< pau n="11" ref="June 2026 · Reserve 2" apartado="Block B, part b2)" >}}
Two very long straight wires parallel to the OZ axis pass through the origin A(0, 0) cm and through B(20, 0) cm. They carry currents \(I_1 = 10\) A and \(I_2 = 5\) A, both towards positive OZ. An electron is at P(5, 0) cm. With the help of a diagram, calculate: *i)* the total magnetic field vector at P; *ii)* the magnetic force vector on an electron at the moment it passes through P with speed \(v = 10^{5}\) m·s⁻¹ in the same direction as the currents.
<!-- solucion -->
*i)* P is 5 cm to the right of wire 1 <span class="nw">(\(B_1 = 4\cdot 10^{-5}\)</span> T, along <span class="nw">\(+\vec j\))</span> and 15 cm to the left of wire 2 <span class="nw">(\(B_2 = 6.67\cdot 10^{-6}\)</span> T, along <span class="nw">\(-\vec j\)):</span> \(\vec B = 3.33\cdot 10^{-5}\,\vec j\) T. *ii)* \(\vec F = q\,\vec v\times\vec B\) with \(q = -e\) and <span class="nw">\(\vec k\times\vec j = -\vec i\):</span> \(\vec F = 5.33\cdot 10^{-19}\,\vec i\) N.
{{< /pau >}}

{{< pau n="20" ref="July 2022 · Reserve" apartado="Block B, question B1 b)" >}}
A proton starting from rest is accelerated along positive OX through a potential difference of 850 V before entering a uniform magnetic field, perpendicular to its velocity, where it moves anticlockwise in a circle of radius 0.02 m in the XY plane. With diagrams, calculate: *i)* the magnitude of the magnetic field and *ii)* the electric field (vector) that would have to be applied for the proton’s path to be a straight line.
<!-- solucion -->
After the acceleration, \(v = \sqrt{2\,e\,\Delta V/m_p} = 4\cdot 10^{5}\) m/s. *i)* \(B = m_p\,v/(e\,R) = 0.21\) T; to turn anticlockwise starting along <span class="nw">\(+\vec i\),</span> the initial force points along <span class="nw">\(+\vec j\),</span> which needs \(\vec B\) along <span class="nw">\(-\vec k\).</span> *ii)* The electric force must cancel the magnetic one: \(\vec E = -8.5\cdot 10^{4}\,\vec j\) N/C <span class="nw">(\(E = v\,B\)).</span>
{{< /pau >}}

{{< pau n="22" ref="June 2021 · Reserve" apartado="Block B, question B1 b)" datos="g = 9.8\ \mathrm{m\,s^{-2}}" >}}
A straight wire 0.2 m long with a mass of \(8\cdot 10^{-3}\) kg lies along the OX axis in a uniform magnetic field \(\vec B = 0.5\,\vec k\) T and in the Earth’s gravitational field, which points along negative OY; no other forces act on the wire. Using a diagram, find the direction of the current needed for the wire to be in equilibrium, and calculate the current.
<!-- solucion -->
The magnetic force must point along \(+\vec j\) to balance the weight. With \(\vec F = I\,\vec L\times\vec B\) and \(\vec B\) along <span class="nw">\(+\vec k\),</span> that happens if \(\vec L\) points along \(-\vec i\) <span class="nw">(\(-\vec i\times\vec k = \vec j\)):</span> the current flows along negative OX. From <span class="nw">\(I\,L\,B = m\,g\):</span> \(I = 0.78\) A.
{{< /pau >}}

All 22 PAU questions, 16 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Origin of the magnetic field**

Created by moving charges and acts only on moving charges

Closed lines; no isolated poles

Not conservative: no \(E_p\) or potential

**Lorentz force**

\(\vec F = q\,\vec v\times\vec B\)&emsp;\(F = |q|\,v\,B\sin\theta\)

\(\vec F \perp \vec v\) and <span class="nw">\(\vec F \perp \vec B\):</span> no work, constant \(E_c\)

\(q < 0\): opposite to \(\vec v\times\vec B\)

**Charge with \(\vec v \perp \vec B\)**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Uniform circular motion</p><p>\(R = \dfrac{m\,v}{|q|\,B}\)&emsp;\(T = \dfrac{2\pi\,m}{|q|\,B}\)</p></div>

Accelerated first: \(|q|\,\Delta V = \tfrac12 m v^2\)

<span class="nw">\(\vec v \parallel \vec B\):</span> straight line; oblique: helix

Selector: \(v = E/B\)
<!-- columna -->
**Currents**

Straight wire: <span class="nw">\(B = \dfrac{\mu_0\,I}{2\pi\,d}\),</span> circles; right-hand rule

\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\)

Wire in a field: \(\vec F = I\,\vec L\times\vec B\)

Between wires: \(\dfrac{F}{L} = \dfrac{\mu_0\,I_1\,I_2}{2\pi\,d}\)

**Ideas that often come up**

- Currents in the same direction attract; opposite ones repel.
- Same direction: \(B = 0\) between the wires, next to the smaller <span class="nw">\(I\).</span> Opposite: outside.
- Proton and electron with equal <span class="nw">\(v\):</span> equal force, opposite turns; the proton has the larger radius.
- The period does not depend on the speed.
- The magnetic force does not change the kinetic energy.
{{< /resumen >}}
