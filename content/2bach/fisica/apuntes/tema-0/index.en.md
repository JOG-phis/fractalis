---
title: "Topic 0: Work and energy"
description: "Topic 0 of Physics in the 2nd year of Bachillerato (revision of year 1): forces on an inclined plane, work, the work–energy theorem, potential energy, conservation of energy and how it comes up in the PAU in Andalusia."
summary: "Revision of year 1: forces, work, kinetic and potential energy and conservation of energy, with PAU exam questions."
date: 2026-11-29
weight: 1
tema: 0
materia: ["fisica"]
pdf: "apuntes-trabajo-energia.pdf"
paginas: 17
tags: ["work", "kinetic energy", "potential energy", "conservation of energy", "friction"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Revision of year 1"
  pregunta: "Why does a roller-coaster car never climb back up as high as the point it started from?"
  texto: "Energy does not disappear: it changes form. Following it —from potential to kinetic, from kinetic to heat— is the shortest way to solve many motion problems."
  figura: "apertura-en.svg"
  figura_alt: "A roller-coaster car at three points, A (top), B (bottom) and C (half-way up), and below each point a bar showing potential energy, kinetic energy and the heat lost to friction: the total is always the same, but by C part of it has already been lost as heat."
  cita:
    texto: "…in physics today, we have no knowledge of what energy is."
    autor: "Richard Feynman"
    obra: "The Feynman Lectures on Physics, 1963"
  pau:
    n: 28
    de: 39
    texto: "Andalusian PAU papers since 2020 include a part on this topic, almost always in block A."
---

{{< katex >}}

## 0.1 The forces in every problem

Almost every energy problem in the PAU (the university entrance exam) starts from the same scene: a body going up or down an inclined plane, or being dragged along the floor. Before talking about energy we need to know which forces act on it and how big each one is. This is the year 1 dynamics we will need throughout the topic.

### The free-body diagram

{{< margen pau >}}“Draw a diagram of the forces…” comes up in almost every problem and is usually worth 0.25 points. P7, P8, P9 and P11 to P14 ask for it.{{< /margen >}}
{{< margen error >}}Drawing a “force of motion” in the direction of the velocity. If the body moves at constant velocity, the forces balance: no force in the direction of motion is needed.{{< /margen >}}

Draw the body on its own and, on it, every force that other bodies exert on it, each one as a vector starting on the body. Do not draw the forces the body exerts on others: velocity is not a force.

| Force | Direction | Magnitude |
| :--- | :--- | :--- |
| **Weight**, \(\vec P\) | Vertical, downwards | \(P = m\,g\) |
| **Normal**, \(\vec N\) | Perpendicular to the surface, outwards | From Newton’s 2nd law on the perpendicular axis |
| **Friction**, \(\vec F_r\) | Parallel to the surface, opposite to the velocity | \(F_r = \mu\,N\) |
| **Tension**, \(\vec T\) | Along the string, pulling on the body | From the question or Newton’s 2nd law |
| **Applied force**, \(\vec F\) | As given in the question | From the question |

{{< margen >}}We keep the letter \(P\) for weight, as in the Spanish PDF, because \(W\) is work. In every topic: weight in <span class="c-peso">ink</span>, normal in <span class="c-normal">green</span>, friction in <span class="c-rozamiento">orange</span> and applied force in <span class="c-aplicada">ochre</span>.{{< /margen >}}

Once the diagram is drawn, choose a pair of axes and apply Newton’s second law on each one: <span class="nw">\(\sum F_x = m\,a\),</span> and \(\sum F_y = 0\) if the body stays on the surface.

### The inclined plane

Take the \(x\) axis parallel to the plane and the \(y\) axis perpendicular to it. That way the normal force and friction lie on the axes, and only the weight has to be resolved:

\[
P_x = m\,g\sin\alpha \qquad\qquad P_y = m\,g\cos\alpha
\]

{{< figura src="plano-inclinado.svg" alt="A block moving up a plane inclined at an angle alpha. Acting on it: the weight, vertically downwards, with its components Px along the plane and Py perpendicular to it; the normal force, perpendicular to the plane; and friction, down the plane, opposite to the velocity." ancho="470" pie="A block moving *up* an inclined plane with friction. \(P_x\) and \(P_y\) are the components of the weight, not new forces. The angle between \(\vec P\) and \(P_y\) is the same \(\alpha\) as the plane: their sides are perpendicular to the sides of the plane." >}}

{{< margen error >}}Swapping sine and cosine in \(P_x\) and <span class="nw">\(P_y\).</span> Check with <span class="nw">\(\alpha = 0\):</span> on level ground, \(P_x\) must be zero.{{< /margen >}}

As the block stays on the plane, the forces along \(y\) balance:

{{< formula >}}N = m\,g\cos\alpha \;\Longrightarrow\; F_r = \mu\,m\,g\cos\alpha{{< /formula >}}

{{< margen pau >}}Inclined plane with friction: P7, P8, P11, P14 and P15.{{< /margen >}}

Friction always opposes the velocity. So its direction changes depending on whether the block goes up or down, and so does the acceleration:

- **Going up:** \(P_x\) and \(F_r\) both point down the plane and both slow the block down.
- **Going down:** \(P_x\) speeds it up and <span class="nw">\(F_r\),</span> now pointing up the plane, slows it down.

\[
\begin{aligned}
a_{\text{up}} &= -\,g\,(\sin\alpha + \mu\cos\alpha)\\
a_{\text{down}} &= g\,(\sin\alpha - \mu\cos\alpha)
\end{aligned}
\]

### Pulling a body with a force at an angle

{{< margen pau >}}A suitcase dragged by a strap (P9) and a block slowed down by a force angled backwards (P12).{{< /margen >}}

If the force \(\vec F\) makes an angle \(\theta\) with the ground, its vertical component \(F\sin\theta\) helps to lift the body and the normal force decreases. Vertically:

\[
\begin{aligned}
N + F\sin\theta - m\,g &= 0\\
N &= m\,g - F\sin\theta
\end{aligned}
\]

{{< figura src="fuerza-inclinada.svg" alt="A block on the ground pulled by a force F at an angle theta to the horizontal; the weight, the normal force and friction, backwards, also act on it." ancho="330" pie="A body dragged by a force at an angle \(\theta\) to the ground." >}}

{{< clave >}}
The normal force is **not always** <span class="nw">\(m\,g\).</span> It is \(m\,g\) only on level ground with no other vertical forces; on an inclined plane it is <span class="nw">\(m\,g\cos\alpha\),</span> and when pulling upwards at an angle, <span class="nw">\(m\,g - F\sin\theta\).</span> Since <span class="nw">\(F_r = \mu N\),</span> a mistake in the normal force carries over into friction and into the whole energy balance.
{{< /clave >}}

## 0.2 The work done by a force

A force does work when its point of application moves and the force has a component along the displacement. For a constant force and a straight-line displacement, the work is the scalar product of force and displacement:

{{< margen >}}Work is a **scalar**: it can be positive, negative or zero, but it has no direction.{{< /margen >}}

{{< formula >}}W = \vec F\cdot\Delta\vec r = F\,\Delta r\cos\theta{{< /formula >}}

where \(\theta\) is the angle between \(\vec F\) and <span class="nw">\(\Delta\vec r\).</span> In SI units it is measured in joules: 1 J = 1 N · 1 m.

### The sign of the work

{{< margen error >}}Forgetting the sign. The work done by friction is always negative; the work done by weight is negative going up and positive going down.{{< /margen >}}

The angle \(\theta\) decides the sign. A force with a component in the direction of motion does positive work; if its component opposes the motion, the work is negative; if it is perpendicular to the displacement, it does no work.

{{< figura src="signo-trabajo.svg" alt="Three blocks with the same displacement to the right and a force F at different angles: less than 90 degrees, positive work; 90 degrees, zero work; more than 90 degrees, negative work." ancho="520" pie="Same displacement, three angles. Only the component of \(\vec F\) along \(\Delta\vec r\) counts." >}}

### The work done by the usual forces

{{< margen error >}}Saying that the normal force and the weight do no work on level ground because they “cancel out”. They do no work because they are perpendicular to the displacement.{{< /margen >}}

Using section 0.1, the work done by each force over a displacement \(d\) is:

| Force | Work | Why |
| :--- | :--- | :--- |
| **Normal** | \(W_N = 0\) | Always perpendicular to the displacement |
| **Weight** | \(W_P = -\,m\,g\,\Delta h\) | Only the height difference counts: negative going up, positive going down |
| **Friction** | \(W_r = -\,\mu\,N\,d\) | Always opposite to the velocity <span class="nw">(\(\theta = 180^\circ\))</span> |
| **Applied force** | \(W_F = F\,d\cos\theta\) | <span class="nw">\(\theta\):</span> angle between \(\vec F\) and the displacement |

{{< margen >}}On an inclined plane, \(W_P = -\,m\,g\sin\alpha\cdot d\) and <span class="nw">\(d\sin\alpha = h\):</span> that is why the height is enough.{{< /margen >}}

The **total work** on a body is the sum of the work done by all the forces acting on it, and it equals the work done by the resultant force: <span class="nw">\(W_{\text{total}} = \vec F_R\cdot\Delta\vec r\).</span>

### A variable force: the spring

{{< margen error >}}Working out the spring’s work as <span class="nw">\(W = k\,x\cdot x\).</span> The force is not constant: you get twice the right answer.{{< /margen >}}

If the force changes along the way, \(W = F\,d\) no longer works. If it depends only on position, the work is the **area under the \(F\)–\(x\) graph**. To stretch or compress a spring of constant \(k\) you need a force \(F = k\,x\) (Hooke’s law), which grows with the deformation: the area is a triangle.

{{< figura src="muelle-area.svg" alt="Graph of force against extension for a spring: a straight line through the origin, F = k x. The area of the triangle under the line up to x is the work, one half k x squared." ancho="300" pie="The work needed to deform a spring from \(0\) to \(x\) is the area of the triangle." >}}

The spring, in turn, does work on the body that is equal in size and opposite in sign. Between two deformations \(x_1\) and <span class="nw">\(x_2\):</span>

\[
W_{\text{spring}} = -\left(\tfrac12\,k\,x_2^2 - \tfrac12\,k\,x_1^2\right)
\]

{{< resuelto "0.2" "The work done by each force" >}}
A 10 kg box is dragged 5 m across level ground by a rope pulled with a 50 N force at 37° to the ground. The coefficient of friction is 0.3. Find the work done by each force and the total work. Take <span class="nw">\(g = 9.8\ \mathrm{m\,s^{-2}}\).</span>
<!-- resolucion -->
Normal force (vertical axis) and friction:

\[
\begin{aligned}
N &= m\,g - F\sin 37^\circ = 98 - 30.1 = 67.9\ \mathrm{N}\\
F_r &= \mu N = 0.3\cdot 67.9 = 20.4\ \mathrm{N}
\end{aligned}
\]

Work done by each force:

\[
\begin{aligned}
W_F &= F\,d\cos 37^\circ = 50\cdot 5\cos 37^\circ\\
&= 199.7\ \mathrm{J}\\
W_r &= -F_r\,d = -20.4\cdot 5 = -101.9\ \mathrm{J}\\
W_P &= W_N = 0\\
W_{\text{total}} &= 199.7 - 101.9 = 97.8\ \mathrm{J}
\end{aligned}
\]
{{< /resuelto >}}

## 0.3 Kinetic energy

**Energy** is the ability of a body or a system to cause changes: to do work or to transfer heat. In this topic we deal with *mechanical* energy: kinetic and potential (gravitational and elastic). Kinetic energy is the energy a body has because it is moving:

{{< margen >}}In the Spanish PDF kinetic energy is \(E_c\) (*energía cinética*); many English books write <span class="nw">\(E_k\).</span>{{< /margen >}}

{{< formula >}}E_c = \tfrac12\,m\,v^2{{< /formula >}}

It is never negative, because \(m > 0\) and <span class="nw">\(v^2 \geq 0\),</span> and it does not depend on the direction of the velocity, only on its magnitude.

### The work–energy theorem

{{< margen nota "Another name" >}}In Spanish it is also called the *teorema de las fuerzas vivas* (theorem of living forces), and the PAU sometimes uses that name.{{< /margen >}}

If a constant resultant force acts on a body over a displacement <span class="nw">\(d\),</span> the body moves with uniform acceleration and <span class="nw">\(v_B^2 = v_A^2 + 2\,a\,d\).</span> Multiplying by \(m/2\) and using <span class="nw">\(F_R = m\,a\):</span>

\[
\tfrac12\,m\,v_B^2 - \tfrac12\,m\,v_A^2 = m\,a\,d = F_R\,d = W_{\text{total}}
\]

{{< ampliacion "For any force and any path" "General proof" >}}
The result does not need the force to be constant or the path to be straight. Over an elementary displacement <span class="nw">\(d\vec r = \vec v\,dt\),</span> the resultant force \(\vec F_R = m\,\dfrac{d\vec v}{dt}\) does work

\[
\begin{aligned}
dW &= \vec F_R\cdot d\vec r = m\,\frac{d\vec v}{dt}\cdot\vec v\,dt\\
&= m\,\vec v\cdot d\vec v = d\!\left(\tfrac12\,m\,v^2\right)
\end{aligned}
\]

because <span class="nw">\(d(\vec v\cdot\vec v) = 2\,\vec v\cdot d\vec v\).</span> Adding up (integrating) these elementary amounts of work between positions A and B:

\[
W_{\text{total}} = \int_A^B dW = \tfrac12\,m\,v_B^2 - \tfrac12\,m\,v_A^2
\]
{{< /ampliacion >}}

{{< clave "The work–energy theorem" >}}
The total work done by all the forces acting on a body equals the change in its kinetic energy:

\[
W_{\text{total}} = \Delta E_c = E_{c,B} - E_{c,A}
\]

If the total work is positive, the body speeds up; if it is negative, it slows down; if it is zero, its speed does not change.
{{< /clave >}}

{{< margen pau >}}Questions on this theorem: P2 and P3.{{< /margen >}}
{{< margen >}}A force that is always perpendicular to the velocity, such as the centripetal force in uniform circular motion, does no work: it changes the direction of the velocity, not its magnitude.{{< /margen >}}

Read the theorem carefully: what decides whether kinetic energy increases is the *total* work. A force can do positive work on a body that is slowing down, if other forces do more negative work.

## 0.4 Conservative forces and potential energy

{{< margen pau >}}Do conservative forces always do zero work? That is question P3.{{< /margen >}}

A force is **conservative** if the work it does between two points A and B does not depend on the path taken, only on the start and end points. A direct consequence: on a closed path, back to the starting point, its work is zero.

A force is **non-conservative** if the work it does between A and B does depend on the path. Friction is the classic case: the longer the path, the more energy is dissipated.

{{< figura src="dos-caminos.svg" alt="Two paths between points A and B, separated by a height h: path 1 is straight and path 2 is a longer curve." ancho="330" pie="To take a body from A to B, the work done by the weight is \(-\,m\,g\,h\) along path 1 and along path 2. The work done by friction would be larger, in absolute value, along path 2, which is longer." >}}

| Conservative | Non-conservative |
| :--- | :--- |
| Weight (gravitational), elastic force of a spring, electric force | Friction, air or water resistance, applied forces (pulling, pushing), tension in a string, the force of an engine |

### Potential energy

{{< margen >}}What has physical meaning is the **change** in potential energy. The value of \(E_p\) at a point depends on the chosen zero.{{< /margen >}}

Each conservative force has an associated **potential energy** <span class="nw">\(E_p\),</span> which depends only on position, defined so that the work done by the force equals the decrease in that energy:

{{< formula >}}W_{\text{cons}}(A\to B) = -\,\Delta E_p = E_{p,A} - E_{p,B}{{< /formula >}}

If the conservative force does positive work, the potential energy decreases; if it does negative work (the weight when a body goes up), it increases.

{{< margen nota "In topic 1" >}}Far from the surface, \(g\) is not constant and gravitational potential energy is <span class="nw">\(E_p = -\,G\,M\,m/r\),</span> with the zero at infinity.{{< /margen >}}

- **Gravitational, near the surface:** since <span class="nw">\(W_P = -\,m\,g\,\Delta h\),</span> the potential energy associated with the weight is <span class="nw">\(E_p = m\,g\,h\),</span> with \(h\) measured from whatever level we choose as zero. Below that level it is negative; that is fine, because only differences matter.
- **Elastic:** from the spring’s work, with the zero at the equilibrium position <span class="nw">(\(x = 0\)),</span> <span class="nw">\(E_{p,\text{el}} = \tfrac12\,k\,x^2\).</span>

## 0.5 Conservation of energy

The **mechanical energy** of a body is the sum of its kinetic and potential energy:

{{< formula >}}E_m = E_c + E_p{{< /formula >}}

Let us split the total work into the work done by conservative forces and by non-conservative ones, <span class="nw">\(W_{\text{total}} = W_{\text{cons}} + W_{\text{nc}}\).</span> By the work–energy theorem, <span class="nw">\(W_{\text{total}} = \Delta E_c\),</span> and by the definition of potential energy, <span class="nw">\(W_{\text{cons}} = -\,\Delta E_p\).</span> So:

\[
\begin{aligned}
W_{\text{nc}} - \Delta E_p &= \Delta E_c\\
W_{\text{nc}} &= \Delta E_c + \Delta E_p
\end{aligned}
\]

{{< margen error >}}Adding the work done by the weight *and* the change in potential energy. That counts the same thing twice: use either \(W_P\) (with the work–energy theorem) or \(\Delta E_p\) (with mechanical energy), never both.{{< /margen >}}
{{< margen pau >}}P4 and P6 are questions on this balance.{{< /margen >}}

{{< clave "Mechanical energy balance" >}}
The work done by non-conservative forces equals the change in mechanical energy:

\[
W_{\text{nc}} = \Delta E_m = E_{m,B} - E_{m,A}
\]
{{< /clave >}}

### When only conservative forces do work

{{< margen pau >}}No friction: P1, P5 and the frictionless parts of P13 and P16.{{< /margen >}}
{{< margen >}}Note the detail: non-conservative forces, such as the normal force, may act as long as they do no work.{{< /margen >}}

If the non-conservative forces do no work <span class="nw">(\(W_{\text{nc}} = 0\)),</span> mechanical energy is conserved:

{{< formula >}}E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}{{< /formula >}}

