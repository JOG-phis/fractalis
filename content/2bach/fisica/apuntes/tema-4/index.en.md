---
title: "Topic 4: Electromagnetic induction"
description: "Topic 4 of Physics in the 2nd year of Bachillerato: Faraday’s and Henry’s experiments, magnetic flux, the Faraday-Lenz law, a moving rod, loops entering a field, moving magnets and wires, the AC generator and how it comes up in the PAU in Andalusia."
summary: "Magnetic flux, the Faraday-Lenz law, motional emf and the AC generator, with PAU exam questions."
date: 2026-11-30
weight: 40
tema: 4
materia: ["fisica"]
pdf: "apuntes-induccion.pdf"
paginas: 15
tags: ["electromagnetic induction", "magnetic flux", "Faraday’s law", "Lenz’s law", "alternating current"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "If a current creates a magnetic field, can a magnetic field create a current?"
  texto: "It took Faraday ten years to find the answer: yes, but only if the field changes. That idea gives us the generators in power stations, transformers, induction hobs and wireless chargers."
  figura: "apertura-en.svg"
  figura_alt: "A bar magnet moves towards a coil connected to a galvanometer. The magnet’s field lines pass through the coil, the galvanometer needle is deflected and an arrow shows the induced current."
  figura_pie: "When the magnet approaches, the galvanometer needle moves. If the magnet stops, the needle goes back to zero."
  cita:
    texto: "Faraday, in his mind’s eye, saw lines of force traversing all space where the mathematicians saw centres of force attracting at a distance."
    autor: "James Clerk Maxwell"
    obra: "A Treatise on Electricity and Magnetism, 1873"
  pau:
    n: 52
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic. Fields that change with time and rotating loops are the most common problems."
---

{{< katex >}}

## 4.1 Faraday’s and Henry’s experiments

{{< margen >}}Faraday knew hardly any mathematics. He described induction with pictures, the lines of force, which Maxwell later turned into equations.{{< /margen >}}

After Oersted showed in 1820 that a current creates a magnetic field, many people looked for the opposite effect: getting a current from a magnet. Faraday managed it in 1831, and Henry in the United States at almost the same time. The key that everyone else had missed was that a magnet sitting still next to a circuit produces nothing: the current appears only while something *changes*.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 1820, Oersted, a current creates a magnetic field; 1831, Faraday, a changing field creates a current; 1832, Henry, self-induction; 1834, Lenz, direction of the induced current; 1865, Maxwell, equations of electromagnetism; 1882, Edison, first power station; 1888, Tesla, AC motor and power grid." pie="From a current that creates a field to the AC power grid." >}}

{{< margen nota "Galvanometer" >}}A very sensitive ammeter. Its needle swings one way or the other depending on the direction of the current.{{< /margen >}}

**What is observed.**

- When a magnet is brought towards a coil connected to a galvanometer, the needle is deflected. When it is moved away, the needle swings the other way. With the magnet at rest, it reads nothing.
- The same happens if the magnet is at rest and the coil moves: what matters is the relative motion.
- The faster the motion, the larger the deflection.
- With two coils close together, switching the current in one on or off produces a brief current in the other. While the current in the first is constant, there is no current in the second.

{{< clave >}}
A current is induced in a circuit when **the magnetic field passing through it changes**. This is called **electromagnetic induction**, and the current, the **induced current**.
{{< /clave >}}

## 4.2 Magnetic flux

{{< margen nota "The weber" >}}1 Wb = 1 T·m². Flux is a scalar and can be positive, negative or zero.{{< /margen >}}
{{< margen pau >}}Defining flux and when it is maximum or zero: P1, P5 and P6.{{< /margen >}}

To measure “how much field passes through” a loop we define the **magnetic flux**. For a uniform field and a flat surface of area <span class="nw">\(S\):</span>

{{< formula >}}\Phi = \vec B\cdot\vec S = B\,S\cos\theta{{< /formula >}}

where \(\vec S\) is a vector perpendicular to the surface with magnitude <span class="nw">\(S\),</span> and \(\theta\) is the angle between \(\vec B\) and <span class="nw">\(\vec S\),</span> that is, between the field and the *normal* to the loop. It is measured in webers (Wb). For a coil of \(N\) identical turns, the total flux is \(N\) times that of one turn.

{{< figura src="flujo-en.svg" alt="Three identical loops with their normal vector. In the first, the field lines are parallel to the normal and pass straight through: maximum flux. In the second they make an angle theta with the normal: the flux is B S cos theta. In the third they are parallel to the plane of the loop and do not pass through it: zero flux." ancho="456" pie="The flux depends on orientation: it is maximum when the field is perpendicular to the loop and zero when it is parallel to it." >}}

{{< margen error >}}Using the angle between the field and the *plane* of the loop instead of the angle with the normal. If the field makes 60° with the plane, it makes 30° with the normal.{{< /margen >}}

- **Maximum**, <span class="nw">\(\Phi = BS\),</span> when the field is perpendicular to the plane of the loop <span class="nw">(\(\theta = 0\)).</span>
- **Zero** when the field is parallel to the plane <span class="nw">(\(\theta = 90^\circ\)):</span> the field lines do not pass through the loop. There can be a field and zero flux at the same time.

For example, a square loop of side 10 cm in a 0.4 T field at 30° to its normal has a flux \(\Phi = 0.4\cdot 0.1^2\cos 30^\circ = 3.46\cdot 10^{-3}\) Wb. It would be maximum, \(4\cdot 10^{-3}\) Wb, with the field perpendicular to the loop, and zero with the field parallel to its plane.

Magnetic field lines are closed, so the flux through a closed surface is always zero: as many lines go in as come out.

## 4.3 The Faraday-Lenz law

### Faraday’s law

The electromotive force (emf) induced in a circuit equals the rate at which the magnetic flux through it changes, with the sign reversed:

{{< margen error >}}Thinking that a large flux produces a large emf. The emf depends on how fast the flux *changes*, not on its value.{{< /margen >}}
{{< margen pau >}}Emf from a field that changes with time: P5, P13, P15, P16, P18, P19, P21 and P22.{{< /margen >}}

{{< formula >}}\varepsilon = -\,\frac{d\Phi}{dt} \qquad \varepsilon_{\text{coil}} = -\,N\,\frac{d\Phi}{dt}{{< /formula >}}

Over an interval \(\Delta t\) we use the average emf, <span class="nw">\(\varepsilon_{\text{av}} = -\,\Delta\Phi/\Delta t\),</span> which equals the emf if the flux changes uniformly. Emf is measured in volts. If the circuit has a resistance <span class="nw">\(R\),</span> the induced current is \(I = \varepsilon/R\) (Ohm’s law).

**What matters is the change.** A large but constant flux induces nothing; a flux that is zero at one instant may be changing very quickly and induce a maximum emf, as happens in a rotating loop.

### Lenz’s law: the direction of the current

{{< margen >}}The minus sign in Faraday’s law is Lenz’s law.{{< /margen >}}

{{< clave >}}
The induced current flows in such a direction that the magnetic field it creates **opposes the change in flux** that produces it.
{{< /clave >}}

- If the flux **increases**, the induced field inside the loop is **opposite** to the external field.
- If the flux **decreases**, the induced field is in the **same direction** as the external one, to “top up” the flux being lost.

{{< margen pau >}}Direction of the induced current: P3, P4, P7, P8, P9, P14, P17, P18 and P21.{{< /margen >}}

Once the direction of the induced field is known, the direction of the current follows from the right-hand rule: with the thumb along the induced field, the fingers show the direction of the current. Seen from a point, an induced field coming towards the observer corresponds to an anticlockwise current.

{{< figura src="lenz-en.svg" alt="Left: the north pole of a magnet approaches a loop; the magnet’s field passes through the loop to the right and the induced field points to the left, opposing it. Right: the magnet moves away and the induced field points to the right, reinforcing the magnet’s field. The induced current flows in opposite directions in the two cases." ancho="463" pie="As the north pole approaches, the flux increases and the loop creates a field that opposes it: its nearer face behaves as a north pole and repels the magnet. As it moves away, the opposite happens." >}}

{{< margen >}}If the induced current helped the change, the magnet would speed up on its own and the energy would grow without limit.{{< /margen >}}

**Lenz and conservation of energy.** When a magnet is brought towards a loop, the loop repels it; when it is moved away, the loop attracts it. Work always has to be done against these forces, and that work is the electrical energy that appears in the circuit. Lenz’s law is a consequence of conservation of energy.

{{< resuelto "4.2" "A coil in a field that changes with time" >}}
A coil of 200 turns of radius 5 cm is in a field perpendicular to its turns of magnitude \(B(t) = 0.2\,t + 0.1\,t^2\) (SI). Find the induced emf at <span class="nw">\(t = 3\ \mathrm{s}\).</span>
<!-- resolucion -->
First the flux as a function of time; then differentiate, and only at the end substitute the instant. Area of one turn: <span class="nw">\(S = \pi\cdot 0.05^2 = 7.85\cdot 10^{-3}\ \mathrm{m^2}\).</span> The flux through each turn is <span class="nw">\(\Phi(t) = B(t)\,S\),</span> and

\[
\begin{aligned}
\varepsilon &= -\,N\,S\,\frac{dB}{dt} = -200\cdot 7.85\cdot 10^{-3}\,\frac{dB}{dt}\\
&= -1.57\,(0.2 + 0.2\,t)\\
\varepsilon(3) &= -1.57\cdot 0.8 = -1.26\ \mathrm{V}
\end{aligned}
\]

By Lenz’s law, the minus sign means that the current creates a field opposite to the external one, which is increasing.
{{< /resuelto >}}

## 4.4 Ways of changing the flux

Since <span class="nw">\(\Phi = B\,S\cos\theta\),</span> the flux changes if any of the three factors changes:

- **The field <span class="nw">\(B\):</span>** a field that changes with time, or a loop moving in a non-uniform field (near a magnet or a wire).
- **The area <span class="nw">\(S\):</span>** a moving side, a loop that changes shape, or a loop entering or leaving a region with a field.
- **The angle <span class="nw">\(\theta\):</span>** a rotating loop. This is the AC generator (section 4.5).

### A moving rod: motional emf

{{< margen >}}It can also be seen with the Lorentz force: the charges in the rod move with it through the field and feel a force along the rod.{{< /margen >}}

A rod of length \(L\) slides with velocity \(v\) along two conducting rails, perpendicular to a uniform field. In a time \(dt\) the area of the circuit changes by <span class="nw">\(dS = L\,v\,dt\),</span> so

{{< margen pau >}}Moving rod and loop entering a field: P9, P14 and P17.{{< /margen >}}

{{< formula >}}|\varepsilon| = \frac{d\Phi}{dt} = B\,L\,v{{< /formula >}}

{{< figura src="lado-movil-en.svg" alt="Two horizontal rails joined on the left and a vertical rod sliding to the right with velocity v. The magnetic field comes out of the page, shown as dots. The induced current flows down the rod. The length of the rod is L." ancho="375" pie="The rod moves to the right and the area increases. The outward flux grows, so the induced current creates an inward field: it flows clockwise." >}}

{{< resuelto "4.3" "A rod on rails" >}}
A 20 cm rod moves at 5 m/s along some rails, in a 0.5 T field perpendicular to the circuit. The resistance of the circuit is 2 Ω. Find the emf, the current and the magnetic force on the rod.
<!-- resolucion -->
\[
\begin{aligned}
\varepsilon &= B\,L\,v = 0.5\cdot 0.2\cdot 5 = 0.5\ \mathrm{V}\\
I &= \frac{\varepsilon}{R} = \frac{0.5}{2} = 0.25\ \mathrm{A}\\
F &= I\,L\,B = 0.25\cdot 0.2\cdot 0.5 = 0.025\ \mathrm{N}
\end{aligned}
\]

The magnetic force on the rod opposes its motion (Lenz’s law): to keep it moving at the same speed it has to be pushed.
{{< /resuelto >}}

### A loop entering or leaving a field

{{< margen error >}}Applying \(\varepsilon = BLv\) to a loop that is already entirely inside the field. If the flux does not change, there is no emf.{{< /margen >}}

While a loop enters a region with a field, the area “inside” grows and an emf <span class="nw">\(BLv\)</span> appears, where \(L\) is the side perpendicular to the velocity. Once it is completely inside, the flux does not change and there is no emf. As it leaves, the emf appears again in the opposite direction.

{{< figura src="entra-en.svg" alt="A square loop moves towards a region with a magnetic field into the page. On the right, two graphs against time: the flux rises while the loop enters, stays constant while it is inside and falls while it leaves; the emf is negative on entering, zero inside and positive on leaving." ancho="500" pie="A loop crosses a region with a field. There is an emf only while it enters or leaves, and its sign changes from one stage to the other." >}}

For example, a square loop of side 10 cm entering a 0.3 T field perpendicular to it at 2 m/s has an emf \(\varepsilon = B\,L\,v = 0.3\cdot 0.1\cdot 2 = 0.06\) V while it enters, that is, for <span class="nw">\(t = 0.1/2 = 0.05\) s.</span> Afterwards, while it moves inside the field, <span class="nw">\(\varepsilon = 0\).</span>

### Moving magnets and wires

{{< margen nota "Lenz recipe" >}}1\) Direction of the external field inside the loop. 2) Is the flux increasing or decreasing? 3) Induced field: opposite if it increases, the same if it decreases. 4) Current: right-hand rule.{{< /margen >}}
{{< margen pau >}}Magnet or wire and a loop: P3, P4 and P7.{{< /margen >}}

