---
title: "Entregable del tema 2: Campo eléctrico"
description: "Dos cuestiones y dos problemas de campo eléctrico para entregar: el punto de campo nulo entre dos cargas, un electrón en un campo uniforme, el campo y el potencial de dos cargas y una esfera lanzada contra una carga fija. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de campo eléctrico con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 20
clase: "entregables"
tema: 2
materia: ["fisica"]
agrupamiento: "individual"
tags: ["ley de Coulomb", "potencial eléctrico", "campo eléctrico"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-campo-electrico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Dos cargas puntuales positivas, \(q\) y \(n\,q\), están separadas una distancia {{< dato pre="d =" libro="(10 + 2D)" expr="10+2*D" u="cm" >}}, con {{< dato pre="n =" libro="2 + r" expr="2+mod(C,4)" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(C\) entre 4{{< /segun >}}. ¿Hay algún punto de la recta que las une en el que el campo eléctrico sea nulo? ¿Y el potencial? Razona la respuesta y, si existe, calcula la posición del punto.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="e = 1{,}6\cdot 10^{-19}\ \mathrm{C}|m_e = 9{,}1\cdot 10^{-31}\ \mathrm{kg}" >}}
Un electrón se abandona en reposo en un campo eléctrico uniforme de intensidad {{< dato pre="E =" libro="(100 + 50A)" expr="100+50*A" u="N/C" >}}.

1. ¿En qué sentido se mueve respecto al campo? ¿Se desplaza hacia potenciales mayores o menores?
2. Calcula su velocidad después de recorrer {{< dato libro="(1 + B)" expr="1+B" u="cm" >}}, razonando con la energía.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}" >}}
Una carga {{< dato pre="q_1 =" libro="+(1 + A)" expr="1+A" signo="+" u="µC" >}} está en el origen y otra {{< dato pre="q_2 =" libro="-(1 + B)" expr="1+B" signo="−" u="µC" >}} en el punto \((a, 0)\) m.

{{< segun bloque="true" >}}
Los valores de \(a\) y \(b\) dependen de tu cifra \(C\):

| \(C\) | 0 o 1 | 2 o 3 | 4 o 5 | 6 o 7 | 8 o 9 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| \(a\) (m) | 3 | 4 | 6 | 8 | 5 |
| \(b\) (m) | 4 | 3 | 8 | 6 | 12 |
<!-- o -->
En tu caso, {{< dato pre="a =" expr="pick(floor(C/2),3,4,6,8,5)" u="m" >}} y {{< dato pre="b =" expr="pick(floor(C/2),4,3,8,6,12)" u="m" >}}.
{{< /segun >}}

1. Calcula el vector campo eléctrico en el punto \(P(0, b)\) y su módulo.
2. Calcula el potencial en \(P\) y en el punto medio \(M(a/2, 0)\) del segmento que une las cargas.
3. Se lleva una carga {{< dato pre="q_3 =" libro="-(1 + r)" expr="1+mod(D,5)" signo="−" u="nC" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(D\) entre 5,{{< /segun >}} desde \(P\) hasta \(M\). Calcula el trabajo que hace el campo. ¿El desplazamiento es espontáneo?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}" >}}
Una carga {{< dato pre="Q =" libro="+(2 + A)" expr="2+A" signo="+" u="µC" >}} está fija. Desde una distancia {{< dato pre="r_0 =" libro="(20 + 5D)" expr="20+5*D" u="cm" >}} se lanza hacia ella una pequeña esfera de masa {{< dato pre="m =" libro="(1 + B)" expr="1+B" u="g" >}} y carga {{< dato pre="q =" libro="+(1 + C)" expr="1+C" signo="+" u="nC" >}}, con una velocidad de 0,5 m/s. Considera solo la interacción eléctrica.

1. Calcula la energía potencial y la energía mecánica de la esfera en el instante del lanzamiento.
2. ¿A qué distancia mínima de \(Q\) llega?
3. La esfera se frena, se da la vuelta y se aleja. ¿Con qué velocidad se mueve cuando está muy lejos de \(Q\)?
{{< /ent >}}