This is the **principle of conservation of mechanical energy**. It does not require the resultant force to be zero: in free fall the resultant is the weight, and mechanical energy is conserved. What happens is an exchange: whatever kinetic energy gains, potential energy loses.

### With friction: energy is dissipated

{{< margen pau >}}With friction: P7, P10, P11, P15 and P16. It is the most common problem in the topic.{{< /margen >}}
{{< margen >}}Total energy —mechanical plus internal— is always conserved. What is not conserved with friction is *mechanical* energy.{{< /margen >}}

The work done by friction is always negative, so mechanical energy decreases. That energy does not vanish: it becomes internal energy of the surfaces in contact, which warm up. If friction is the only non-conservative force doing work:

\[
E_{m,B} = E_{m,A} + W_r = E_{m,A} - F_r\,d
\]

{{< figura src="balance-rozamiento-en.svg" alt="Two energy bars. At A, all the mechanical energy. At B, the same total height shared between potential energy, kinetic energy and the heat dissipated by friction." ancho="300" pie="With friction, the mechanical energy at B is less than at A. The difference is the energy dissipated as heat, \(|W_r|\)." >}}

{{< resuelto "0.6" "The same problem, by dynamics and by energy" >}}
A 10 kg mass is released from the top of an inclined plane 3 m high at 30° to the horizontal. The coefficient of friction is 0.1. Find the speed at the bottom of the plane using dynamics and using energy. Take <span class="nw">\(g = 9.8\ \mathrm{m\,s^{-2}}\).</span>
<!-- resolucion -->
The length of the plane is <span class="nw">\(s = h/\sin 30^\circ = 6\ \mathrm{m}\).</span>

