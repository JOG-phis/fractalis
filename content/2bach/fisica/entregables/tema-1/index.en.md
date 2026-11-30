---
title: "Assignment for topic 1: Gravitational field"
description: "Two questions and two problems on the gravitational field to hand in: satellites in orbits of different radius, the field at the surface of another planet, a satellite moved to a higher orbit and the field of two masses. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on the gravitational field with personalised data, taken from the last four digits of the student's ID number."
date: 2026-11-30
weight: 10
clase: "entregables"
tema: 1
materia: ["fisica"]
agrupamiento: "individual"
tags: ["satellites", "escape velocity", "gravitational field"]
formato: "Assignment with personalised data"
paginas: 1
pdf: "entregable-campo-gravitatorio.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the topic. Every student solves the same exercises, but each with **their own data**: they come from the digits of their ID number, so the answers cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Two satellites of the same mass move in circular orbits around the same planet. The orbital radius of the second is {{< dato pre="n =" libro="2 + r" expr="2+mod(C,3)" >}} times that of the first{{< segun >}}, where \(r\) is the remainder when \(C\) is divided by 3{{< /segun >}}. Work out, with reasons, the ratio of their periods, of their orbital speeds and of their mechanical energies.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="g_0 = 9.8\ \mathrm{m/s^2}|v_{e,\text{Earth}} = 11.2\ \mathrm{km/s}" >}}
A planet has a mass {{< dato libro="(1 + A)" expr="1+A" >}} times that of the Earth and a radius {{< dato libro="1 + 0.5r" expr="1+0.5*mod(B,4)" >}} times the Earth's{{< segun >}}, where \(r\) is the remainder when \(B\) is divided by 4{{< /segun >}}. Calculate the gravitational field strength at its surface and the escape velocity from it.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="G = 6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}|M_E = 5.98\cdot 10^{24}\ \mathrm{kg}|R_E = 6370\ \mathrm{km}" >}}
A satellite of {{< dato pre="m =" libro="(500 + 100B)" expr="500+100*B" u="kg" >}} is in a circular orbit at a height {{< dato pre="h =" libro="(400 + 100A)" expr="400+100*A" u="km" >}} above the Earth's surface.

1. Calculate its orbital speed and its period.
2. Calculate its mechanical energy.
3. How much energy must it be given to move it to another circular orbit {{< dato libro="(1000 + 500C)" expr="1000+500*C" u="km" >}} higher?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="G = 6.67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}" >}}
A mass {{< dato pre="m_1 =" libro="(100 + 50A)" expr="100+50*A" u="kg" >}} is at the origin and another {{< dato pre="m_2 =" libro="(200 + 100B)" expr="200+100*B" u="kg" >}} at the point \((d, 0)\), with {{< dato pre="d =" libro="(2 + C)" expr="2+C" u="m" >}}.

1. Calculate the gravitational field vector at the midpoint of the segment joining them.
2. At what point is the field zero?
3. Calculate the work done by the field in taking a mass {{< dato pre="m_3 =" libro="(1 + D)" expr="1+D" u="kg" >}} from the midpoint to infinity. What work must an external agent do?
{{< /ent >}}
