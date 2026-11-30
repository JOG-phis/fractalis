---
title: "Entregable del tema 1: Campo gravitatorio"
description: "Dos cuestiones y dos problemas de campo gravitatorio para entregar: los satélites en órbitas de distinto radio, el campo en la superficie de otro planeta, un satélite que sube de órbita y el campo de dos masas. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de campo gravitatorio con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 10
clase: "entregables"
tema: 1
materia: ["fisica"]
agrupamiento: "individual"
tags: ["satélites", "velocidad de escape", "campo gravitatorio"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-campo-gravitatorio.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Dos satélites de la misma masa giran en órbitas circulares alrededor del mismo planeta. El radio de la órbita del segundo es {{< dato pre="n =" libro="2 + r" expr="2+mod(C,3)" >}} veces el del primero{{< segun >}}, donde \(r\) es el resto de dividir \(C\) entre 3{{< /segun >}}. Calcula y razona la relación entre sus periodos, entre sus velocidades orbitales y entre sus energías mecánicas.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="g_0 = 9{,}8\ \mathrm{m/s^2}|v_{e,\text{Tierra}} = 11{,}2\ \mathrm{km/s}" >}}
Un planeta tiene una masa {{< dato libro="(1 + A)" expr="1+A" >}} veces la de la Tierra y un radio {{< dato libro="1 + 0{,}5r" expr="1+0.5*mod(B,4)" >}} veces el terrestre{{< segun >}}, donde \(r\) es el resto de dividir \(B\) entre 4{{< /segun >}}. Calcula la intensidad del campo gravitatorio en su superficie y la velocidad de escape desde ella.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="G = 6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}|M_T = 5{,}98\cdot 10^{24}\ \mathrm{kg}|R_T = 6370\ \mathrm{km}" >}}
Un satélite de {{< dato pre="m =" libro="(500 + 100B)" expr="500+100*B" u="kg" >}} describe una órbita circular a una altura {{< dato pre="h =" libro="(400 + 100A)" expr="400+100*A" u="km" >}} sobre la superficie terrestre.

1. Calcula su velocidad orbital y su periodo.
2. Calcula su energía mecánica.
3. ¿Qué energía hay que darle para subirlo a otra órbita circular situada {{< dato libro="(1000 + 500C)" expr="1000+500*C" u="km" >}} más arriba?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="G = 6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}" >}}
Una masa {{< dato pre="m_1 =" libro="(100 + 50A)" expr="100+50*A" u="kg" >}} está en el origen y otra {{< dato pre="m_2 =" libro="(200 + 100B)" expr="200+100*B" u="kg" >}} en el punto \((d, 0)\), con {{< dato pre="d =" libro="(2 + C)" expr="2+C" u="m" >}}.

1. Calcula el vector campo gravitatorio en el punto medio del segmento que las une.
2. ¿En qué punto se anula el campo?
3. Calcula el trabajo que hace el campo al llevar una masa {{< dato pre="m_3 =" libro="(1 + D)" expr="1+D" u="kg" >}} desde el punto medio hasta el infinito. ¿Qué trabajo debe hacer un agente externo?
{{< /ent >}}
