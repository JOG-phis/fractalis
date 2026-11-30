---
title: "Assignment for topic 8: Nuclear and particle physics"
description: "Two questions and two problems on nuclear physics to hand in: a decay series, carbon-14 dating, the activity of iodine-131 and the energy from uranium fission. The data come from the last four digits of each student's ID number."
summary: "Two questions and two problems on nuclear physics with personalised data, taken from the last four digits of the student's ID number."
date: 2026-11-30
weight: 80
clase: "entregables"
tema: 8
materia: ["fisica"]
agrupamiento: "individual"
tags: ["radioactivity", "nuclear fission", "dating"]
formato: "Assignment with personalised data"
paginas: 1
pdf: "entregable-nuclear.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Two questions and two problems to hand in at the end of the topic. Every student solves the same exercises, but each with **their own data**: they come from the digits of their ID number, so the answers cannot be copied.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun bloque="true" >}}
The starting nucleus depends on the remainder \(r\) when your digit \(C\) is divided by 5:

| \(r\) | 0 | 1 | 2 | 3 | 4 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| Nucleus | \({}^{238}_{92}\mathrm{U}\) | \({}^{226}_{88}\mathrm{Ra}\) | \({}^{232}_{90}\mathrm{Th}\) | \({}^{218}_{84}\mathrm{Po}\) | \({}^{222}_{86}\mathrm{Rn}\) |

This nucleus emits, one after another, \((1 + s)\) \(\alpha\) particles and \(t\) \(\beta^-\) particles, where \(s\) is the remainder when \(D\) is divided by 3 and \(t\) the remainder when \(B\) is divided by 3.
<!-- o -->
The nucleus {{< segun expr="mod(C,5)" >}}<!-- o -->\({}^{238}_{92}\mathrm{U}\)<!-- o -->\({}^{226}_{88}\mathrm{Ra}\)<!-- o -->\({}^{232}_{90}\mathrm{Th}\)<!-- o -->\({}^{218}_{84}\mathrm{Po}\)<!-- o -->\({}^{222}_{86}\mathrm{Rn}\){{< /segun >}} emits, one after another, {{< segun expr="mod(D,3)" >}}<!-- o -->one \(\alpha\) particle<!-- o -->two \(\alpha\) particles<!-- o -->three \(\alpha\) particles{{< /segun >}} and {{< segun expr="mod(B,3)" >}}<!-- o -->no \(\beta^-\) particles<!-- o -->one \(\beta^-\) particle<!-- o -->two \(\beta^-\) particles{{< /segun >}}.
{{< /segun >}}

Calculate the mass number and the atomic number of the final nucleus, identify it using the periodic table and write the reactions.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="T_{1/2}({}^{14}\mathrm{C}) = 5730\ \text{years}" >}}
In an archaeological find, the carbon-14 activity is {{< dato libro="(10 + 8A)" expr="10+8*A" u="%" >}} of that of a living organism. Explain what carbon-14 dating is based on and calculate the age of the find.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="M({}^{131}\mathrm{I}) = 131\ \mathrm{g/mol}|N_A = 6.022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
A sample initially contains {{< dato libro="(1 + A)" expr="1+A" u="mg" >}} of iodine-131, whose half-life is 8.02 days.

1. Calculate the decay constant and the initial activity of the sample.
2. What mass of iodine-131 is left after {{< dato libro="(5 + 5C)" expr="5+5*C" u="days" >}}?
3. How long must pass for the activity to fall to {{< dato libro="(5 + 5D)" expr="5+5*D" u="%" >}} of its initial value?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="m({}^{235}\mathrm{U}) = 235.0439\ \mathrm{u}|m({}^{141}\mathrm{Ba}) = 140.9144\ \mathrm{u}|m({}^{92}\mathrm{Kr}) = 91.9262\ \mathrm{u}|m_n = 1.0087\ \mathrm{u}|1\ \mathrm{u} \leftrightarrow 931.5\ \mathrm{MeV}|N_A = 6.022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
One of the fission reactions of uranium-235 is

\[ {}^{235}_{92}\mathrm{U} + {}^{1}_{0}\mathrm{n} \;\longrightarrow\; {}^{141}_{56}\mathrm{Ba} + {}^{92}_{36}\mathrm{Kr} + x\,{}^{1}_{0}\mathrm{n} \]

1. Balance the reaction and calculate the energy released in each fission, in MeV.
2. Calculate the energy released by the complete fission of {{< dato libro="(1 + A)" expr="1+A" u="kg" >}} of uranium-235.
3. For how many hours could a {{< dato libro="(500 + 100B)" expr="500+100*B" u="MW" >}} power station run on that energy, assuming no losses?
{{< /ent >}}