These questions only ask for the direction of the current. The field of a magnet or a wire is stronger close to it, so bringing the loop closer increases the flux and moving it away decreases it. If the loop moves parallel to the wire, at a constant distance, the flux does not change and there is no current. If the current in the wire changes, the field changes and so does the flux.

{{< figura src="hilo-espira-en.svg" alt="A vertical wire with the current flowing upwards. To its right the field goes into the page (crosses) and a circular loop moves away from the wire with velocity v. The induced current in the loop flows clockwise." ancho="365" pie="The wire creates a field into the page on its right. If the loop moves away, the flux decreases and the induced current reinforces the field: clockwise." >}}

{{< ampliacion "Eddy currents and self-induction" >}}
A changing field also induces currents in a block of metal: these are *eddy currents*, or Foucault currents. They heat the metal (this is how induction hobs work) and slow down conductors moving through a field (magnetic brakes on trains and fairground rides). In addition, a coil carrying a changing current induces an emf in itself that opposes the change in current: this is *self-induction*, which Henry studied in 1832.
{{< /ampliacion >}}

## 4.5 The AC generator

{{< margen >}}In real alternators the magnet (an electromagnet) rotates and the coil is fixed, but the result is the same.{{< /margen >}}

A loop of area \(S\) rotates with constant angular velocity \(\omega\) in a uniform field \(B\) perpendicular to the axis of rotation. The angle between the field and the normal is \(\theta = \omega t\) (if the flux is maximum at <span class="nw">\(t = 0\)).</span> Differentiating, with <span class="nw">\(\varepsilon = -\,d\Phi/dt\):</span>

