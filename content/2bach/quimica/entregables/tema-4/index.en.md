---
title: "Unit 4 assignment: Chemical thermodynamics"
description: "Two questions and two problems on chemical thermodynamics to hand in: spontaneity from ΔH and ΔS, heat of combustion at constant pressure and constant volume, enthalpy of combustion from enthalpies of formation and the hydrogenation of ethene. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on chemical thermodynamics with personalised data, taken from the last four digits of the student's ID number."
date: 2026-12-02
weight: 40
clase: "entregables"
tema: 4
materia: ["quimica"]
agrupamiento: "individual"
tags: ["enthalpy", "entropy", "Gibbs energy", "Hess's law"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-termodinamica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the unit. Every student solves the same exercises, but each with **their own data** and, in several exercises, their own substances: they come from the digits of their ID number, so the results cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
For a reaction, \(\Delta H^\circ =\) {{< segun >}}\(\pm(20 + 10A)\ \mathrm{kJ}\)<!-- o -->{{< dato expr="pick(mod(D,4),-1,-1,1,1)*(20+10*A)" u="kJ" >}}{{< /segun >}} and \(\Delta S^\circ =\) {{< segun >}}\(\pm(50 + 10C)\ \mathrm{J\,K^{-1}}\)<!-- o -->{{< dato expr="pick(mod(D,4),1,-1,1,-1)*(50+10*C)" u="J/K" >}}{{< /segun >}}{{< segun >}}, with the signs that correspond to the remainder \(r\) of dividing \(D\) by 4 (0: \(\Delta H < 0\), \(\Delta S > 0\); 1: both negative; 2: both positive; 3: \(\Delta H > 0\), \(\Delta S < 0\)){{< /segun >}} are known. Assuming they do not change with temperature:

1. Explain whether the reaction is spontaneous at 25 °C.
2. At what temperatures is it spontaneous?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="R = 8.31\ \mathrm{J\,mol^{-1}\,K^{-1}}" >}}
The enthalpy of combustion of {{< segun >}}the fuel that corresponds to the remainder \(r\) of dividing \(B\) by 4 (0: methane, \(-890.3\ \mathrm{kJ\,mol^{-1}}\); 1: liquid ethanol, \(-1366.7\ \mathrm{kJ\,mol^{-1}}\); 2: propane, \(-2219.9\ \mathrm{kJ\,mol^{-1}}\); 3: butane, \(-2877.4\ \mathrm{kJ\,mol^{-1}}\))<!-- o -->{{< segun expr="mod(B,4)" >}}<!-- o -->methane<!-- o -->liquid ethanol<!-- o -->propane<!-- o -->butane{{< /segun >}} is {{< dato expr="pick(mod(B,4),-890.3,-1366.7,-2219.9,-2877.4)" u="kJ/mol" >}}{{< /segun >}} at 25 °C, with the water in the liquid state.

1. Write the balanced combustion reaction.
2. Calculate the heat of combustion at constant volume.
3. Explain which of the two heats is greater in absolute value.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="\Delta H_f^\circ\ \text{(kJ/mol): }\ce{CO2(g)}, -393.5|\ce{H2O(l)}, -285.8|\ce{CH4(g)}, -74.8|\ce{C2H5OH(l)}, -277.7|\ce{C3H8(g)}, -103.8|\ce{C4H10(g)}, -125.6|R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|\text{atomic masses: C} = 12|\text{H} = 1|\text{O} = 16" >}}
{{< segun >}}For the fuel that corresponds to the remainder \(r\) of dividing \(C\) by 4 (0: methane; 1: ethanol; 2: propane; 3: butane):<!-- o -->For the combustion of {{< segun expr="mod(C,4)" >}}<!-- o -->methane<!-- o -->ethanol<!-- o -->propane<!-- o -->butane{{< /segun >}}:{{< /segun >}}

1. Calculate the standard enthalpy of combustion from the enthalpies of formation.
2. What heat is released when {{< dato libro="(100 + 50A)" expr="100+50*A" u="g" >}} of the fuel are burnt?
3. What volume of \(\ce{CO2}\), measured at 25 °C and 1 atm, is produced in that combustion?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Bond energies (kJ/mol): C=C, }614|\text{C–C, }347|\text{C–H, }413|\text{H–H, }436|R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|\text{atomic masses: C} = 12|\text{H} = 1" >}}
For the hydrogenation of ethene, \(\ce{CH2=CH2(g) + H2(g) -> CH3-CH3(g)}\), it is known that {{< dato pre="\Delta S^\circ =" libro="-(115 + 2D)" expr="-(115+2*D)" u="J/K" >}}.

1. Calculate the enthalpy of reaction from the bond energies.
2. What heat is released when {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} of ethene are hydrogenated? What volume of \(\ce{H2}\), measured at 25 °C and 1 atm, is used up?
3. Above what temperature does it stop being spontaneous?
{{< /ent >}}
