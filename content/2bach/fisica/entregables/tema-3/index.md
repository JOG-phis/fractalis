---
title: "Entregable del tema 3: Campo magnético"
description: "Dos cuestiones y dos problemas de campo magnético para entregar: la fuerza de Lorentz, la fuerza entre dos corrientes, un protón acelerado que entra en un campo magnético y el campo de dos hilos. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de campo magnético con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 30
clase: "entregables"
tema: 3
materia: ["fisica"]
agrupamiento: "individual"
tags: ["fuerza de Lorentz", "fuerza entre corrientes", "campo magnético"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-campo-magnetico.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" datos="e = 1{,}6\cdot 10^{-19}\ \mathrm{C}" >}}
{{< segun expr="mod(C,2)" >}}Un protón (si tu cifra \(C\) es par) o un electrón (si es impar)<!-- o -->Un protón<!-- o -->Un electrón{{< /segun >}} entra con velocidad {{< dato pre="\vec v =" libro="(1 + A)" expr="1+A" post="\cdot 10^5\,\vec\imath\ \mathrm{m/s}" >}} en un campo magnético {{< dato pre="\vec B =" libro="(0{,}1 + 0{,}1B)" expr="0.1+0.1*B" post="\vec k\ \mathrm{T}" >}}.

1. Calcula la fuerza magnética que actúa sobre la partícula (vector).
2. ¿Cambia el módulo de su velocidad? Razona la respuesta.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}" >}}
Dos conductores rectilíneos, largos y paralelos, separados {{< dato pre="d =" libro="(2 + C)" expr="2+C" u="cm" >}}, llevan corrientes {{< dato pre="I_1 =" libro="(1 + A)" expr="1+A" u="A" >}} e {{< dato pre="I_2 =" libro="(1 + B)" expr="1+B" u="A" >}} {{< segun expr="mod(D,2)" >}}en el mismo sentido si tu cifra \(D\) es par, o en sentidos opuestos si es impar<!-- o -->en el mismo sentido<!-- o -->en sentidos opuestos{{< /segun >}}.

1. Calcula la fuerza por unidad de longitud entre ellos. ¿Se atraen o se repelen?
2. Calcula el campo magnético en el punto medio entre los dos conductores.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="e = 1{,}6\cdot 10^{-19}\ \mathrm{C}|m_p = 1{,}67\cdot 10^{-27}\ \mathrm{kg}" >}}
Un protón, inicialmente en reposo, se acelera con una diferencia de potencial {{< dato pre="\Delta V =" libro="(500 + 100A)" expr="500+100*A" u="V" >}} y entra perpendicularmente en un campo magnético uniforme de {{< dato pre="B =" libro="(0{,}10 + 0{,}05B)" expr="0.10+0.05*B" u="T" >}}.

1. Calcula la velocidad con la que entra en el campo.
2. Calcula el radio de su trayectoria y el periodo del movimiento.
3. ¿Qué campo eléctrico, perpendicular a \(\vec B\) y a \(\vec v\), habría que añadir para que el protón no se desviara?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}" >}}
Dos hilos largos, perpendiculares al papel, llevan corrientes que **salen** del papel: {{< dato pre="I_1 =" libro="(2 + A)" expr="2+A" u="A" >}} por el origen e {{< dato pre="I_2 =" libro="(2 + B)" expr="2+B" u="A" >}} por el punto \((d, 0)\), con {{< dato pre="d =" libro="(10 + 2C)" expr="10+2*C" u="cm" >}}.

1. ¿En qué punto del eje \(x\) se anula el campo magnético?
2. Calcula el campo magnético (vector) en el punto \(P\) del eje \(x\) situado {{< dato libro="(5 + D)" expr="5+D" u="cm" >}} a la derecha del hilo 2.
3. Por \(P\) pasa un tercer hilo paralelo con una corriente {{< dato pre="I_3 =" libro="(1 + D)" expr="1+D" u="A" >}} que **entra** en el papel. Calcula la fuerza por unidad de longitud que actúa sobre él (vector).
{{< /ent >}}
