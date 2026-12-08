---
title: "Entregable del tema 0: Formulación y cálculos químicos"
description: "Dos cuestiones y dos problemas de formulación y cálculos químicos para entregar: formular y nombrar compuestos inorgánicos, un gas en un recipiente, la preparación de una disolución a partir de un ácido comercial y la caliza con ácido clorhídrico. Los datos y los compuestos salen de las cuatro últimas cifras del DNI de cada alumno."
summary: "Dos cuestiones y dos problemas de formulación y cálculos químicos con datos personalizados: salen de las cuatro últimas cifras del DNI."
date: 2026-12-02
weight: 1                           # el tema 0 no puede llevar weight 0 (Hugo lo trata como «sin peso»)
clase: "entregables"
tema: 0
materia: ["quimica"]
agrupamiento: "individual"
tags: ["formulación inorgánica", "gases ideales", "disoluciones", "estequiometría"]
formato: "Entregable con datos personalizados"
paginas: 2
pdf: "entregable-formulacion-calculos.pdf"
generador: "bajo-peticion"
draft: false
showTableOfContents: false
showTaxonomies: true
---

{{< katex >}}

Dos cuestiones y dos problemas para entregar al terminar el tema. Todos los alumnos resuelven los mismos ejercicios, pero cada uno con **sus propios datos** y, en algunos, sus propios compuestos: salen de las cifras de su DNI, así que los resultados no se pueden copiar.

{{< cifras >}}