{{< margen error >}}Writing <span class="nw">\(\varepsilon_{\max} = B\,S\),</span> forgetting <span class="nw">\(\omega\).</span> If the loop rotates twice as fast, the maximum emf doubles.{{< /margen >}}
{{< margen pau >}}A rotating loop or coil: P2, P10, P11, P12 and P20.{{< /margen >}}

{{< formula >}}\Phi(t) = B\,S\cos(\omega t) \qquad \varepsilon(t) = B\,S\,\omega\,\sin(\omega t){{< /formula >}}

For a coil of \(N\) turns, <span class="nw">\(\varepsilon_{\max} = N\,B\,S\,\omega\),</span> with <span class="nw">\(\omega = 2\pi f\).</span> The emf changes sign twice in each turn: it is an **alternating emf** and the current it produces is **alternating current**.

{{< figura src="generador-en.svg" alt="A loop rotates about a vertical axis between the north and south poles of a magnet, with a horizontal field. On the right, the flux, dashed, is a cosine function of time and the emf a sine function: when one is maximum, the other is zero." ancho="500" pie="A loop rotates between the poles of a magnet. When the flux is maximum, the emf is zero, and when the flux is zero, the emf is maximum." >}}

**If the axis of rotation is parallel to the field,** the loop always contains \(\vec B\) and the flux is zero at all times: nothing is induced. That is why the field has to be perpendicular to the axis.

