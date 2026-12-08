---
title: "Unit 2 assignment: The periodic table"
description: "Two questions and two problems on the periodic table to hand in: configuration and periodic properties of two elements, radii of isoelectronic species, the ionisation energy of an alkali metal and identifying an element from its ionisation energies. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on the periodic table with personalised data, taken from the last four digits of the student's ID number."
date: 2026-12-02
weight: 20
clase: "entregables"
tema: 2
materia: ["quimica"]
agrupamiento: "individual"
tags: ["periodic properties", "ionisation energy", "atomic radius", "electron configuration"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-sistema-periodico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the unit. Every student solves the same exercises, but each with **their own data** and, in several exercises, their own substances: they come from the digits of their ID number, so the results cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}Given the two elements that correspond to your digit \(C\):<!-- o -->Given the elements with atomic numbers {{< segun expr="C" >}}<!-- o -->11 and 17<!-- o -->3 and 19<!-- o -->12 and 16<!-- o -->9 and 17<!-- o -->19 and 35<!-- o -->7 and 15<!-- o -->20 and 8<!-- o -->13 and 9<!-- o -->4 and 12<!-- o -->37 and 53{{< /segun >}}:{{< /segun >}}

{{< segun bloque="true" >}}
| Digit | \(Z\) of the two elements |
| :-- | :-: |
| 0 | 11 and 17 |
| 1 | 3 and 19 |
| 2 | 12 and 16 |
| 3 | 9 and 17 |
| 4 | 19 and 35 |
| 5 | 7 and 15 |
| 6 | 20 and 8 |
| 7 | 13 and 9 |
| 8 | 4 and 12 |
| 9 | 37 and 53 |
{{< /segun >}}

1. Write their electron configurations and identify them, giving their group and period.
2. Explain which has the larger atomic radius.
3. Explain which has the higher ionisation energy and which is more electronegative.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
{{< segun >}}Consider the species that correspond to the remainder \(r\) of dividing \(D\) by 5:<!-- o -->Consider the species {{< segun expr="mod(D,5)" >}}<!-- o -->\(\ce{F-}\), \(\ce{Mg^{2+}}\), \(\ce{O^{2-}}\), \(\ce{Na+}\)<!-- o -->\(\ce{O^{2-}}\), \(\ce{Na+}\), \(\ce{N^{3-}}\), \(\ce{F-}\)<!-- o -->\(\ce{K+}\), \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{Cl-}\)<!-- o -->\(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{P^{3-}}\), \(\ce{K+}\)<!-- o -->\(\ce{Na+}\), \(\ce{Al^{3+}}\), \(\ce{F-}\), \(\ce{Mg^{2+}}\){{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | Species |
| :-- | :-: |
| 0 | \(\ce{F-}\), \(\ce{Mg^{2+}}\), \(\ce{O^{2-}}\), \(\ce{Na+}\) |
| 1 | \(\ce{O^{2-}}\), \(\ce{Na+}\), \(\ce{N^{3-}}\), \(\ce{F-}\) |
| 2 | \(\ce{K+}\), \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{Cl-}\) |
| 3 | \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{P^{3-}}\), \(\ce{K+}\) |
| 4 | \(\ce{Na+}\), \(\ce{Al^{3+}}\), \(\ce{F-}\), \(\ce{Mg^{2+}}\) |
{{< /segun >}}

1. How many electrons does each have? Write its electron configuration.
2. Put them in order of increasing radius and explain the order.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="N_A = 6.022\cdot 10^{23}\ \mathrm{mol^{-1}}|h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|1\ \mathrm{eV} = 1.6\cdot 10^{-19}\ \mathrm{J}|\text{atomic masses: Li} = 6.94|\text{Na} = 22.99|\text{K} = 39.10|\text{Rb} = 85.47|\text{Cs} = 132.91" >}}
The first ionisation energy of {{< segun >}}the alkali metal that corresponds to the remainder \(r\) of dividing \(B\) by 5 (0: Li, 520; 1: Na, 496; 2: K, 419; 3: Rb, 403; 4: Cs, 376; in kJ/mol)<!-- o -->{{< segun expr="mod(B,5)" >}}<!-- o -->lithium<!-- o -->sodium<!-- o -->potassium<!-- o -->rubidium<!-- o -->caesium{{< /segun >}} is {{< dato expr="pick(mod(B,5),520,496,419,403,376)" u="kJ/mol" >}}{{< /segun >}}.

1. What energy is needed to ionise {{< dato libro="(1 + A)" expr="1+A" u="g" >}} of gaseous atoms of that metal?
2. What energy is needed to ionise a single atom? Give it in J and in eV.
3. Calculate the maximum wavelength of radiation able to ionise the atom. In which region of the spectrum is it?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Atomic masses: Na} = 22.99|\text{Mg} = 24.31|\text{Al} = 26.98" >}}
{{< segun >}}The first four ionisation energies of an element X in the third period, in kJ/mol, depend on the remainder \(r\) of dividing \(D\) by 3:<!-- o -->The first four ionisation energies of an element X in the third period are, in kJ/mol: {{< segun expr="mod(D,3)" >}}<!-- o -->496, 4562, 6910, 9543<!-- o -->738, 1451, 7733, 10543<!-- o -->578, 1817, 2745, 11577{{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | IE\(_1\) | IE\(_2\) | IE\(_3\) | IE\(_4\) |
| :-- | :-: | :-: | :-: | :-: |
| 0 | 496 | 4562 | 6910 | 9543 |
| 1 | 738 | 1451 | 7733 | 10543 |
| 2 | 578 | 1817 | 2745 | 11577 |
{{< /segun >}}

1. Explain which group X belongs to and identify it.
2. Write the most stable ion of X and its electron configuration.
3. What energy is needed to obtain that ion, in the gaseous state, from {{< dato libro="(1 + B)" expr="1+B" u="g" >}} of gaseous atoms of X?
{{< /ent >}}
