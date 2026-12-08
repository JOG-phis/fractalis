---
title: "Unit 5 assignment: Chemical kinetics"
description: "Two questions and two problems on chemical kinetics to hand in: orders of reaction and units of the rate constant, activation energy and catalysts, the initial rates method and the average rate of decomposition of N₂O₅. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on chemical kinetics with personalised data, taken from the last four digits of the student's ID number."
date: 2026-12-02
weight: 50
clase: "entregables"
tema: 5
materia: ["quimica"]
agrupamiento: "individual"
tags: ["reaction rate", "rate equation", "activation energy", "catalysts"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-cinetica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the unit. Every student solves the same exercises, but each with **their own data**: they come from the digits of their ID number, so the results cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
For the reaction \(\ce{X + 2 Y -> Z}\), the rate equation is {{< segun expr="3*mod(A,2)+mod(B,3)" >}}\(v = k\,[\ce{X}]^{1 + r}\,[\ce{Y}]^{s}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{0}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{1}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{2}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{0}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{1}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{2}\){{< /segun >}}{{< segun >}}, where \(r\) is the remainder of dividing \(A\) by 2 and \(s\), that of dividing \(B\) by 3{{< /segun >}}.

1. Give the order with respect to each reactant and the overall order.
2. What are the units of the rate constant?
3. How does the rate change if the concentration of X is doubled and that of Y is tripled?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
A reaction has an activation energy of {{< dato libro="(50 + 10C)" expr="50+10*C" u="kJ/mol" >}} and its enthalpy change is \(\Delta H =\) {{< segun >}}\(\pm(20 + 5D)\ \mathrm{kJ\,mol^{-1}}\)<!-- o -->{{< dato expr="(1-2*mod(B,2))*(20+5*D)" u="kJ/mol" >}}{{< /segun >}}{{< segun >}}, negative if your digit \(B\) is odd and positive if it is even{{< /segun >}}.

1. Explain whether it is exothermic or endothermic and draw its energy diagram.
2. Calculate the activation energy of the reverse reaction.
3. How would a catalyst affect the activation energy, the enthalpy change and the rate?
{{< /ent >}}

{{< ent tipo="problema" n="1" >}}
For the reaction \(\ce{X + Y ->}\) products, the initial rates in the table have been measured{{< segun >}}; use the column that corresponds to the remainder \(r\) of dividing \(C\) by 4 (\(v_0\) in mol/(L·s)):<!-- o -->:{{< /segun >}}

{{< segun expr="mod(C,4)" bloque="true" >}}
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(r = 0\) | \(r = 1\) | \(r = 2\) | \(r = 3\) |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | \(0.10\) | \(0.10\) | \(2.0\cdot 10^{-4}\) | \(5.0\cdot 10^{-4}\) | \(3.0\cdot 10^{-3}\) | \(8.0\cdot 10^{-3}\) |
| 2 | \(0.20\) | \(0.10\) | \(4.0\cdot 10^{-4}\) | \(2.0\cdot 10^{-3}\) | \(6.0\cdot 10^{-3}\) | \(3.2\cdot 10^{-2}\) |
| 3 | \(0.10\) | \(0.20\) | \(4.0\cdot 10^{-4}\) | \(1.0\cdot 10^{-3}\) | \(1.2\cdot 10^{-2}\) | \(8.0\cdot 10^{-3}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0.10\) | \(0.10\) | \(2.0\cdot 10^{-4}\) |
| 2 | \(0.20\) | \(0.10\) | \(4.0\cdot 10^{-4}\) |
| 3 | \(0.10\) | \(0.20\) | \(4.0\cdot 10^{-4}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0.10\) | \(0.10\) | \(5.0\cdot 10^{-4}\) |
| 2 | \(0.20\) | \(0.10\) | \(2.0\cdot 10^{-3}\) |
| 3 | \(0.10\) | \(0.20\) | \(1.0\cdot 10^{-3}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0.10\) | \(0.10\) | \(3.0\cdot 10^{-3}\) |
| 2 | \(0.20\) | \(0.10\) | \(6.0\cdot 10^{-3}\) |
| 3 | \(0.10\) | \(0.20\) | \(1.2\cdot 10^{-2}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0.10\) | \(0.10\) | \(8.0\cdot 10^{-3}\) |
| 2 | \(0.20\) | \(0.10\) | \(3.2\cdot 10^{-2}\) |
| 3 | \(0.10\) | \(0.20\) | \(8.0\cdot 10^{-3}\) |
{{< /segun >}}

1. Find the orders of reaction with respect to X and Y.
2. Calculate the rate constant, with its units.
3. Calculate the initial rate when {{< dato pre="[\ce{X}]_0 =" libro="(0.10 + 0.05A)" expr="0.10+0.05*A" u="M" >}} and {{< dato pre="[\ce{Y}]_0 =" libro="(0.10 + 0.05B)" expr="0.10+0.05*B" u="M" >}}.
{{< /ent >}}

{{< ent tipo="problema" n="2" >}}
In the decomposition \(\ce{2 N2O5(g) -> 4 NO2(g) + O2(g)}\), the concentration of \(\ce{N2O5}\) falls from {{< dato libro="(0.50 + 0.10A)" expr="0.50+0.10*A" u="M" >}} to {{< segun >}}\((0.80 - 0.05D)\,c_0\)<!-- o -->{{< dato expr="(0.80-0.05*D)*(0.50+0.10*A)" u="M" >}}{{< /segun >}} in {{< dato libro="(100 + 20C)" expr="100+20*C" u="s" >}}{{< segun >}}, where \(c_0\) is the initial concentration{{< /segun >}}.

1. Calculate the average rate of disappearance of \(\ce{N2O5}\) and the average rate of reaction.
2. Calculate the average rates of formation of \(\ce{NO2}\) and \(\ce{O2}\).
3. What is the concentration of \(\ce{NO2}\) at the end of that time, if there was none at the start?
{{< /ent >}}