**If the flux is zero at <span class="nw">\(t = 0\),</span>** that is, if the loop starts parallel to the field, we write \(\Phi(t) = B\,S\sin(\omega t)\) and then <span class="nw">\(\varepsilon(t) = -\,B\,S\,\omega\cos(\omega t)\).</span> What matters is reading the initial condition in the question.

{{< resuelto "4.5" "An alternator" >}}
A coil of 100 rectangular turns measuring 20 × 10 cm rotates at 50 Hz in a 0.2 T field. Write the emf as a function of time, if the flux is maximum at <span class="nw">\(t = 0\).</span>
<!-- resolucion -->
\(\omega = 2\pi f = 100\pi\) rad/s and <span class="nw">\(S = 0.2\cdot 0.1 = 0.02\ \mathrm{m^2}\):</span>

\[
\begin{aligned}
\varepsilon_{\max} &= N\,B\,S\,\omega = 100\cdot 0.2\cdot 0.02\cdot 100\pi = 126\ \mathrm{V}\\
\varepsilon(t) &= 126\,\sin(100\pi\,t)\ \ \mathrm{V}
\end{aligned}
\]
{{< /resuelto >}}

{{< ampliacion "The transformer" >}}
Two coils wound on the same iron core share the flux. An alternating current in the first (the primary) creates a changing flux that induces an emf in the second (the secondary). Since the emf per turn is the same, <span class="nw">\(\varepsilon_2/\varepsilon_1 = N_2/N_1\).</span> This is how the voltage is stepped up to transmit energy with small losses and then stepped down for use at home. With direct current the flux does not change and the transformer does not work: that is why the grid uses alternating current.
{{< /ampliacion >}}