**1) By dynamics.** Along the plane, \(P_x = m\,g\sin\theta\) acts downwards and friction \(F_r = \mu\,m\,g\cos\theta\) acts upwards:

\[
\begin{aligned}
a &= g\,(\sin\theta - \mu\cos\theta)\\
&= 9.8\,(0.5 - 0.0866) = 4.05\ \mathrm{m\,s^{-2}}\\
v &= \sqrt{2\,a\,s} = \sqrt{2\cdot 4.05\cdot 6} = 6.97\ \mathrm{m\,s^{-1}}
\end{aligned}
\]

**2) By energy.** With the zero of \(E_p\) at the bottom of the plane and <span class="nw">\(E_{c,A} = 0\):</span>

\[
m\,g\,h - \mu\,m\,g\cos\theta\cdot s = \tfrac12\,m\,v^2
\]

\[
\begin{aligned}
v^2 &= 2\,g\,h\,(1 - \mu\cot\theta)\\
v &= \sqrt{2\cdot 9.8\cdot 3\,(1 - 0.1\cot 30^\circ)}\\
&= 6.97\ \mathrm{m\,s^{-1}}
\end{aligned}
\]

Both methods agree, and in both the mass cancels: the final speed does not depend on <span class="nw">\(m\).</span> The energy method is shorter and does not need the acceleration to be constant: that is why the PAU asks for it when it says “using energy considerations”.
{{< /resuelto >}}

