---
title: "Entregable del tema 5: Cinética química"
description: "Dos cuestiones y dos problemas de cinética química para entregar: órdenes de reacción y unidades de la constante, energía de activación y catalizadores, el método de las velocidades iniciales y la velocidad media de descomposición del N₂O₅. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de cinética química con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 50
clase: "entregables"
tema: 5
materia: ["quimica"]
agrupamiento: "individual"
tags: ["velocidad de reacción", "ecuación de velocidad", "energía de activación", "catalizadores"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-cinetica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Para la reacción \(\ce{X + 2 Y -> Z}\), la ecuación de velocidad es {{< segun expr="3*mod(A,2)+mod(B,3)" >}}\(v = k\,[\ce{X}]^{1 + r}\,[\ce{Y}]^{s}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{0}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{1}\)<!-- o -->\(v = k\,[\ce{X}]^{1}\,[\ce{Y}]^{2}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{0}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{1}\)<!-- o -->\(v = k\,[\ce{X}]^{2}\,[\ce{Y}]^{2}\){{< /segun >}}{{< segun >}}, donde \(r\) es el resto de dividir \(A\) entre 2 y \(s\), el de dividir \(B\) entre 3{{< /segun >}}.

1. Indique el orden respecto de cada reactivo y el orden total.
2. ¿Cuáles son las unidades de la constante de velocidad?
3. ¿Cómo cambia la velocidad si se duplica la concentración de X y se triplica la de Y?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Una reacción tiene una energía de activación de {{< dato libro="(50 + 10C)" expr="50+10*C" u="kJ/mol" >}} y su variación de entalpía es \(\Delta H =\) {{< segun >}}\(\pm(20 + 5D)\ \mathrm{kJ\,mol^{-1}}\)<!-- o -->{{< dato expr="(1-2*mod(B,2))*(20+5*D)" u="kJ/mol" >}}{{< /segun >}}{{< segun >}}, negativa si tu cifra \(B\) es impar y positiva si es par{{< /segun >}}.

1. Justifique si es exotérmica o endotérmica y dibuje su diagrama de energía.
2. Calcule la energía de activación de la reacción inversa.
3. ¿Cómo afectaría un catalizador a la energía de activación, a la variación de entalpía y a la velocidad?
{{< /ent >}}

{{< ent tipo="problema" n="1" >}}
Para la reacción \(\ce{X + Y ->}\) productos se han medido las velocidades iniciales de la tabla{{< segun >}}; usa la columna que te corresponda según el resto \(r\) de dividir \(C\) entre 4 (\(v_0\) en mol/(L·s)):<!-- o -->:{{< /segun >}}

{{< segun expr="mod(C,4)" bloque="true" >}}
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(r = 0\) | \(r = 1\) | \(r = 2\) | \(r = 3\) |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | \(0{,}10\) | \(0{,}10\) | \(2{,}0\cdot 10^{-4}\) | \(5{,}0\cdot 10^{-4}\) | \(3{,}0\cdot 10^{-3}\) | \(8{,}0\cdot 10^{-3}\) |
| 2 | \(0{,}20\) | \(0{,}10\) | \(4{,}0\cdot 10^{-4}\) | \(2{,}0\cdot 10^{-3}\) | \(6{,}0\cdot 10^{-3}\) | \(3{,}2\cdot 10^{-2}\) |
| 3 | \(0{,}10\) | \(0{,}20\) | \(4{,}0\cdot 10^{-4}\) | \(1{,}0\cdot 10^{-3}\) | \(1{,}2\cdot 10^{-2}\) | \(8{,}0\cdot 10^{-3}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0{,}10\) | \(0{,}10\) | \(2{,}0\cdot 10^{-4}\) |
| 2 | \(0{,}20\) | \(0{,}10\) | \(4{,}0\cdot 10^{-4}\) |
| 3 | \(0{,}10\) | \(0{,}20\) | \(4{,}0\cdot 10^{-4}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0{,}10\) | \(0{,}10\) | \(5{,}0\cdot 10^{-4}\) |
| 2 | \(0{,}20\) | \(0{,}10\) | \(2{,}0\cdot 10^{-3}\) |
| 3 | \(0{,}10\) | \(0{,}20\) | \(1{,}0\cdot 10^{-3}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0{,}10\) | \(0{,}10\) | \(3{,}0\cdot 10^{-3}\) |
| 2 | \(0{,}20\) | \(0{,}10\) | \(6{,}0\cdot 10^{-3}\) |
| 3 | \(0{,}10\) | \(0{,}20\) | \(1{,}2\cdot 10^{-2}\) |
<!-- o -->
| Exp. | \([\ce{X}]_0\) (M) | \([\ce{Y}]_0\) (M) | \(v_0\) (mol/(L·s)) |
| :-- | :-: | :-: | :-: |
| 1 | \(0{,}10\) | \(0{,}10\) | \(8{,}0\cdot 10^{-3}\) |
| 2 | \(0{,}20\) | \(0{,}10\) | \(3{,}2\cdot 10^{-2}\) |
| 3 | \(0{,}10\) | \(0{,}20\) | \(8{,}0\cdot 10^{-3}\) |
{{< /segun >}}

1. Determine los órdenes de reacción respecto de X y de Y.
2. Calcule la constante de velocidad, con sus unidades.
3. Calcule la velocidad inicial cuando {{< dato pre="[\ce{X}]_0 =" libro="(0{,}10 + 0{,}05A)" expr="0.10+0.05*A" u="M" >}} y {{< dato pre="[\ce{Y}]_0 =" libro="(0{,}10 + 0{,}05B)" expr="0.10+0.05*B" u="M" >}}.
{{< /ent >}}

{{< ent tipo="problema" n="2" >}}
En la descomposición \(\ce{2 N2O5(g) -> 4 NO2(g) + O2(g)}\), la concentración de \(\ce{N2O5}\) pasa de {{< dato libro="(0{,}50 + 0{,}10A)" expr="0.50+0.10*A" u="M" >}} a {{< segun >}}\((0{,}80 - 0{,}05D)\,c_0\)<!-- o -->{{< dato expr="(0.80-0.05*D)*(0.50+0.10*A)" u="M" >}}{{< /segun >}} en {{< dato libro="(100 + 20C)" expr="100+20*C" u="s" >}}{{< segun >}}, donde \(c_0\) es la concentración inicial{{< /segun >}}.

1. Calcule la velocidad media de desaparición del \(\ce{N2O5}\) y la velocidad media de la reacción.
2. Calcule las velocidades medias de formación del \(\ce{NO2}\) y del \(\ce{O2}\).
3. ¿Qué concentración de \(\ce{NO2}\) hay al cabo de ese tiempo, si al principio no había?
{{< /ent >}}
