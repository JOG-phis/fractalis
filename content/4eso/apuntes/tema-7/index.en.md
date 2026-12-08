---
title: "Topic 7: Dynamics"
description: "Topic summary: force as a vector, resultant force and resolving forces, Newton's laws, weight, normal force, friction and tension, the inclined plane, the Atwood machine and the law of universal gravitation."
summary: "Forces and resultants, Newton's laws, everyday forces, the inclined plane, the Atwood machine and universal gravitation."
date: 2026-12-02
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-dinamica.pdf"
tags: ["forces", "newton's laws", "friction", "inclined plane", "gravitation"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Forces

**Dynamics** studies motion and its causes: forces.

{{< caja idea "Force:" >}}
anything that can change an object's state of rest or motion, or deform it. It can act by **contact** or **at a distance**. It is measured in **newtons** (N).
{{< /caja >}}

Force is a **vector quantity**: a number alone is not enough to describe it.

{{< figura src="vector-en.svg" alt="Elements of a vector: point of application, magnitude (its length), direction (the line it lies on) and sense (where the arrow points)" ancho="420" >}}

## 2. The resultant force

If several forces act on an object, they can be replaced by a single one, the **resultant** <span class="nw">\(\vec{F}_R\),</span> which has the same effect.

{{< figura src="mismo-sentido-en.svg|opuestos-en.svg" alt="Two forces of 3 N and 5 N in the same sense: resultant of 8 N|Two forces of 3 N and 6 N in opposite senses: resultant of 3 N in the sense of the larger one" ancho="270|270" rotulos="Same sense: \({F_R = F_1 + F_2}\)|Opposite senses: \({F_R = \lvert F_1 - F_2 \rvert}\)" >}}

{{< figura src="perpendiculares.svg|descomposicion.svg" alt="Two perpendicular forces: the resultant is the diagonal of the rectangle they form|Resolving a force F at an angle α to the X axis into its components Fx and Fy" ancho="180|210" rotulos="Perpendicular: \({F_R = \sqrt{F_1^2 + F_2^2}}\)|Components: \({F_x = F \cos\alpha}\), \({F_y = F \sin\alpha}\)" >}}

{{< caja nota "Oblique forces:" >}}
resolve each force into its \(x\) and \(y\) components, add up the components on each axis and, finally, use Pythagoras.
{{< /caja >}}

## 3. Newton's laws

{{< caja idea "First law (law of inertia):" >}}
if the resultant force is **zero**, an object at rest stays at rest and a moving object keeps moving with URM (uniform rectilinear motion): <span class="nw">\(\Sigma\vec{F} = 0\).</span>
{{< /caja >}}

{{< caja idea "Second law (fundamental law):" >}}
the resultant force produces an **acceleration** in the same direction and sense. The mass is the constant of proportionality:
{{< /caja >}}

{{< formula >}}\vec{F}_R = m \cdot \vec{a}{{< /formula >}}

{{< figura src="segunda-ley.svg" alt="A resultant force FR on an object of mass m gives it an acceleration a in the same direction and sense" ancho="240" >}}

{{< caja idea "Third law (action and reaction):" >}}
if object A exerts a force on B, B exerts a force on A that is equal in magnitude and direction and opposite in sense: <span class="nw">\(\vec{F}_{AB} = -\vec{F}_{BA}\).</span>
{{< /caja >}}

{{< figura src="accion-reaccion-en.svg" alt="Two bodies on ice: A pushes B with the action force F_AB and B pushes A with the reaction F_BA, equal and opposite" ancho="400" >}}

{{< caja cuidado "Careful! A very common mistake." >}}
action and reaction **do not cancel out**, because they act on **different objects**.
{{< /caja >}}

## 4. Everyday forces

In English the weight is written \(W\) (the Spanish PDF uses <span class="nw">\(P\),</span> for *peso*).

| Force | Direction and sense | Calculation |
| :--- | :--- | :--- |
| **Weight** \(\vec{W}\) | Vertical, towards the centre of the planet. | \({W = m \cdot g}\) |
| **Normal force** \(\vec{N}\) | Perpendicular to the supporting surface, away from it. | On a horizontal surface, \({N = W}\) |
| **Friction** \(\vec{F}_r\) | Along the contact surface; it always **opposes** the motion. | \({F_r = \mu \cdot N}\) |
| **Tension** \(\vec{T}\) | Along the rope, pulling on the object. | With the second law |

{{< caja cuidado "Mass ≠ weight." >}}
**mass** is the amount of matter (kg) and does not change; **weight** is a force (N) and depends on the planet. On Earth, \(g \approx 9.8\) m/s²; a 10 kg object weighs 98 N.
{{< /caja >}}

{{< figura src="normal-en.svg|rozamiento-en.svg|tension-en.svg" alt="An object resting on a table: the weight W downwards and the normal force N upwards|An object pulled by an applied force F: friction Fr points opposite to the motion|An object hanging from a rope: the tension T upwards and the weight W downwards" ancho="160|300|120" rotulos="**Normal force**|**Friction**|**Tension**" >}}

The **coefficient of friction** \(\mu\) has no units and depends on the two surfaces in contact.

## 5. The inclined plane

Take tilted axes: \(X\) parallel to the slope and \(Y\) perpendicular to it. The weight is resolved into:

{{< figtexto lado="derecha" src="plano-rozamiento-en.svg" alt="An object on a plane inclined at angle α: the weight W is resolved into Wx, parallel to the slope, and Wy, perpendicular; the normal force N balances Wy and friction Fr opposes the motion" ancho="250" >}}
\(W_x = m \cdot g \cdot \sin\alpha\) (pulls the object down the slope)

\(W_y = m \cdot g \cdot \cos\alpha = N\)

**Without friction:** \(a = g \cdot \sin\alpha\)

**With friction:** <span class="nw">\(F_r = \mu \cdot m \cdot g \cdot \cos\alpha\),</span> and if the object slides down:
{{< /figtexto >}}

{{< formula >}}a = g \cdot (\sin\alpha - \mu \cdot \cos\alpha){{< /formula >}}

{{< caja nota "Key conclusion:" >}}
the acceleration **does not depend on the mass** of the object.
{{< /caja >}}

## 6. The Atwood machine

Two masses hanging from the ends of a rope that passes over a pulley.

{{< figtexto src="atwood-en.svg" alt="Atwood machine: two masses m1 and m2 hang on either side of a pulley; each one has its weight downwards and the tension T upwards; the positive sense is the direction of motion" ancho="150" >}}
1. Take the sense in which the system moves as **positive**. Both masses have the same \(a\) and the rope has the same <span class="nw">\(T\).</span>
2. Apply the second law to each object: <span class="nw">\(T - W_1 = m_1 \cdot a\);</span> <span class="nw">\(W_2 - T = m_2 \cdot a\).</span>
3. **Add** the two equations: <span class="nw">\(W_2 - W_1 = (m_1 + m_2) \cdot a\).</span>
4. Substitute \(a\) into one of them to find <span class="nw">\(T\).</span>
{{< /figtexto >}}

## 7. The law of universal gravitation

{{< caja idea "Law of universal gravitation (Newton):" >}}
any two objects attract each other with a force proportional to the product of their masses and inversely proportional to the square of the distance between their centres.
{{< /caja >}}

{{< formula >}}F = G \cdot \frac{m_1 \cdot m_2}{d^2}{{< /formula >}}

with \(G = 6.67 \cdot 10^{-11}\) N·m²/kg².

{{< figura src="gravitacion-en.png" alt="Two spheres of masses m1 and m2 a distance d apart between their centres; each one attracts the other with an equal and opposite force" ancho="420" >}}

Between two people of 60 and 70 kg who are 2 m apart, the force is only \(7.0 \cdot 10^{-8}\) N: that is why we do not notice it. If we set the weight equal to this law, the **gravity of a planet** is:

{{< formula >}}g = G \cdot \frac{M}{R^2}{{< /formula >}}

It does not depend on the mass of the falling object, only on the mass \(M\) and radius \(R\) of the planet.
