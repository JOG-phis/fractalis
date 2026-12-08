---
title: "Entregable del tema 3: El enlace químico"
description: "Dos cuestiones y dos problemas de enlace químico para entregar: estructura de Lewis, geometría y polaridad de una molécula, tipos de sustancias y sus propiedades, el ciclo de Born-Haber y la entalpía de reacción a partir de las energías de enlace. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de enlace químico con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 30
clase: "entregables"
tema: 3
materia: ["quimica"]
agrupamiento: "individual"
tags: ["estructura de Lewis", "TRPECV", "ciclo de Born-Haber", "energía de enlace"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-enlace.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en varios ejercicios, sus propias sustancias: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}Para la molécula que te corresponda según tu cifra \(A\) (0: \(\ce{H2O}\); 1: \(\ce{NH3}\); 2: \(\ce{CH4}\); 3: \(\ce{BF3}\); 4: \(\ce{CO2}\); 5: \(\ce{BeCl2}\); 6: \(\ce{PCl3}\); 7: \(\ce{H2S}\); 8: \(\ce{CCl4}\); 9: \(\ce{HCN}\)):<!-- o -->Para la molécula {{< segun expr="A" >}}<!-- o -->\(\ce{H2O}\)<!-- o -->\(\ce{NH3}\)<!-- o -->\(\ce{CH4}\)<!-- o -->\(\ce{BF3}\)<!-- o -->\(\ce{CO2}\)<!-- o -->\(\ce{BeCl2}\)<!-- o -->\(\ce{PCl3}\)<!-- o -->\(\ce{H2S}\)<!-- o -->\(\ce{CCl4}\)<!-- o -->\(\ce{HCN}\){{< /segun >}}:{{< /segun >}}

1. Escriba su estructura de Lewis.
2. Deduzca su geometría con la teoría de repulsión de pares de electrones de la capa de valencia.
3. Justifique si es polar.
4. Indique la hibridación del átomo central.
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Dadas las sustancias {{< segun >}}que te correspondan según el resto \(r\) de dividir \(D\) entre 5 (0: \(\ce{NaCl}\), \(\ce{H2O}\) y \(\ce{CH4}\); 1: \(\ce{KBr}\), \(\ce{HF}\) y \(\ce{F2}\); 2: \(\ce{SiO2}\), \(\ce{H2O}\) y \(\ce{CO2}\); 3: \(\ce{Cu}\), \(\ce{I2}\) y \(\ce{HCl}\); 4: \(\ce{MgO}\), \(\ce{NH3}\) y \(\ce{CH4}\))<!-- o -->{{< segun expr="mod(D,5)" >}}<!-- o -->\(\ce{NaCl}\), \(\ce{H2O}\) y \(\ce{CH4}\)<!-- o -->\(\ce{KBr}\), \(\ce{HF}\) y \(\ce{F2}\)<!-- o -->\(\ce{SiO2}\), \(\ce{H2O}\) y \(\ce{CO2}\)<!-- o -->\(\ce{Cu}\), \(\ce{I2}\) y \(\ce{HCl}\)<!-- o -->\(\ce{MgO}\), \(\ce{NH3}\) y \(\ce{CH4}\){{< /segun >}}{{< /segun >}}:

1. Indique el tipo de enlace o de fuerzas que hay que vencer para fundirlas o hervirlas.
2. Ordénelas, razonadamente, de menor a mayor punto de fusión.
3. Justifique cuáles conducen la corriente eléctrica y en qué estado.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="\text{Masas molares (g/mol): NaCl, }58{,}44|\text{KCl, }74{,}55|\text{NaF, }41{,}99|\text{KBr, }119{,}0|\text{LiF, }25{,}94" >}}
{{< segun >}}Con los datos del compuesto que te corresponda según el resto \(r\) de dividir \(C\) entre 5 (energías en kJ/mol; \(\Delta H\)(X(g)) es la energía para obtener un mol de átomos de halógeno gaseosos a partir del halógeno en su estado estándar):<!-- o -->Para el {{< segun expr="mod(C,5)" >}}<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaF}\)<!-- o -->\(\ce{KBr}\)<!-- o -->\(\ce{LiF}\){{< /segun >}} se conocen, en kJ/mol: entalpía de formación, {{< dato expr="pick(mod(C,5),-411,-437,-574,-394,-616)" >}}; sublimación del metal, {{< dato expr="pick(mod(C,5),107,89,107,89,159)" >}}; primera energía de ionización del metal, {{< dato expr="pick(mod(C,5),496,419,496,419,520)" >}}; energía para obtener un mol de átomos gaseosos del halógeno a partir del halógeno en su estado estándar, {{< dato expr="pick(mod(C,5),121,121,79,112,79)" >}}; afinidad electrónica del halógeno, {{< dato expr="pick(mod(C,5),-349,-349,-328,-325,-328)" >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | 0 | 1 | 2 | 3 | 4 |
| :-- | :-: | :-: | :-: | :-: | :-: |
| Compuesto | \(\ce{NaCl}\) | \(\ce{KCl}\) | \(\ce{NaF}\) | \(\ce{KBr}\) | \(\ce{LiF}\) |
| \(\Delta H_f^\circ\) | −411 | −437 | −574 | −394 | −616 |
| \(\Delta H_\text{sub}\)(M) | 107 | 89 | 107 | 89 | 159 |
| \(EI\)(M) | 496 | 419 | 496 | 419 | 520 |
| \(\Delta H\)(X(g)) | 121 | 121 | 79 | 112 | 79 |
| \(AE\)(X) | −349 | −349 | −328 | −325 | −328 |
| Comparar con | \(\ce{KCl}\) | \(\ce{NaCl}\) | \(\ce{NaCl}\) | \(\ce{KCl}\) | \(\ce{NaF}\) |
{{< /segun >}}

1. Dibuje el ciclo de Born-Haber y calcule la energía reticular del compuesto.
2. ¿Qué energía se desprende al formar {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} del compuesto a partir de sus elementos?
3. Justifique si su energía reticular es mayor o menor que la del {{< segun >}}compuesto de la última fila de la tabla<!-- o -->{{< segun expr="mod(C,5)" >}}<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{NaF}\){{< /segun >}}{{< /segun >}}.
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="\text{Energías de enlace (kJ/mol): H–H, }436|\text{Cl–Cl, }243|\text{Br–Br, }193|\text{F–F, }158|\text{H–Cl, }432|\text{H–Br, }366|\text{H–F, }567|\text{masas atómicas: H} = 1|\text{Cl} = 35{,}5|\text{Br} = 79{,}9|\text{F} = 19" >}}
{{< segun >}}Para la reacción del hidrógeno con el halógeno que te corresponda según el resto \(r\) de dividir \(B\) entre 3 (0: cloro; 1: bromo; 2: flúor), todos en estado gaseoso:<!-- o -->Para la reacción, en estado gaseoso, {{< segun expr="mod(B,3)" >}}<!-- o -->\(\ce{H2 + Cl2 -> 2 HCl}\)<!-- o -->\(\ce{H2 + Br2 -> 2 HBr}\)<!-- o -->\(\ce{H2 + F2 -> 2 HF}\){{< /segun >}}:{{< /segun >}}

1. Calcule la entalpía de reacción a partir de las energías de enlace.
2. ¿Qué energía se desprende al formar {{< dato libro="(10 + 5A)" expr="10+5*A" u="g" >}} del haluro de hidrógeno?
3. Justifique cuál de los enlaces H–F, H–Cl y H–Br es más polar y cuál es más largo.
{{< /ent >}}
