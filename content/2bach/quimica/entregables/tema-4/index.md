---
title: "Entregable del tema 4: Termodinámica química"
description: "Dos cuestiones y dos problemas de termodinámica química para entregar: espontaneidad a partir de ΔH y ΔS, calor de combustión a presión y a volumen constante, entalpía de combustión con las entalpías de formación y la hidrogenación del eteno. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de termodinámica química con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 40
clase: "entregables"
tema: 4
materia: ["quimica"]
agrupamiento: "individual"
tags: ["entalpía", "entropía", "energía de Gibbs", "ley de Hess"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-termodinamica.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en varios ejercicios, sus propias sustancias: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Para una reacción se conocen \(\Delta H^\circ =\) {{< segun >}}\(\pm(20 + 10A)\ \mathrm{kJ}\)<!-- o -->{{< dato expr="pick(mod(D,4),-1,-1,1,1)*(20+10*A)" u="kJ" >}}{{< /segun >}} y \(\Delta S^\circ =\) {{< segun >}}\(\pm(50 + 10C)\ \mathrm{J\,K^{-1}}\)<!-- o -->{{< dato expr="pick(mod(D,4),1,-1,1,-1)*(50+10*C)" u="J/K" >}}{{< /segun >}}{{< segun >}}, con los signos que te correspondan según el resto \(r\) de dividir \(D\) entre 4 (0: \(\Delta H < 0\), \(\Delta S > 0\); 1: los dos negativos; 2: los dos positivos; 3: \(\Delta H > 0\), \(\Delta S < 0\)){{< /segun >}}. Suponiendo que no varían con la temperatura:

1. Justifique si la reacción es espontánea a 25 °C.
2. ¿A qué temperaturas es espontánea?
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="R = 8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}" >}}
La entalpía de combustión {{< segun >}}del combustible que te corresponda según el resto \(r\) de dividir \(B\) entre 4 (0: metano, \(-890{,}3\ \mathrm{kJ\,mol^{-1}}\); 1: etanol líquido, \(-1366{,}7\ \mathrm{kJ\,mol^{-1}}\); 2: propano, \(-2219{,}9\ \mathrm{kJ\,mol^{-1}}\); 3: butano, \(-2877{,}4\ \mathrm{kJ\,mol^{-1}}\))<!-- o -->del {{< segun expr="mod(B,4)" >}}<!-- o -->metano<!-- o -->etanol líquido<!-- o -->propano<!-- o -->butano{{< /segun >}} es {{< dato expr="pick(mod(B,4),-890.3,-1366.7,-2219.9,-2877.4)" u="kJ/mol" >}}{{< /segun >}} a 25 °C, con el agua en estado líquido.

1. Escriba la reacción de combustión ajustada.
2. Calcule el calor de combustión a volumen constante.
3. Justifique cuál de los dos calores es mayor en valor absoluto.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="\Delta H_f^\circ\ \text{(kJ/mol): }\ce{CO2(g)}, -393{,}5|\ce{H2O(l)}, -285{,}8|\ce{CH4(g)}, -74{,}8|\ce{C2H5OH(l)}, -277{,}7|\ce{C3H8(g)}, -103{,}8|\ce{C4H10(g)}, -125{,}6|R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|\text{masas atómicas: C} = 12|\text{H} = 1|\text{O} = 16" >}}
{{< segun >}}Para el combustible que te corresponda según el resto \(r\) de dividir \(C\) entre 4 (0: metano; 1: etanol; 2: propano; 3: butano):<!-- o -->Para la combustión del {{< segun expr="mod(C,4)" >}}<!-- o -->metano<!-- o -->etanol<!-- o -->propano<!-- o -->butano{{< /segun >}}:{{< /segun >}}

1. Calcule la entalpía estándar de combustión a partir de las entalpías de formación.
2. ¿Qué calor se desprende al quemar {{< dato libro="(100 + 50A)" expr="100+50*A" u="g" >}} del combustible?
3. ¿Qué volumen de \(\ce{CO2}\), medido a 25 °C y 1 atm, se produce en esa combustión?
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Energías de enlace (kJ/mol): C=C, }614|\text{C–C, }347|\text{C–H, }413|\text{H–H, }436|R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|\text{masas atómicas: C} = 12|\text{H} = 1" >}}
Para la hidrogenación del eteno, \(\ce{CH2=CH2(g) + H2(g) -> CH3-CH3(g)}\), se sabe que {{< dato pre="\Delta S^\circ =" libro="-(115 + 2D)" expr="-(115+2*D)" u="J/K" >}}.

1. Calcule la entalpía de reacción a partir de las energías de enlace.
2. ¿Qué calor se desprende al hidrogenar {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} de eteno? ¿Qué volumen de \(\ce{H2}\), medido a 25 °C y 1 atm, se consume?
3. ¿Por encima de qué temperatura deja de ser espontánea?
{{< /ent >}}
