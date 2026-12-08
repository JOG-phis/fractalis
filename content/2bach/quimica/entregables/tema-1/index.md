---
title: "Entregable del tema 1: Estructura atómica"
description: "Dos cuestiones y dos problemas de estructura atómica para entregar: configuración electrónica y números cuánticos de un elemento, combinaciones de números cuánticos, una transición del átomo de hidrógeno y los fotones de un puntero láser. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de estructura atómica con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 10
clase: "entregables"
tema: 1
materia: ["quimica"]
agrupamiento: "individual"
tags: ["configuración electrónica", "números cuánticos", "espectro del hidrógeno", "fotones"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-estructura-atomica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en varios ejercicios, sus propias sustancias: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}Para el elemento cuyo número atómico \(Z\) depende de tu cifra \(D\):<!-- o -->Para el elemento de número atómico \(Z =\) {{< dato expr="pick(D,7,8,9,11,12,13,15,16,17,19)" >}}:{{< /segun >}}

{{< segun bloque="true" >}}
| Cifra \(D\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| \(Z\) | 7 | 8 | 9 | 11 | 12 | 13 | 15 | 16 | 17 | 19 |
{{< /segun >}}

1. Escriba su configuración electrónica e identifique el elemento, su grupo y su periodo.
2. Indique los números cuánticos posibles de su electrón diferenciador.
3. Escriba el ion más estable que forma y su configuración electrónica.
4. ¿Cuántos electrones desapareados tiene el átomo en su estado fundamental?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Justifique si son posibles las siguientes combinaciones de números cuánticos \((n, l, m, s)\) e indique, en su caso, el orbital en el que se encuentra el electrón{{< segun >}}. Las combinaciones dependen de tus cifras \(A\) y \(B\):<!-- o -->: {{< segun expr="A" >}}<!-- o -->\((2, 1, 0, +\tfrac12)\)<!-- o -->\((3, 3, 1, -\tfrac12)\)<!-- o -->\((1, 0, 0, +\tfrac12)\)<!-- o -->\((4, 2, -3, +\tfrac12)\)<!-- o -->\((3, 2, -2, -\tfrac12)\)<!-- o -->\((2, 0, 1, +\tfrac12)\)<!-- o -->\((4, 0, 0, -\tfrac12)\)<!-- o -->\((3, 1, 1, 0)\)<!-- o -->\((5, 3, -2, +\tfrac12)\)<!-- o -->\((0, 0, 0, +\tfrac12)\){{< /segun >}} y {{< segun expr="B" >}}<!-- o -->\((3, 0, 0, -\tfrac12)\)<!-- o -->\((2, 2, 0, +\tfrac12)\)<!-- o -->\((4, 3, 3, +\tfrac12)\)<!-- o -->\((3, 1, -2, +\tfrac12)\)<!-- o -->\((4, 1, -1, -\tfrac12)\)<!-- o -->\((1, 1, 0, +\tfrac12)\)<!-- o -->\((5, 2, 2, +\tfrac12)\)<!-- o -->\((2, 1, -1, 1)\)<!-- o -->\((6, 0, 0, +\tfrac12)\)<!-- o -->\((3, -1, 0, +\tfrac12)\){{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| Cifra | Combinación 1 (según \(A\)) | Combinación 2 (según \(B\)) |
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

{{< ent tipo="problema" n="1" datos="E_n = -2{,}18\cdot 10^{-18}\ \mathrm{J}/n^2|h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}" >}}
El electrón de un átomo de hidrógeno pasa del nivel {{< dato pre="n =" libro="n_f + 1 + s" expr="mod(C,2)+2+mod(B,4)" >}} al nivel {{< dato pre="n =" libro="1 + r" expr="1+mod(C,2)" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(C\) entre 2 y \(s\), el de dividir \(B\) entre 4{{< /segun >}}.

1. Calcule la energía del fotón emitido.
2. Calcule su longitud de onda y su frecuencia. ¿En qué zona del espectro está?
3. ¿Qué energía haría falta para ionizar un mol de átomos de hidrógeno cuyo electrón está en el nivel inicial?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}|c = 3\cdot 10^{8}\ \mathrm{m/s}|N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}|m_e = 9{,}11\cdot 10^{-31}\ \mathrm{kg}|1\ \mathrm{eV} = 1{,}6\cdot 10^{-19}\ \mathrm{J}" >}}
Un puntero láser emite luz de {{< dato libro="(400 + 30A)" expr="400+30*A" u="nm" >}} con una potencia de {{< dato libro="(1 + B)" expr="1+B" u="mW" >}}.

1. Calcule la energía de un fotón, en J y en eV, y la de un mol de fotones.
2. ¿Cuántos fotones emite el láser cada segundo?
3. Calcule la longitud de onda de De Broglie de un electrón que se mueve a {{< dato libro="(1 + C)" expr="1+C" post="\cdot 10^6\ \mathrm{m/s}" f="1e6" >}}.
{{< /ent >}}