## 0.6 How to solve an energy problem

The PAU marking criteria value the reasoning as much as the result: explaining the situation, saying which law applies, following a clear strategy and interpreting the answer. These steps work for almost every problem of this kind in block A.

{{< margen nota "PAU marking criteria" >}}The diagram is usually worth 0.25 points. Each mistake in units, rounding or powers of ten loses 0.1 points.{{< /margen >}}
{{< margen error >}}Using the same normal force on every stretch. If the body goes from the plane onto the floor, \(N\) changes from \(m\,g\cos\alpha\) to <span class="nw">\(m\,g\),</span> and so does friction.{{< /margen >}}

1. **Diagram.** Sketch the situation with the start (A) and end (B) points and the free-body diagram on each stretch.
2. **Zero of potential energy.** Choose the level \(h = 0\) and write it down (usually the lowest point).
3. **Which forces do work?** If only conservative ones, \(E_m\) is conserved; if not, <span class="nw">\(W_{\text{nc}} = \Delta E_m\).</span>
4. **Equation.** Write \(E_{c,A} + E_{p,A} + W_{\text{nc}} = E_{c,B} + E_{p,B}\) and substitute each term with its sign. If there are several stretches (plane and floor), work out the friction on each one separately: the normal force changes.
5. **Result.** Solve, calculate with units and say whether the value is sensible.

