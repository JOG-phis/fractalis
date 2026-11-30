---
title: "Entregable del tema 0: Trabajo y energía"
description: "Dos cuestiones y dos problemas de trabajo y energía para entregar: la grúa, el muelle, el plano inclinado con rozamiento y la rampa. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de trabajo y energía con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-11-30
weight: 1                           # el tema 0 no puede llevar weight 0 (Hugo lo trata como «sin peso»)
clase: "entregables"
tema: 0
materia: ["fisica"]
agrupamiento: "individual"
tags: ["trabajo", "conservación de la energía", "rozamiento"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-trabajo-energia.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos**: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" datos="g = 9{,}8\ \mathrm{m/s^2}" >}}
Una grúa sube un bloque de {{< dato pre="m =" libro="(100 + 20A)" expr="100+20*A" u="kg" >}} con velocidad constante hasta una altura {{< dato pre="h =" libro="(5 + B)" expr="5+B" u="m" >}}, y tarda {{< dato pre="t =" libro="(10 + C)" expr="10+C" u="s" >}}.

1. ¿Se conserva la energía mecánica del bloque? Razona la respuesta.
2. Calcula el trabajo que hacen la grúa y el peso, y la potencia media de la grúa.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Un bloque de {{< dato pre="m =" libro="(0{,}2 + 0{,}1A)" expr="0.2+0.1*A" u="kg" >}} se mueve sobre una superficie horizontal sin rozamiento a {{< dato pre="v =" libro="(1 + C)" expr="1+C" u="m/s" >}} y choca contra un muelle de constante {{< dato pre="k =" libro="(100 + 50B)" expr="100+50*B" u="N/m" >}}.

1. ¿Qué energía se conserva mientras el muelle se comprime? Razona la respuesta.
2. Calcula la compresión máxima del muelle.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="g = 9{,}8\ \mathrm{m/s^2}" >}}
Un bloque de {{< dato pre="m =" libro="(2 + A)" expr="2+A" u="kg" >}} se lanza hacia arriba por un plano inclinado {{< dato pre="\alpha =" libro="(20 + 5r)" expr="20+5*mod(C,4)" u="°" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(C\) entre 4,{{< /segun >}} con una velocidad de {{< dato pre="v_0 =" libro="(4 + B)" expr="4+B" u="m/s" >}}. El coeficiente de rozamiento es {{< dato pre="\mu =" libro="0{,}10 + 0{,}02D" expr="0.10+0.02*D" >}}.

1. ¿Qué distancia recorre por el plano hasta pararse?
2. Calcula el trabajo de la fuerza de rozamiento durante la subida.
3. ¿Vuelve a bajar? Si es así, calcula su velocidad cuando pasa por el punto de partida.
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="g = 9{,}8\ \mathrm{m/s^2}" >}}
Un cuerpo de {{< dato pre="m =" libro="(1 + A)" expr="1+A" u="kg" >}} se suelta desde una altura {{< dato pre="h =" libro="(3 + B)" expr="3+B" u="m" >}} por una rampa sin rozamiento. Al llegar abajo recorre un tramo horizontal de {{< dato pre="L =" libro="(2 + C)" expr="2+C" u="m" >}} con un coeficiente de rozamiento \(\mu = 0{,}2\) y, después, choca contra un muelle de constante {{< dato pre="k =" libro="(500 + 100D)" expr="500+100*D" u="N/m" >}} situado en una zona sin rozamiento.

1. Calcula la velocidad del cuerpo al final de la rampa.
2. Calcula su velocidad cuando llega al muelle.
3. ¿Cuánto se comprime el muelle?
{{< /ent >}}
