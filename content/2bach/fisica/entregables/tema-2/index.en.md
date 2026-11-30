---
title: "Assignment for topic 2: Electric field"
description: "Two questions and two problems on the electric field to hand in: the point of zero field between two charges, an electron in a uniform field, the field and potential of two charges and a sphere launched at a fixed charge. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on the electric field with personalised data, taken from the last four digits of the student's ID number."
date: 2026-11-30
weight: 20
clase: "entregables"
tema: 2
materia: ["fisica"]
agrupamiento: "individual"
tags: ["Coulomb's law", "electric potential", "electric field"]
formato: "Assignment with personalised data"
paginas: 1
pdf: "entregable-campo-electrico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the topic. Every student solves the same exercises, but each with **their own data**: they come from the digits of their ID number, so the answers cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Two positive point charges, \(q\) and \(n\,q\), are a distance {{< dato pre="d =" libro="(10 + 2D)" expr="10+2*D" u="cm" >}} apart, with {{< dato pre="n =" libro="2 + r" expr="2+mod(C,4)" >}}{{< segun >}}, where \(r\) is the remainder when \(C\) is divided by 4{{< /segun >}}. Is there any point on the line joining them where the electric field is zero? And the potential? Explain your answer and, if such a point exists, calculate its position.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="e = 1.6\cdot 10^{-19}\ \mathrm{C}|m_e = 9.1\cdot 10^{-31}\ \mathrm{kg}" >}}
An electron is released from rest in a uniform electric field of strength {{< dato pre="E =" libro="(100 + 50A)" expr="100+50*A" u="N/C" >}}.

1. In which direction does it move relative to the field? Does it move towards higher or lower potentials?
2. Calculate its speed after travelling {{< dato libro="(1 + B)" expr="1+B" u="cm" >}}, reasoning with energy.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}" >}}
A charge {{< dato pre="q_1 =" libro="+(1 + A)" expr="1+A" signo="+" u="µC" >}} is at the origin and another {{< dato pre="q_2 =" libro="-(1 + B)" expr="1+B" signo="−" u="µC" >}} at the point \((a, 0)\) m.

{{< segun bloque="true" >}}
The values of \(a\) and \(b\) depend on your digit \(C\):

| \(C\) | 0 or 1 | 2 or 3 | 4 or 5 | 6 or 7 | 8 or 9 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| \(a\) (m) | 3 | 4 | 6 | 8 | 5 |
| \(b\) (m) | 4 | 3 | 8 | 6 | 12 |
<!-- o -->
In your case, {{< dato pre="a =" expr="pick(floor(C/2),3,4,6,8,5)" u="m" >}} and {{< dato pre="b =" expr="pick(floor(C/2),4,3,8,6,12)" u="m" >}}.
{{< /segun >}}

1. Calculate the electric field vector at the point \(P(0, b)\) and its magnitude.
2. Calculate the potential at \(P\) and at the midpoint \(M(a/2, 0)\) of the segment joining the charges.
3. A charge {{< dato pre="q_3 =" libro="-(1 + r)" expr="1+mod(D,5)" signo="−" u="nC" >}}{{< segun >}}, where \(r\) is the remainder when \(D\) is divided by 5,{{< /segun >}} is taken from \(P\) to \(M\). Calculate the work done by the field. Is the displacement spontaneous?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}" >}}
A charge {{< dato pre="Q =" libro="+(2 + A)" expr="2+A" signo="+" u="µC" >}} is held fixed. From a distance {{< dato pre="r_0 =" libro="(20 + 5D)" expr="20+5*D" u="cm" >}}, a small sphere of mass {{< dato pre="m =" libro="(1 + B)" expr="1+B" u="g" >}} and charge {{< dato pre="q =" libro="+(1 + C)" expr="1+C" signo="+" u="nC" >}} is launched towards it at 0.5 m/s. Consider only the electric interaction.

1. Calculate the potential energy and the mechanical energy of the sphere at the moment it is launched.
2. What is the closest it gets to \(Q\)?
3. The sphere slows down, turns round and moves away. How fast is it moving when it is very far from \(Q\)?
{{< /ent >}}
