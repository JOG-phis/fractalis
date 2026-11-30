---
title: "Assignment for topic 3: Magnetic field"
description: "Two questions and two problems on the magnetic field to hand in: the Lorentz force, the force between two currents, an accelerated proton entering a magnetic field and the field of two wires. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on the magnetic field with personalised data, taken from the last four digits of the student's ID number."
date: 2026-11-30
weight: 30
clase: "entregables"
tema: 3
materia: ["fisica"]
agrupamiento: "individual"
tags: ["Lorentz force", "force between currents", "magnetic field"]
formato: "Assignment with personalised data"
paginas: 1
pdf: "entregable-campo-magnetico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the topic. Every student solves the same exercises, but each with **their own data**: they come from the digits of their ID number, so the answers cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" datos="e = 1.6\cdot 10^{-19}\ \mathrm{C}" >}}
{{< segun expr="mod(C,2)" >}}A proton (if your digit \(C\) is even) or an electron (if it is odd)<!-- o -->A proton<!-- o -->An electron{{< /segun >}} enters with velocity {{< dato pre="\vec v =" libro="(1 + A)" expr="1+A" post="\cdot 10^5\,\vec\imath\ \mathrm{m/s}" >}} a magnetic field {{< dato pre="\vec B =" libro="(0.1 + 0.1B)" expr="0.1+0.1*B" post="\vec k\ \mathrm{T}" >}}.

1. Calculate the magnetic force on the particle (as a vector).
2. Does the magnitude of its velocity change? Explain your answer.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}" >}}
Two long, straight, parallel conductors {{< dato pre="d =" libro="(2 + C)" expr="2+C" u="cm" >}} apart carry currents {{< dato pre="I_1 =" libro="(1 + A)" expr="1+A" u="A" >}} and {{< dato pre="I_2 =" libro="(1 + B)" expr="1+B" u="A" >}} {{< segun expr="mod(D,2)" >}}in the same direction if your digit \(D\) is even, or in opposite directions if it is odd<!-- o -->in the same direction<!-- o -->in opposite directions{{< /segun >}}.

1. Calculate the force per unit length between them. Do they attract or repel?
2. Calculate the magnetic field at the midpoint between the two conductors.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="e = 1.6\cdot 10^{-19}\ \mathrm{C}|m_p = 1.67\cdot 10^{-27}\ \mathrm{kg}" >}}
A proton, initially at rest, is accelerated through a potential difference {{< dato pre="\Delta V =" libro="(500 + 100A)" expr="500+100*A" u="V" >}} and enters a uniform magnetic field of {{< dato pre="B =" libro="(0.10 + 0.05B)" expr="0.10+0.05*B" u="T" >}} at right angles.

1. Calculate the speed at which it enters the field.
2. Calculate the radius of its path and the period of the motion.
3. What electric field, perpendicular to \(\vec B\) and to \(\vec v\), would have to be added for the proton to go undeflected?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}" >}}
Two long wires, perpendicular to the page, carry currents coming **out of** the page: {{< dato pre="I_1 =" libro="(2 + A)" expr="2+A" u="A" >}} through the origin and {{< dato pre="I_2 =" libro="(2 + B)" expr="2+B" u="A" >}} through the point \((d, 0)\), with {{< dato pre="d =" libro="(10 + 2C)" expr="10+2*C" u="cm" >}}.

1. At what point on the \(x\)-axis is the magnetic field zero?
2. Calculate the magnetic field (as a vector) at the point \(P\) on the \(x\)-axis {{< dato libro="(5 + D)" expr="5+D" u="cm" >}} to the right of wire 2.
3. A third parallel wire passes through \(P\), carrying a current {{< dato pre="I_3 =" libro="(1 + D)" expr="1+D" u="A" >}} **into** the page. Calculate the force per unit length on it (as a vector).
{{< /ent >}}