### True-or-false questions

{{< margen pau >}}Questions P1 to P4 are of this kind.{{< /margen >}}

Part a) often asks you to reason whether a statement is true. What gets marks:

- Stating the law or theorem that settles the question (almost always \(W_{\text{total}} = \Delta E_c\) or <span class="nw">\(W_{\text{nc}} = \Delta E_m\)).</span>
- Applying it to the case. If the statement is false, **one counterexample** is enough; if it is true, you must justify it in general.
- Ending with an explicit conclusion: “The statement is false.”

{{< resuelto "0.7" "A reasoned question" >}}
Reason whether the following statement is true: “If a body moves at constant velocity, its mechanical energy does not change.”
<!-- resolucion -->
If the velocity is constant, <span class="nw">\(\Delta E_c = 0\),</span> but the potential energy can change. For example, a box lifted by a crane at constant velocity gains potential energy <span class="nw">(\(\Delta E_p = m\,g\,h > 0\))</span> while its kinetic energy stays the same, so <span class="nw">\(\Delta E_m = m\,g\,h > 0\).</span> That energy comes from the work done by the tension in the cable, a non-conservative force: <span class="nw">\(W_{\text{nc}} = \Delta E_m\).</span> **The statement is false.**
{{< /resuelto >}}

## How the PAU asks it {.pau}