{{< ampliacion "Maxwell’s synthesis" >}}
Faraday showed that a changing magnetic field creates an electric field. In 1865 Maxwell proposed the symmetrical idea: a changing electric field creates a magnetic field. Putting the two together, each field can sustain the other and travel without charges or currents: an *electromagnetic wave*. When Maxwell worked out its speed, he got the speed of light. Light is an electromagnetic wave, as topics 5 and 6 will show.
{{< /ampliacion >}}

## 4.6 How to solve an induction problem

{{< margen error >}}Substituting the instant before differentiating. If <span class="nw">\(B = 3t^2\),</span> at \(t = 2\) s you do not differentiate “12” but <span class="nw">\(3t^2\).</span>{{< /margen >}}

**Numerical problems.**

- A diagram with the loop, its normal and the field. Identify the angle between \(\vec B\) and the normal.
- Write the flux as a function of time: <span class="nw">\(\Phi(t) = N\,B(t)\,S(t)\cos\theta(t)\).</span> Only what changes changes.
- Differentiate: <span class="nw">\(\varepsilon = -\,d\Phi/dt\).</span> If the change is uniform, <span class="nw">\(\varepsilon = -\,\Delta\Phi/\Delta t\)</span> is enough.
- Current: <span class="nw">\(I = \varepsilon/R\).</span> Maximum emf of a generator: <span class="nw">\(N B S \omega\).</span>

