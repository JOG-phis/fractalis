---
title: "Entregable del tema 5: Vibraciones y ondas"
description: "Dos cuestiones y dos problemas de vibraciones y ondas para entregar: una onda sonora que cambia de medio, los armónicos de una cuerda, la ecuación de una onda armónica y un oscilador con muelle. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de vibraciones y ondas con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 50
clase: "entregables"
tema: 5
materia: ["fisica"]
agrupamiento: "individual"
tags: ["MAS", "ondas armónicas", "ondas estacionarias"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-ondas.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" datos="v_{\text{aire}} = 340\ \mathrm{m/s}|v_{\text{agua}} = 1480\ \mathrm{m/s}" >}}
Una onda sonora de frecuencia {{< dato pre="f =" libro="(200 + 100A)" expr="200+100*A" u="Hz" >}} pasa del aire al agua. ¿Cambian su frecuencia, su velocidad y su longitud de onda? Razona la respuesta y calcula la longitud de onda en los dos medios.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Una cuerda de longitud {{< dato pre="L =" libro="(0{,}5 + 0{,}1A)" expr="0.5+0.1*A" u="m" >}}, fija por los dos extremos, vibra en su armónico {{< dato pre="n =" libro="1 + r" expr="1+mod(C,4)" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(C\) entre 4{{< /segun >}}. Las ondas se propagan por ella a {{< dato pre="v =" libro="(20 + 10B)" expr="20+10*B" u="m/s" >}}. Calcula la longitud de onda y la frecuencia de ese armónico, e indica cuántos nodos y cuántos vientres tiene la cuerda.
{{< /ent >}}

{{< ent tipo="problema" n="1" >}}
Una onda armónica transversal de amplitud {{< dato libro="(2 + A)" expr="2+A" u="cm" >}}, frecuencia {{< dato pre="f =" libro="(2 + B)" expr="2+B" u="Hz" >}} y longitud de onda {{< dato pre="\lambda =" libro="(0{,}5 + 0{,}1C)" expr="0.5+0.1*C" u="m" >}} se propaga en el sentido positivo del eje \(x\). En \(t = 0\), el punto \(x = 0\) está en su posición de equilibrio y se mueve hacia arriba.

1. Escribe la ecuación de la onda y calcula su velocidad de propagación.
2. Calcula la velocidad y la aceleración máximas de vibración de un punto del medio.
3. Calcula la diferencia de fase entre dos puntos separados {{< dato libro="(10 + 5D)" expr="10+5*D" u="cm" >}} en un mismo instante.
{{< /ent >}}

{{< ent tipo="problema" n="2" >}}
Un cuerpo de {{< dato pre="m =" libro="(0{,}2 + 0{,}1A)" expr="0.2+0.1*A" u="kg" >}}, unido a un muelle horizontal de constante {{< dato pre="k =" libro="(20 + 10B)" expr="20+10*B" u="N/m" >}}, se separa {{< dato libro="(3 + C)" expr="3+C" u="cm" >}} de su posición de equilibrio y se suelta en \(t = 0\). No hay rozamiento.

1. Escribe la ecuación del movimiento, \(x(t)\).
2. Calcula la velocidad y la aceleración del cuerpo cuando pasa por la mitad de la amplitud.
3. Calcula sus energías cinética y potencial en ese punto.
{{< /ent >}}