Three of the 16 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Block A, part a)" >}}
Reason whether the following statements are true: *i)* for mechanical energy to be conserved, the resultant of all the forces acting on a body must be zero; *ii)* mechanical energy is conserved when only conservative forces act on a body.
<!-- solucion -->
*i)* False: it is enough that no non-conservative forces do work. In free fall the resultant is the weight and mechanical energy is conserved. *ii)* True: if only conservative forces act, \(W_{\text{nc}} = 0\) and <span class="nw">\(\Delta E_m = 0\).</span>
{{< /pau >}}

{{< pau n="7" ref="June 2026 · Main exam" apartado="Block A, part b) · compulsory" datos="g = 9.8\ \mathrm{m\,s^{-2}}" >}}
A 15 kg child slides from rest down a slide 2 m high inclined at 30° to the horizontal. The coefficient of kinetic friction is 0.25. *i)* Draw a diagram of the forces acting on the child and find the work done by friction. *ii)* Calculate the child’s kinetic energy at the bottom of the slide and the speed at which they arrive. Explain your reasoning.
<!-- solucion -->
*i)* The child travels \(d = h/\sin 30^\circ = 4\ \mathrm{m}\) with <span class="nw">\(N = m\,g\cos 30^\circ = 127\ \mathrm{N}\):</span> <span class="nw">\(W_r = -\mu\,N\,d = -127\ \mathrm{J}\).</span> *ii)* \(E_c = m\,g\,h + W_r = 167\ \mathrm{J}\) and <span class="nw">\(v = 4.71\ \mathrm{m\,s^{-1}}\).</span>
{{< /pau >}}

