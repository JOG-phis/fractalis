---
title: "Entregable del tema 2: El sistema periódico"
description: "Dos cuestiones y dos problemas del sistema periódico para entregar: configuración y propiedades periódicas de dos elementos, radios de especies isoelectrónicas, la energía de ionización de un metal alcalino y la identificación de un elemento por sus energías de ionización. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas del sistema periódico con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 20
clase: "entregables"
tema: 2
materia: ["quimica"]
agrupamiento: "individual"
tags: ["propiedades periódicas", "energía de ionización", "radio atómico", "configuración electrónica"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-sistema-periodico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en varios ejercicios, sus propias sustancias: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}Dados los dos elementos que te correspondan según tu cifra \(C\):<!-- o -->Dados los elementos de números atómicos {{< segun expr="C" >}}<!-- o -->11 y 17<!-- o -->3 y 19<!-- o -->12 y 16<!-- o -->9 y 17<!-- o -->19 y 35<!-- o -->7 y 15<!-- o -->20 y 8<!-- o -->13 y 9<!-- o -->4 y 12<!-- o -->37 y 53{{< /segun >}}:{{< /segun >}}

{{< segun bloque="true" >}}
| Cifra | \(Z\) de los dos elementos |
| :-- | :-: |
| 0 | 11 y 17 |
| 1 | 3 y 19 |
| 2 | 12 y 16 |
| 3 | 9 y 17 |
| 4 | 19 y 35 |
| 5 | 7 y 15 |
| 6 | 20 y 8 |
| 7 | 13 y 9 |
| 8 | 4 y 12 |
| 9 | 37 y 53 |
{{< /segun >}}

1. Escriba sus configuraciones electrónicas e identifíquelos, indicando su grupo y su periodo.
2. Justifique cuál tiene mayor radio atómico.
3. Justifique cuál tiene mayor energía de ionización y cuál es más electronegativo.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
{{< segun >}}Considere las especies que te correspondan según el resto \(r\) de dividir \(D\) entre 5:<!-- o -->Considere las especies {{< segun expr="mod(D,5)" >}}<!-- o -->\(\ce{F-}\), \(\ce{Mg^{2+}}\), \(\ce{O^{2-}}\), \(\ce{Na+}\)<!-- o -->\(\ce{O^{2-}}\), \(\ce{Na+}\), \(\ce{N^{3-}}\), \(\ce{F-}\)<!-- o -->\(\ce{K+}\), \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{Cl-}\)<!-- o -->\(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{P^{3-}}\), \(\ce{K+}\)<!-- o -->\(\ce{Na+}\), \(\ce{Al^{3+}}\), \(\ce{F-}\), \(\ce{Mg^{2+}}\){{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | Especies |
| :-- | :-: |
| 0 | \(\ce{F-}\), \(\ce{Mg^{2+}}\), \(\ce{O^{2-}}\), \(\ce{Na+}\) |
| 1 | \(\ce{O^{2-}}\), \(\ce{Na+}\), \(\ce{N^{3-}}\), \(\ce{F-}\) |
| 2 | \(\ce{K+}\), \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{Cl-}\) |
| 3 | \(\ce{S^{2-}}\), \(\ce{Ca^{2+}}\), \(\ce{P^{3-}}\), \(\ce{K+}\) |
| 4 | \(\ce{Na+}\), \(\ce{Al^{3+}}\), \(\ce{F-}\), \(\ce{Mg^{2+}}\) |
{{< /segun >}}

1. ¿Cuántos electrones tiene cada una? Escriba su configuración electrónica.
2. Ordénelas de menor a mayor radio y justifique el orden.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}|h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|1\ \mathrm{eV} = 1{,}6\cdot 10^{-19}\ \mathrm{J}|\text{masas atómicas: Li} = 6{,}94|\text{Na} = 22{,}99|\text{K} = 39{,}10|\text{Rb} = 85{,}47|\text{Cs} = 132{,}91" >}}
La primera energía de ionización del {{< segun >}}metal alcalino que te corresponde según el resto \(r\) de dividir \(B\) entre 5 (0: Li, 520; 1: Na, 496; 2: K, 419; 3: Rb, 403; 4: Cs, 376; en kJ/mol)<!-- o -->{{< segun expr="mod(B,5)" >}}<!-- o -->litio<!-- o -->sodio<!-- o -->potasio<!-- o -->rubidio<!-- o -->cesio{{< /segun >}} es {{< dato expr="pick(mod(B,5),520,496,419,403,376)" u="kJ/mol" >}}{{< /segun >}}.

1. ¿Qué energía hace falta para ionizar {{< dato libro="(1 + A)" expr="1+A" u="g" >}} de átomos de ese metal en estado gaseoso?
2. ¿Qué energía hace falta para ionizar un solo átomo? Exprésela en J y en eV.
3. Calcule la longitud de onda máxima de una radiación capaz de ionizar el átomo. ¿En qué zona del espectro está?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Masas atómicas: Na} = 22{,}99|\text{Mg} = 24{,}31|\text{Al} = 26{,}98" >}}
{{< segun >}}Las cuatro primeras energías de ionización de un elemento X del tercer periodo, en kJ/mol, dependen del resto \(r\) de dividir \(D\) entre 3:<!-- o -->Las cuatro primeras energías de ionización de un elemento X del tercer periodo son, en kJ/mol: {{< segun expr="mod(D,3)" >}}<!-- o -->496, 4562, 6910, 9543<!-- o -->738, 1451, 7733, 10543<!-- o -->578, 1817, 2745, 11577{{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | EI\(_1\) | EI\(_2\) | EI\(_3\) | EI\(_4\) |
| :-- | :-: | :-: | :-: | :-: |
| 0 | 496 | 4562 | 6910 | 9543 |
| 1 | 738 | 1451 | 7733 | 10543 |
| 2 | 578 | 1817 | 2745 | 11577 |
{{< /segun >}}

1. Justifique a qué grupo pertenece X e identifíquelo.
2. Escriba el ion más estable de X y su configuración electrónica.
3. ¿Qué energía hace falta para obtener ese ion, en estado gaseoso, a partir de {{< dato libro="(1 + B)" expr="1+B" u="g" >}} de átomos gaseosos de X?
{{< /ent >}}
