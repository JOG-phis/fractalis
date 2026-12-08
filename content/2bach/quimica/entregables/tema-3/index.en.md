---
title: "Unit 3 assignment: Chemical bonding"
description: "Two questions and two problems on chemical bonding to hand in: Lewis structure, shape and polarity of a molecule, types of substances and their properties, the Born-Haber cycle and the enthalpy of reaction from bond energies. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on chemical bonding with personalised data, taken from the last four digits of the student's ID number."
date: 2026-12-02
weight: 30
clase: "entregables"
tema: 3
materia: ["quimica"]
agrupamiento: "individual"
tags: ["Lewis structure", "VSEPR", "Born-Haber cycle", "bond energy"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-enlace.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the unit. Every student solves the same exercises, but each with **their own data** and, in several exercises, their own substances: they come from the digits of their ID number, so the results cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}For the molecule that corresponds to your digit \(A\) (0: \(\ce{H2O}\); 1: \(\ce{NH3}\); 2: \(\ce{CH4}\); 3: \(\ce{BF3}\); 4: \(\ce{CO2}\); 5: \(\ce{BeCl2}\); 6: \(\ce{PCl3}\); 7: \(\ce{H2S}\); 8: \(\ce{CCl4}\); 9: \(\ce{HCN}\)):<!-- o -->For the molecule {{< segun expr="A" >}}<!-- o -->\(\ce{H2O}\)<!-- o -->\(\ce{NH3}\)<!-- o -->\(\ce{CH4}\)<!-- o -->\(\ce{BF3}\)<!-- o -->\(\ce{CO2}\)<!-- o -->\(\ce{BeCl2}\)<!-- o -->\(\ce{PCl3}\)<!-- o -->\(\ce{H2S}\)<!-- o -->\(\ce{CCl4}\)<!-- o -->\(\ce{HCN}\){{< /segun >}}:{{< /segun >}}

1. Write its Lewis structure.
2. Deduce its shape with valence shell electron pair repulsion theory.
3. Explain whether it is polar.
4. Give the hybridisation of the central atom.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Given the substances {{< segun >}}that correspond to the remainder \(r\) of dividing \(D\) by 5 (0: \(\ce{NaCl}\), \(\ce{H2O}\) and \(\ce{CH4}\); 1: \(\ce{KBr}\), \(\ce{HF}\) and \(\ce{F2}\); 2: \(\ce{SiO2}\), \(\ce{H2O}\) and \(\ce{CO2}\); 3: \(\ce{Cu}\), \(\ce{I2}\) and \(\ce{HCl}\); 4: \(\ce{MgO}\), \(\ce{NH3}\) and \(\ce{CH4}\))<!-- o -->{{< segun expr="mod(D,5)" >}}<!-- o -->\(\ce{NaCl}\), \(\ce{H2O}\) and \(\ce{CH4}\)<!-- o -->\(\ce{KBr}\), \(\ce{HF}\) and \(\ce{F2}\)<!-- o -->\(\ce{SiO2}\), \(\ce{H2O}\) and \(\ce{CO2}\)<!-- o -->\(\ce{Cu}\), \(\ce{I2}\) and \(\ce{HCl}\)<!-- o -->\(\ce{MgO}\), \(\ce{NH3}\) and \(\ce{CH4}\){{< /segun >}}{{< /segun >}}:

1. State the type of bond or force that has to be overcome to melt or boil them.
2. Put them in order of increasing melting point, with reasons.
3. Explain which conduct electricity and in which state.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="\text{Molar masses (g/mol): NaCl, }58.44|\text{KCl, }74.55|\text{NaF, }41.99|\text{KBr, }119.0|\text{LiF, }25.94" >}}
{{< segun >}}With the data of the compound that corresponds to the remainder \(r\) of dividing \(C\) by 5 (energies in kJ/mol; \(\Delta H\)(X(g)) is the energy to obtain one mole of gaseous halogen atoms from the halogen in its standard state):<!-- o -->For {{< segun expr="mod(C,5)" >}}<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaF}\)<!-- o -->\(\ce{KBr}\)<!-- o -->\(\ce{LiF}\){{< /segun >}} the following are known, in kJ/mol: enthalpy of formation, {{< dato expr="pick(mod(C,5),-411,-437,-574,-394,-616)" >}}; sublimation of the metal, {{< dato expr="pick(mod(C,5),107,89,107,89,159)" >}}; first ionisation energy of the metal, {{< dato expr="pick(mod(C,5),496,419,496,419,520)" >}}; energy to obtain one mole of gaseous halogen atoms from the halogen in its standard state, {{< dato expr="pick(mod(C,5),121,121,79,112,79)" >}}; electron affinity of the halogen, {{< dato expr="pick(mod(C,5),-349,-349,-328,-325,-328)" >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | 0 | 1 | 2 | 3 | 4 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| Compound | \(\ce{NaCl}\) | \(\ce{KCl}\) | \(\ce{NaF}\) | \(\ce{KBr}\) | \(\ce{LiF}\) |
| \(\Delta H_f^\circ\) | −411 | −437 | −574 | −394 | −616 |
| \(\Delta H_\text{sub}\)(M) | 107 | 89 | 107 | 89 | 159 |
| \(IE\)(M) | 496 | 419 | 496 | 419 | 520 |
| \(\Delta H\)(X(g)) | 121 | 121 | 79 | 112 | 79 |
| \(EA\)(X) | −349 | −349 | −328 | −325 | −328 |
| Compare with | \(\ce{KCl}\) | \(\ce{NaCl}\) | \(\ce{NaCl}\) | \(\ce{KCl}\) | \(\ce{NaF}\) |
{{< /segun >}}

1. Draw the Born-Haber cycle and calculate the lattice energy of the compound.
2. What energy is released when {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} of the compound are formed from its elements?
3. Explain whether its lattice energy is greater or smaller than that of {{< segun >}}the compound in the last row of the table<!-- o -->{{< segun expr="mod(C,5)" >}}<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaF}\){{< /segun >}}{{< /segun >}}.
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Bond energies (kJ/mol): H–H, }436|\text{Cl–Cl, }243|\text{Br–Br, }193|\text{F–F, }158|\text{H–Cl, }432|\text{H–Br, }366|\text{H–F, }567|\text{atomic masses: H} = 1|\text{Cl} = 35.5|\text{Br} = 79.9|\text{F} = 19" >}}
{{< segun >}}For the reaction of hydrogen with the halogen that corresponds to the remainder \(r\) of dividing \(B\) by 3 (0: chlorine; 1: bromine; 2: fluorine), all in the gaseous state:<!-- o -->For the reaction, in the gaseous state, {{< segun expr="mod(B,3)" >}}<!-- o -->\(\ce{H2 + Cl2 -> 2 HCl}\)<!-- o -->\(\ce{H2 + Br2 -> 2 HBr}\)<!-- o -->\(\ce{H2 + F2 -> 2 HF}\){{< /segun >}}:{{< /segun >}}

1. Calculate the enthalpy of reaction from the bond energies.
2. What energy is released when {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} of the hydrogen halide are formed?
3. Explain which of the H–F, H–Cl and H–Br bonds is the most polar and which is the longest.
{{< /ent >}}