**Questions about direction.** Use the Lenz recipe from section 4.4 and always draw the external field, the induced field and the current. Finish with a sentence: “the flux increases, the induced field opposes it, the current flows…”.

**True or false.** It is nearly always about telling the flux apart from its change: zero flux does not mean zero field, and zero emf does not mean zero flux.

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Block B, part a1)" >}}
Say, giving reasons, whether the following statements are true: *i)* if the magnetic flux through a surface is zero, then the magnetic field must be zero; *ii)* the induced electromotive force will be non-zero if the flux is non-zero.
<!-- solucion -->
*i)* False: the flux is also zero if the field is parallel to the surface <span class="nw">(\(\cos\theta = 0\)),</span> even though the field is not zero. *ii)* False: the emf depends on how the flux changes, not on its value. A constant flux, however large, induces nothing.
{{< /pau >}}

{{< pau n="4" ref="June 2025 · Reserve 2" apartado="Block B, part a)" >}}
A current \(I\) flows in the positive direction along a very long straight conductor lying on the OY axis. A circular loop is placed to the right of this conductor, in the XY plane. With the help of a diagram that includes the induced field inside the loop and the induced current, explain in which direction the induced current flows in the loop in the following cases: *i)* the current in the conductor is increased; *ii)* the current in the conductor is kept constant and the loop moves away from it in the XY plane.
<!-- solucion -->
To the right of the wire, its field points along \(-\vec k\) (right-hand rule) and is stronger close to it. *i)* As \(I\) increases, the flux along \(-\vec k\) increases: the induced field points along \(+\vec k\) and the current is anticlockwise seen from <span class="nw">\(+\vec k\).</span> *ii)* As it moves away, the loop is in a weaker field and the flux decreases: the induced field points along \(-\vec k\) and the current is clockwise.
{{< /pau >}}

{{< pau n="11" ref="June 2026 · Main exam" apartado="Block B, part b1)" >}}
In a wind farm on the Strait of Gibraltar, a wind turbine has a circular loop of area 40 cm² that rotates at 1500 rpm about an axis along its diameter, perpendicular to a uniform magnetic field of magnitude 0.25 T. The loop has a resistance of 10 Ω. Take the flux to be maximum at \(t = 0\) s. *i)* Find the magnetic flux as a function of time. *ii)* Calculate the electromotive force and the induced current in the loop as functions of time. Is the current in the loop direct or alternating?
<!-- solucion -->
With \(\omega = 1500\) rpm \(= 50\pi\) rad/s and <span class="nw">\(S = 4\cdot 10^{-3}\ \mathrm{m^2}\):</span> *i)* <span class="nw">\(\Phi = B\,S\cos(\omega t) = 10^{-3}\cos(50\pi\,t)\)</span> Wb. *ii)* <span class="nw">\(\varepsilon = -\,d\Phi/dt = 0.157\sin(50\pi\,t)\)</span> V and <span class="nw">\(I = \varepsilon/R = 1.57\cdot 10^{-2}\sin(50\pi\,t)\)</span> A. It is alternating: it changes direction every half turn.
{{< /pau >}}

{{< figura src="pau-lado-movil-en.svg" alt="Diagram for question P14: a rectangular circuit closed on the right with a vertical moving side, of length a, travelling to the right with velocity v; the field B comes out of the page." ancho="210" pie="P14. Diagram from the question." >}}