{{< ent tipo="cuestion" n="1" >}}
Formule o nombre los siguientes compuestos{{< segun >}}. Cada cifra de tu DNI te indica la fila de su columna en estas tablas:<!-- o -->: *a)* {{< segun expr="A" >}}<!-- o -->Óxido de hierro(III)<!-- o -->Hidruro de calcio<!-- o -->Sulfuro de plomo(II)<!-- o -->Hidróxido de aluminio<!-- o -->Peróxido de sodio<!-- o -->Cloruro de amonio<!-- o -->Dióxido de azufre<!-- o -->Bromuro de hidrógeno<!-- o -->Hidróxido de cobre(II)<!-- o -->Pentaóxido de difósforo{{< /segun >}}; *b)* {{< segun expr="B" >}}<!-- o -->Ácido nítrico<!-- o -->Ácido sulfuroso<!-- o -->Ácido perclórico<!-- o -->Carbonato de calcio<!-- o -->Sulfato de cobre(II)<!-- o -->Nitrito de potasio<!-- o -->Fosfato de sodio<!-- o -->Hipoclorito de sodio<!-- o -->Hidrogenocarbonato de sodio<!-- o -->Permanganato de potasio{{< /segun >}}; *c)* {{< segun expr="C" >}}<!-- o -->\(\ce{MgO}\)<!-- o -->\(\ce{FeCl3}\)<!-- o -->\(\ce{H2S}\)<!-- o -->\(\ce{NaH}\)<!-- o -->\(\ce{CO2}\)<!-- o -->\(\ce{Ni(OH)2}\)<!-- o -->\(\ce{BaO2}\)<!-- o -->\(\ce{NH3}\)<!-- o -->\(\ce{CuBr2}\)<!-- o -->\(\ce{SnO2}\){{< /segun >}}; *d)* {{< segun expr="D" >}}<!-- o -->\(\ce{H2SO4}\)<!-- o -->\(\ce{HClO}\)<!-- o -->\(\ce{HNO2}\)<!-- o -->\(\ce{K2Cr2O7}\)<!-- o -->\(\ce{Na2SO3}\)<!-- o -->\(\ce{KClO3}\)<!-- o -->\(\ce{Ca(NO3)2}\)<!-- o -->\(\ce{FeSO4}\)<!-- o -->\(\ce{KHSO4}\)<!-- o -->\(\ce{H3PO4}\){{< /segun >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| Cifra | Según \(A\) | Según \(B\) |
| :-- | :-: | :-: |
| 0 | Óxido de hierro(III) | Ácido nítrico |
| 1 | Hidruro de calcio | Ácido sulfuroso |
| 2 | Sulfuro de plomo(II) | Ácido perclórico |
| 3 | Hidróxido de aluminio | Carbonato de calcio |
| 4 | Peróxido de sodio | Sulfato de cobre(II) |
| 5 | Cloruro de amonio | Nitrito de potasio |
| 6 | Dióxido de azufre | Fosfato de sodio |
| 7 | Bromuro de hidrógeno | Hipoclorito de sodio |
| 8 | Hidróxido de cobre(II) | Hidrogenocarbonato de sodio |
| 9 | Pentaóxido de difósforo | Permanganato de potasio |

| Cifra | Según \(C\) | Según \(D\) |
| :-- | :-: | :-: |
| 0 | \(\ce{MgO}\) | \(\ce{H2SO4}\) |
| 1 | \(\ce{FeCl3}\) | \(\ce{HClO}\) |
| 2 | \(\ce{H2S}\) | \(\ce{HNO2}\) |
| 3 | \(\ce{NaH}\) | \(\ce{K2Cr2O7}\) |
| 4 | \(\ce{CO2}\) | \(\ce{Na2SO3}\) |
| 5 | \(\ce{Ni(OH)2}\) | \(\ce{KClO3}\) |
| 6 | \(\ce{BaO2}\) | \(\ce{Ca(NO3)2}\) |
| 7 | \(\ce{NH3}\) | \(\ce{FeSO4}\) |
| 8 | \(\ce{CuBr2}\) | \(\ce{KHSO4}\) |
| 9 | \(\ce{SnO2}\) | \(\ce{H3PO4}\) |
{{< /segun >}}
{{< /ent >}}

{{< ent tipo="cuestion" n="2" datos="R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}|\text{masas atómicas: C} = 12|\text{O} = 16|\text{N} = 14|\text{H} = 1" >}}
En un recipiente de {{< dato libro="(2 + A)" expr="2+A" u="L" >}} hay {{< dato libro="(10 + 5B)" expr="10+5*B" u="g" >}} de {{< segun >}}un gas que depende del resto \(r\) de dividir \(D\) entre 4 (0: \(\ce{CO2}\); 1: \(\ce{O2}\); 2: \(\ce{N2}\); 3: \(\ce{CH4}\))<!-- o -->{{< segun expr="mod(D,4)" >}}<!-- o -->dióxido de carbono, \(\ce{CO2}\)<!-- o -->oxígeno, \(\ce{O2}\)<!-- o -->nitrógeno, \(\ce{N2}\)<!-- o -->metano, \(\ce{CH4}\){{< /segun >}}{{< /segun >}} a {{< dato libro="(20 + 10C)" expr="20+10*C" u="°C" >}}. Calcule:

1. Los moles y las moléculas de gas.
2. La presión en el recipiente.
3. El número total de átomos.
{{< /ent >}}

{{< ent tipo="problema" n="1" datos="\text{Masas atómicas: H} = 1|\text{Cl} = 35{,}5|\text{S} = 32{,}1|\text{N} = 14|\text{O} = 16" >}}
Se dispone de {{< segun >}}un ácido comercial que depende del resto \(r\) de dividir \(C\) entre 3:<!-- o -->{{< segun expr="mod(C,3)" >}}<!-- o -->ácido clorhídrico comercial (\(\ce{HCl}\))<!-- o -->ácido sulfúrico comercial (\(\ce{H2SO4}\))<!-- o -->ácido nítrico comercial (\(\ce{HNO3}\)){{< /segun >}} del {{< dato expr="pick(mod(C,3),37,96,65)" u="%" >}} de riqueza en masa y densidad {{< dato expr="pick(mod(C,3),1.19,1.84,1.39)" u="g/mL" >}}.{{< /segun >}}

{{< segun bloque="true" >}}
| \(r\) | 0 | 1 | 2 |
| :-- | :-: | :-: | :-: |
| Ácido | HCl del 37 %, \(d = 1{,}19\) | \(\ce{H2SO4}\) del 96 %, \(d = 1{,}84\) | \(\ce{HNO3}\) del 65 %, \(d = 1{,}39\) |

(riqueza en masa; densidad en g/mL).
{{< /segun >}}

1. Calcule la molaridad y la molalidad del ácido comercial.
2. ¿Qué volumen de ácido comercial hace falta para preparar {{< dato libro="(100 + 50A)" expr="100+50*A" u="mL" >}} de una disolución {{< dato libro="(0{,}5 + 0{,}1B)" expr="0.5+0.1*B" u="M" >}}?
3. Describa cómo se prepararía en el laboratorio y qué material se usaría.
{{< /ent >}}

{{< ent tipo="problema" n="2" datos="R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}|\text{masas atómicas: Ca} = 40{,}1|\text{C} = 12|\text{O} = 16|\text{Cl} = 35{,}5" >}}
Una muestra de {{< dato libro="(10 + 2A)" expr="10+2*A" u="g" >}} de caliza, con un {{< dato libro="(70 + 2B)" expr="70+2*B" u="%" >}} de riqueza en \(\ce{CaCO3}\), se trata con {{< dato libro="(100 + 20C)" expr="100+20*C" u="mL" >}} de ácido clorhídrico {{< dato libro="(1 + 0{,}5r)" expr="1+0.5*mod(D,3)" u="M" >}}{{< segun >}}, donde \(r\) es el resto de dividir \(D\) entre 3{{< /segun >}}:

\[
\ce{CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O}
\]

1. ¿Cuál es el reactivo limitante?
2. ¿Qué volumen de \(\ce{CO2}\) se obtiene, medido a 25 °C y 1 atm?
3. ¿Qué masa de \(\ce{CaCl2}\) se obtiene si el rendimiento es del {{< dato libro="(70 + 3D)" expr="70+3*D" u="%" >}}?
{{< /ent >}}
