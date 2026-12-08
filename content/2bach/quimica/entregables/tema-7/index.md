---
title: "Entregable del tema 7: Ácidos y bases"
description: "Dos cuestiones y dos problemas de ácidos y bases para entregar: hidrólisis de una sal, pares conjugados de Brönsted-Lowry, el pH y el grado de disociación de un ácido débil y una mezcla de ácido y base fuertes. Los datos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de ácidos y bases con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 70
clase: "entregables"
tema: 7
materia: ["quimica"]
agrupamiento: "individual"
tags: ["pH", "Brönsted-Lowry", "hidrólisis", "neutralización"]
formato: "Entregable con datos personalizados"
paginas: 1
pdf: "entregable-acido-base.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en varios ejercicios, sus propias sustancias: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
{{< segun >}}Justifique, escribiendo la reacción que corresponda, si es ácida, básica o neutra una disolución acuosa de la sal que te corresponda según tu cifra \(A\) (0: \(\ce{NaCl}\); 1: \(\ce{CH3COONa}\); 2: \(\ce{NH4Cl}\); 3: \(\ce{KNO3}\); 4: \(\ce{NaCN}\); 5: \(\ce{NH4NO3}\); 6: \(\ce{Na2CO3}\); 7: \(\ce{KCl}\); 8: \(\ce{HCOOK}\); 9: \(\ce{NaF}\)).<!-- o -->Justifique, escribiendo la reacción que corresponda, si una disolución acuosa de {{< segun expr="A" >}}<!-- o -->\(\ce{NaCl}\)<!-- o -->\(\ce{CH3COONa}\)<!-- o -->\(\ce{NH4Cl}\)<!-- o -->\(\ce{KNO3}\)<!-- o -->\(\ce{NaCN}\)<!-- o -->\(\ce{NH4NO3}\)<!-- o -->\(\ce{Na2CO3}\)<!-- o -->\(\ce{KCl}\)<!-- o -->\(\ce{HCOOK}\)<!-- o -->\(\ce{NaF}\){{< /segun >}} es ácida, básica o neutra.{{< /segun >}}
{{< /ent >}}

{{< ent tipo="cuestion" n="2" >}}
Según la teoría de Brönsted-Lowry, justifique si las especies {{< segun >}}que te correspondan según el resto \(r\) de dividir \(B\) entre 5 (0: \(\ce{HCO3-}\), \(\ce{NH3}\) y \(\ce{HCl}\); 1: \(\ce{H2O}\), \(\ce{CN-}\) y \(\ce{HNO3}\); 2: \(\ce{HSO4-}\), \(\ce{F-}\) y \(\ce{NH4+}\); 3: \(\ce{H2PO4-}\), \(\ce{CH3COO-}\) y \(\ce{HClO4}\); 4: \(\ce{HS-}\), \(\ce{CO3^{2-}}\) y \(\ce{HF}\))<!-- o -->{{< segun expr="mod(B,5)" >}}<!-- o -->\(\ce{HCO3-}\), \(\ce{NH3}\) y \(\ce{HCl}\)<!-- o -->\(\ce{H2O}\), \(\ce{CN-}\) y \(\ce{HNO3}\)<!-- o -->\(\ce{HSO4-}\), \(\ce{F-}\) y \(\ce{NH4+}\)<!-- o -->\(\ce{H2PO4-}\), \(\ce{CH3COO-}\) y \(\ce{HClO4}\)<!-- o -->\(\ce{HS-}\), \(\ce{CO3^{2-}}\) y \(\ce{HF}\){{< /segun >}}{{< /segun >}} actúan como ácidos, como bases o como anfóteros, y escriba sus especies conjugadas.
{{< /ent >}}

{{< ent tipo="problema" n="1" >}}
Se prepara una disolución {{< dato libro="(0{,}05 + 0{,}05A)" expr="0.05+0.05*A" u="M" >}} de {{< segun >}}el ácido que te corresponda según el resto \(r\) de dividir \(C\) entre 4 (0: \(\ce{CH3COOH}\), \(K_a = 1{,}8\cdot 10^{-5}\); 1: \(\ce{HNO2}\), \(4{,}5\cdot 10^{-4}\); 2: \(\ce{HF}\), \(6{,}8\cdot 10^{-4}\); 3: \(\ce{HCN}\), \(4{,}9\cdot 10^{-10}\))<!-- o -->{{< segun expr="mod(C,4)" >}}<!-- o -->ácido acético, \(\ce{CH3COOH}\)<!-- o -->ácido nitroso, \(\ce{HNO2}\)<!-- o -->fluoruro de hidrógeno, \(\ce{HF}\)<!-- o -->ácido cianhídrico, \(\ce{HCN}\){{< /segun >}} (\(K_a =\) {{< segun expr="mod(C,4)" >}}<!-- o -->\(1{,}8\cdot 10^{-5}\)<!-- o -->\(4{,}5\cdot 10^{-4}\)<!-- o -->\(6{,}8\cdot 10^{-4}\)<!-- o -->\(4{,}9\cdot 10^{-10}\){{< /segun >}}){{< /segun >}}.

1. Calcule el pH y el grado de disociación.
2. Calcule la concentración de iones \(\ce{OH-}\).
3. ¿Qué volumen de \(\ce{NaOH}\) {{< dato libro="(0{,}1 + 0{,}1B)" expr="0.1+0.1*B" u="M" >}} hace falta para neutralizar {{< dato libro="(20 + 5D)" expr="20+5*D" u="mL" >}} de la disolución del ácido?
{{< /ent >}}

{{< ent tipo="problema" n="2" >}}
Se mezclan {{< dato libro="(20 + 5A)" expr="20+5*A" u="mL" >}} de \(\ce{HCl}\) {{< dato libro="(0{,}10 + 0{,}02B)" expr="0.10+0.02*B" u="M" >}} con {{< dato libro="(10 + 5C)" expr="10+5*C" u="mL" >}} de \(\ce{NaOH}\) {{< dato libro="(0{,}10 + 0{,}02D)" expr="0.10+0.02*D" u="M" >}}. Suponga que los volúmenes son aditivos.

1. Escriba la reacción de neutralización y justifique qué reactivo está en exceso.
2. Calcule el pH de la disolución resultante.
3. ¿Qué volumen de la disolución de \(\ce{NaOH}\) haría falta para neutralizar exactamente el ácido?
{{< /ent >}}