{{< pau n="15" ref="July 2022 · Main exam" apartado="Block A, question A1 b)" datos="g = 9.8\ \mathrm{m\,s^{-2}}" >}}
A 2 kg block moves up a plane inclined at 30° to the horizontal with an initial speed of 8 m s⁻¹ until it momentarily stops. The block then slides back down to its starting point. The coefficient of friction between the block and the plane is 0.2. Using energy considerations, find: *i)* the maximum height the block reaches and *ii)* the speed at which it returns to its starting point.
<!-- solucion -->
*i)* It travels \(d = 4.85\ \mathrm{m}\) up the plane: <span class="nw">\(h = 2.43\ \mathrm{m}\).</span> *ii)* Friction takes energy away again on the way down: <span class="nw">\(v = 5.57\ \mathrm{m\,s^{-1}}\),</span> less than the 8 m s⁻¹ it started with.
{{< /pau >}}

All 16 PAU questions, 15 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Forces**

\(P = m\,g\)&emsp;\(F_r = \mu\,N\)

Inclined plane: <span class="nw">\(P_x = m\,g\sin\alpha\),</span> \(N = m\,g\cos\alpha\)

Force at an angle \(\theta\) above the horizontal: \(N = m\,g - F\sin\theta\)

**Work**

\(W = F\,\Delta r\cos\theta\) (J)

\(W_N = 0\)&emsp;\(W_P = -\,m\,g\,\Delta h\)&emsp;\(W_r = -\,F_r\,d\)

Spring: \(W = -\,\Delta\!\left(\tfrac12 k x^2\right)\)

**Energy**

\(E_c = \tfrac12\,m\,v^2\)&emsp;\(E_p = m\,g\,h\)&emsp;\(E_{p,\text{el}} = \tfrac12\,k\,x^2\)

\(E_m = E_c + E_p\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">The three equations of the topic</p><p>\(W_{\text{total}} = \Delta E_c\)<br>\(W_{\text{cons}} = -\,\Delta E_p\)<br>\(W_{\text{nc}} = \Delta E_m\)</p></div>

If <span class="nw">\(W_{\text{nc}} = 0\):</span> \(E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}\)

With friction: <span class="nw">\(E_{m,B} = E_{m,A} - F_r\,d\);</span> the energy lost is dissipated as heat.

**Ideas that often come up**

- The normal force is not always <span class="nw">\(m\,g\).</span>
- Only changes in \(E_p\) have physical meaning.
- \(E_m\) is conserved even if the resultant force is not zero.
- A force perpendicular to the velocity does no work.
- A conservative force on a closed path: <span class="nw">\(W = 0\).</span>
{{< /resumen >}}
