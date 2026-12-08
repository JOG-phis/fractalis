---
title: "Unit 1 assignment: Atomic structure"
description: "Two questions and two problems on atomic structure to hand in: electron configuration and quantum numbers of an element, sets of quantum numbers, a transition in the hydrogen atom and the photons of a laser pointer. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on atomic structure with personalised data, taken from the last four digits of the student's ID number."
date: 2026-12-02
weight: 10
clase: "entregables"
tema: 1
materia: ["quimica"]
agrupamiento: "individual"
tags: ["electron configuration", "quantum numbers", "hydrogen spectrum", "photons"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-estructura-atomica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the unit. Every student solves the same exercises, but each with **their own data** and, in several exercises, their own substances: they come from the digits of their ID number, so the results cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}For the element whose atomic number \(Z\) depends on your digit \(D\):<!-- o -->For the element with atomic number \(Z =\) {{< dato expr="pick(D,7,8,9,11,12,13,15,16,17,19)" >}}:{{< /segun >}}

{{< segun bloque="true" >}}
| Digit \(D\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| \(Z\) | 7 | 8 | 9 | 11 | 12 | 13 | 15 | 16 | 17 | 19 |
{{< /segun >}}

1. Write its electron configuration and identify the element, its group and its period.
2. Give the possible quantum numbers of its differentiating electron.
3. Write the most stable ion it forms and its electron configuration.
4. How many unpaired electrons does the atom have in its ground state?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Explain whether the following sets of quantum numbers \((n, l, m, s)\) are possible and, if so, give the orbital the electron is in{{< segun >}}. The sets depend on your digits \(A\) and \(B\):<!-- o -->: {{< segun expr="A" >}}<!-- o -->\((2, 1, 0, +\tfrac12)\)<!-- o -->\((3, 3, 1, -\tfrac12)\)<!-- o -->\((1, 0, 0, +\tfrac12)\)<!-- o -->\((4, 2, -3, +\tfrac12)\)<!-- o -->\((3, 2, -2, -\tfrac12)\)<!-- o -->\((2, 0, 1, +\tfrac12)\)<!-- o -->\((4, 0, 0, -\tfrac12)\)<!-- o -->\((3, 1, 1, 0)\)<!-- o -->\((5, 3, -2, +\tfrac12)\)<!-- o -->\((0, 0, 0, +\tfrac12)\){{< /segun >}} and {{< segun expr="B" >}}<!-- o -->\((3, 0, 0, -\tfrac12)\)<!-- o -->\((2, 2, 0, +\tfrac12)\)<!-- o -->\((4, 3, 3, +\tfrac12)\)<!-- o -->\((3, 1, -2, +\tfrac12)\)<!-- o -->\((4, 1, -1, -\tfrac12)\)<!-- o -->\((1, 1, 0, +\tfrac12)\)<!-- o -->\((5, 2, 2, +\tfrac12)\)<!-- o -->\((2, 1, -1, 1)\)<!-- o -->\((6, 0, 0, +\tfrac12)\)<!-- o -->\((3, -1, 0, +\tfrac12)\){{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| Digit | Set 1 (by \(A\)) | Set 2 (by \(B\)) |
| :-- | :-: | :-: |
| 0 | \((2, 1, 0, +\tfrac12)\) | \((3, 0, 0, -\tfrac12)\) |
| 1 | \((3, 3, 1, -\tfrac12)\) | \((2, 2, 0, +\tfrac12)\) |
| 2 | \((1, 0, 0, +\tfrac12)\) | \((4, 3, 3, +\tfrac12)\) |
| 3 | \((4, 2, -3, +\tfrac12)\) | \((3, 1, -2, +\tfrac12)\) |
| 4 | \((3, 2, -2, -\tfrac12)\) | \((4, 1, -1, -\tfrac12)\) |
| 5 | \((2, 0, 1, +\tfrac12)\) | \((1, 1, 0, +\tfrac12)\) |
| 6 | \((4, 0, 0, -\tfrac12)\) | \((5, 2, 2, +\tfrac12)\) |
| 7 | \((3, 1, 1, 0)\) | \((2, 1, -1, 1)\) |
| 8 | \((5, 3, -2, +\tfrac12)\) | \((6, 0, 0, +\tfrac12)\) |
| 9 | \((0, 0, 0, +\tfrac12)\) | \((3, -1, 0, +\tfrac12)\) |
{{< /segun >}}
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="E_n = -2.18\cdot 10^{-18}\ \mathrm{J}/n^2|h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|N_A = 6.022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
The electron of a hydrogen atom falls from level {{< dato pre="n =" libro="n_f + 1 + s" expr="mod(C,2)+2+mod(B,4)" >}} to level {{< dato pre="n =" libro="1 + r" expr="1+mod(C,2)" >}}{{< segun >}}, where \(r\) is the remainder of dividing \(C\) by 2 and \(s\), that of dividing \(B\) by 4{{< /segun >}}.

1. Calculate the energy of the photon emitted.
2. Calculate its wavelength and its frequency. In which region of the spectrum is it?
3. What energy would be needed to ionise one mole of hydrogen atoms whose electron is in the initial level?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|N_A = 6.022\cdot 10^{23}\ \mathrm{mol^{-1}}|m_e = 9.11\cdot 10^{-31}\ \mathrm{kg}|1\ \mathrm{eV} = 1.6\cdot 10^{-19}\ \mathrm{J}" >}}
A laser pointer emits light of {{< dato libro="(400 + 30A)" expr="400+30*A" u="nm" >}} with a power of {{< dato libro="(1 + B)" expr="1+B" u="mW" >}}.

1. Calculate the energy of one photon, in J and in eV, and that of one mole of photons.
2. How many photons does the laser emit each second?
3. Calculate the De Broglie wavelength of an electron moving at {{< dato libro="(1 + C)" expr="1+C" post="\cdot 10^6\ \mathrm{m/s}" f="1e6" >}}.
{{< /ent >}}
