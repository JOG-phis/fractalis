---
title: "Entregable del tema 8: Física nuclear y de partículas"
description: "Dos cuestiones y dos problemas de física nuclear para entregar: una serie de desintegraciones, la datación con carbono-14, la actividad del yodo-131 y la energía de la fisión del uranio. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de física nuclear con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 80
clase: "entregables"
tema: 8
materia: ["fisica"]
agrupamiento: "individual"
tags: ["radiactividad", "fisión nuclear", "datación"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-nuclear.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun bloque="true" >}}
El núcleo de partida depende del resto \(r\) de dividir tu cifra \(C\) entre 5:

| \(r\) | 0 | 1 | 2 | 3 | 4 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| Núcleo | \({}^{238}_{92}\mathrm{U}\) | \({}^{226}_{88}\mathrm{Ra}\) | \({}^{232}_{90}\mathrm{Th}\) | \({}^{218}_{84}\mathrm{Po}\) | \({}^{222}_{86}\mathrm{Rn}\) |

Ese núcleo emite sucesivamente \((1 + s)\) partículas \(\alpha\) y \(t\) partículas \(\beta^-\), donde \(s\) es el resto de dividir \(D\) entre 3 y \(t\), el resto de dividir \(B\) entre 3.
<!-- o -->
El núcleo {{< segun expr="mod(C,5)" >}}<!-- o -->\({}^{238}_{92}\mathrm{U}\)<!-- o -->\({}^{226}_{88}\mathrm{Ra}\)<!-- o -->\({}^{232}_{90}\mathrm{Th}\)<!-- o -->\({}^{218}_{84}\mathrm{Po}\)<!-- o -->\({}^{222}_{86}\mathrm{Rn}\){{< /segun >}} emite sucesivamente {{< segun expr="mod(D,3)" >}}<!-- o -->una partícula<!-- o -->dos partículas<!-- o -->tres partículas{{< /segun >}} \(\alpha\) y {{< segun expr="mod(B,3)" >}}<!-- o -->ninguna partícula<!-- o -->una partícula<!-- o -->dos partículas{{< /segun >}} \(\beta^-\).
{{< /segun >}}

Calcula el número másico y el número atómico del núcleo final, identifícalo con la tabla periódica y escribe las reacciones.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="T_{1/2}({}^{14}\mathrm{C}) = 5730\ \text{años}" >}}
En un resto arqueológico, la actividad del carbono-14 es el {{< dato libro="(10 + 8A)" expr="10+8*A" u="%" >}} de la que tiene un ser vivo. Explica en qué se basa la datación con carbono-14 y calcula la antigüedad del resto.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="M({}^{131}\mathrm{I}) = 131\ \mathrm{g/mol}|N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
Una muestra contiene inicialmente {{< dato libro="(1 + A)" expr="1+A" u="mg" >}} de yodo-131, cuyo periodo de semidesintegración es de 8,02 días.

1. Calcula la constante de desintegración y la actividad inicial de la muestra.
2. ¿Qué masa de yodo-131 queda al cabo de {{< dato libro="(5 + 5C)" expr="5+5*C" u="días" >}}?
3. ¿Cuánto tiempo debe pasar para que la actividad se reduzca al {{< dato libro="(5 + 5D)" expr="5+5*D" u="%" >}} de la inicial?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="m({}^{235}\mathrm{U}) = 235{,}0439\ \mathrm{u}|m({}^{141}\mathrm{Ba}) = 140{,}9144\ \mathrm{u}|m({}^{92}\mathrm{Kr}) = 91{,}9262\ \mathrm{u}|m_n = 1{,}0087\ \mathrm{u}|1\ \mathrm{u} \leftrightarrow 931{,}5\ \mathrm{MeV}|N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
Una de las reacciones de fisión del uranio-235 es

\[ {}^{235}_{92}\mathrm{U} + {}^{1}_{0}\mathrm{n} \;\longrightarrow\; {}^{141}_{56}\mathrm{Ba} + {}^{92}_{36}\mathrm{Kr} + x\,{}^{1}_{0}\mathrm{n} \]

1. Ajusta la reacción y calcula la energía que se libera en cada fisión, en MeV.
2. Calcula la energía que se libera en la fisión completa de {{< dato libro="(1 + A)" expr="1+A" u="kg" >}} de uranio-235.
3. ¿Durante cuántas horas podría funcionar con esa energía una central de {{< dato libro="(500 + 100B)" expr="500+100*B" u="MW" >}}, suponiendo que no hay pérdidas?
{{< /ent >}}