{{< pau n="14" ref="June 2025 · Main exam" apartado="Block B, part b1)" >}}
The moving side of the rectangular loop in the figure, of length \(a = 0.15\) m, moves at a constant velocity of 0.2 m·s⁻¹ inside a uniform magnetic field of magnitude 2 T (out of the page, as in the diagram). The electrical resistance of the loop is 50 Ω. Find, giving reasons: *i)* the magnitude of the electromotive force; *ii)* the current; *iii)* the direction of the induced current in the situation shown. Draw the induced field inside the loop.
<!-- solucion -->
*i)* <span class="nw">\(|\varepsilon| = B\,a\,v = 2\cdot 0.15\cdot 0.2 = 0.06\)</span> V. *ii)* <span class="nw">\(I = |\varepsilon|/R = 1.2\cdot 10^{-3}\)</span> A. *iii)* As the moving side advances, the area of the circuit (between the moving side and the fixed side on the right) decreases, and so does the outward flux: the induced field points out of the page and the current is anticlockwise.
{{< /pau >}}

{{< pau n="18" ref="July 2024 · Main exam" apartado="Block B, question B1 b)" >}}
A circular loop of radius 20 cm lies in the XY plane in a region with a time-varying magnetic field \(B(t) = 3\,t^2 - 2\,t\) (SI) in the negative direction of the OZ axis. *i)* Find the expression for the magnetic flux as a function of time. *ii)* Calculate the induced electromotive force at <span class="nw">\(t = 2\) s.</span> *iii)* Explain the direction of the induced current in the loop.
<!-- solucion -->
<span class="nw">\(S = \pi\cdot 0.2^2 = 0.126\ \mathrm{m^2}\).</span> *i)* Taking the normal along \(-\vec k\) (the direction of the field): <span class="nw">\(\Phi(t) = 0.126\,(3t^2 - 2t)\)</span> Wb. *ii)* <span class="nw">\(\varepsilon = -\,d\Phi/dt = -0.126\,(6t - 2)\);</span> at <span class="nw">\(t = 2\) s,</span> <span class="nw">\(\varepsilon = -1.26\)</span> V. *iii)* At \(t = 2\) s the field along \(-\vec k\) is increasing: the induced field points along \(+\vec k\) and the current is anticlockwise seen from <span class="nw">\(+\vec k\).</span>
{{< /pau >}}

All 22 PAU questions, 15 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Magnetic flux**

\(\Phi = \vec B\cdot\vec S = B\,S\cos\theta\)&emsp;(Wb = T·m²)

<span class="nw">\(\theta\):</span> angle between \(\vec B\) and the *normal*

Maximum: \(\vec B \perp\) loop; zero: \(\vec B \parallel\) loop

Coil: \(N\) times that of one turn

**The Faraday-Lenz law**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Induced emf</p><p>\(\varepsilon = -\,N\,\dfrac{d\Phi}{dt}\)&emsp;\(I = \dfrac{\varepsilon}{R}\)</p></div>

Lenz: the induced current opposes the change in flux

Flux increasing: \(\vec B_{\text{ind}}\) opposite; decreasing: same direction
<!-- columna -->
**Ways of changing the flux**

<span class="nw">\(B(t)\):</span> differentiate the flux and substitute at the end

Moving rod or loop entering a field: <span class="nw">\(|\varepsilon| = B\,L\,v\)</span>

Loop inside the field and at rest relative to it: <span class="nw">\(\varepsilon = 0\)</span>

**Generator**

\(\Phi = N B S\cos(\omega t)\)&emsp;\(\varepsilon = N B S\omega\sin(\omega t)\)

<span class="nw">\(\varepsilon_{\max} = N B S\omega\),</span>&emsp;\(\omega = 2\pi f\)

Maximum flux \(\leftrightarrow\) zero emf, and vice versa

**Ideas that often come up**

- Zero flux does not mean zero field.
- Zero emf does not mean zero flux.
- <span class="nw">\(B = at + b\):</span> constant emf.
- Loop moving parallel to a wire: no current.
{{< /resumen >}}
