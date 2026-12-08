---
title: "Tema 10: Reactividad orgánica y polímeros"
description: "Tema 10 de Química de 2º de Bachillerato: tipos de reacciones orgánicas, combustión, sustitución, adición y regla de Markovnikov, eliminación y regla de Saytzeff, esterificación, oxidación de alcoholes, polímeros de adición y de condensación, plásticos y medio ambiente, y cómo lo pregunta la PAU de Andalucía."
summary: "Cómo reacciona cada grupo funcional: combustión, sustitución, adición, eliminación, condensación y redox, y los polímeros, con preguntas de la PAU."
date: 2026-12-01
weight: 100
tema: 10
materia: ["quimica"]
pdf: "apuntes-reactividad-polimeros.pdf"
paginas: 14
tags: ["reacciones orgánicas", "Markovnikov", "esterificación", "polímeros", "plásticos"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque C de la PAU"
  pregunta: "¿Cómo se convierte un gas del petróleo en una bolsa de plástico?"
  texto: "El eteno es un gas que se obtiene del petróleo. Su doble enlace puede abrirse y unirse al de otra molécula, y a otra, hasta formar cadenas de miles de átomos de carbono: el polietileno. Conocer cómo reacciona cada grupo funcional permite transformar unas familias de compuestos en otras y fabricar materiales, medicamentos y combustibles."
  figura: "apertura.svg"
  figura_alt: "Mapa de reacciones entre familias orgánicas: el alquino da alqueno y el alqueno, alcano, por adición de hidrógeno; el alcano da un derivado halogenado con un halógeno y luz; el alqueno y el derivado halogenado se convierten uno en otro por adición de HX y eliminación con KOH en etanol; el alqueno y el alcohol, por adición de agua y deshidratación; el alcohol se oxida a aldehído o cetona y a ácido carboxílico, y el ácido y el alcohol forman un éster."
  cita:
    texto: "La química crea su objeto. Esta facultad creadora, semejante a la del arte mismo, la distingue esencialmente de las ciencias naturales e históricas."
    autor: "Marcellin Berthelot"
    obra: "*La síntesis química*, 1876"
  pau:
    n: 35
    de: 42
    texto: "exámenes de Andalucía desde 2020 piden completar o escribir reacciones orgánicas: adición, eliminación, sustitución, esterificación o combustión."
---

{{< katex >}}

## 10.1 Tipos de reacciones orgánicas

{{< margen nota "Sin mecanismos" >}}En la PAU no se piden los mecanismos (cómo se rompen y se forman los enlaces paso a paso): hay que saber qué productos se forman y de qué tipo es la reacción.{{< /margen >}}

Las reacciones orgánicas ocurren en los **grupos funcionales**: el resto de la cadena suele quedar igual. Por eso compuestos de la misma familia reaccionan de la misma forma, y basta con aprender unos pocos tipos de reacciones:

| Tipo | Qué ocurre |
| :--- | :--- |
| Combustión | el compuesto arde con \(\ce{O2}\) y da \(\ce{CO2}\) y \(\ce{H2O}\)<br><small>\(\ce{CH4 + 2 O2 -> CO2 + 2 H2O}\)</small> |
| Sustitución | un átomo o grupo se cambia por otro<br><small>\(\ce{CH4 + Cl2 -> CH3Cl + HCl}\)</small> |
| Adición | se rompe un enlace \(\pi\) y se unen átomos a los dos carbonos<br><small>\(\ce{CH2=CH2 + H2 -> CH3CH3}\)</small> |
| Eliminación | se quitan átomos de dos carbonos vecinos y se forma un enlace doble<br><small>\(\ce{CH3CH2OH -> CH2=CH2 + H2O}\)</small> |
| Condensación | dos moléculas se unen y se libera otra pequeña (agua)<br><small>ácido + alcohol → éster + agua</small> |
| Redox | cambia el número de oxidación del carbono<br><small>alcohol → aldehído → ácido</small> |

{{< margen error >}}Confundir adición y sustitución. En la adición se obtiene *un solo* producto; en la sustitución, dos (el orgánico y otro como \(\ce{HCl}\) o <span class="nw">\(\ce{H2O}\)).</span>{{< /margen >}}

Adición y eliminación son opuestas: la adición de agua a un alqueno da un alcohol, y la eliminación de agua de un alcohol da un alqueno. El mapa de la apertura resume cómo se pasa de unas familias a otras.

## 10.2 Combustión

{{< margen pau >}}Combustión: P4 d), P17 a), P18 a), P20 c), P25 y P26 c).{{< /margen >}}

Todos los compuestos orgánicos arden. En la **combustión completa**, con suficiente oxígeno, el carbono pasa a \(\ce{CO2}\) y el hidrógeno a <span class="nw">\(\ce{H2O}\).</span> Si falta oxígeno, la combustión es incompleta y se forman también <span class="nw">\(\ce{CO}\),</span> muy tóxico, y carbono (hollín).

{{< margen >}}La combustión es una reacción redox: el carbono se oxida (en el metano pasa de −4 a +4) y el oxígeno se reduce.{{< /margen >}}

Se ajusta en este orden: primero el carbono, después el hidrógeno y al final el oxígeno. Si el \(\ce{O2}\) sale con coeficiente fraccionario, se multiplica todo por 2.

{{< resuelto "10.1" "Ajustar combustiones" >}}
Escribe y ajusta la combustión del etanol y del benceno.
<!-- resolucion -->
Etanol: 2 C dan 2 <span class="nw">\(\ce{CO2}\);</span> 6 H dan 3 <span class="nw">\(\ce{H2O}\).</span> A la derecha hay 7 O; el etanol aporta 1, así que hacen falta 6 O, 3 <span class="nw">\(\ce{O2}\):</span>

\[
\ce{CH3CH2OH + 3 O2 -> 2 CO2 + 3 H2O}
\]

Benceno: <span class="nw">\(\ce{C6H6 + 15/2 O2 -> 6 CO2 + 3 H2O}\);</span> multiplicando por 2:

\[
\ce{2 C6H6 + 15 O2 -> 12 CO2 + 6 H2O}
\]
{{< /resuelto >}}

{{< margen error >}}Olvidar el oxígeno que ya tiene la molécula (en el etanol, uno) al contar los O.{{< /margen >}}

## 10.3 Reacciones de sustitución

{{< margen pau >}}Sustitución: P13 a), P14 b), P15 b), P17 c), P18 c) y P19.{{< /margen >}}

**Halogenación de alcanos.** Los alcanos son poco reactivos, pero con luz ultravioleta o calor reaccionan con el cloro o el bromo: un hidrógeno se sustituye por un halógeno.

\[
\ce{CH3CH3 + Cl2 ->[\text{luz}] CH3CH2Cl + HCl}
\]

{{< margen >}}En la PAU basta con escribir uno de los productos e indicar que se forma una mezcla.{{< /margen >}}

Si hay hidrógenos distintos, se forma una mezcla: el propano da 1-cloropropano y 2-cloropropano.

**Sustitución aromática.** El anillo del benceno es muy estable: no da reacciones de adición, sino de sustitución, en las que un H se cambia por otro grupo y el anillo se conserva.

- **Halogenación**, con un catalizador <span class="nw">(\(\ce{FeCl3}\),</span> \(\ce{FeBr3}\) o <span class="nw">\(\ce{AlCl3}\)):</span> <span class="nw">\(\ce{C6H6 + Cl2 ->[FeCl3] C6H5Cl + HCl}\)</span> (clorobenceno).
- **Nitración**, con ácido nítrico y ácido sulfúrico concentrados: <span class="nw">\(\ce{C6H6 + HNO3 ->[H2SO4] C6H5NO2 + H2O}\)</span> (nitrobenceno).

**Sustitución en alcoholes y derivados halogenados.** Un alcohol reacciona con un haluro de hidrógeno y da un derivado halogenado: <span class="nw">\(\ce{CH3CH2OH + HBr -> CH3CH2Br + H2O}\).</span> Al revés, un derivado halogenado con una base **en disolución acuosa** da un alcohol:

\[
\ce{CH3CH2Br + KOH ->[\text{agua}] CH3CH2OH + KBr}
\]

## 10.4 Reacciones de adición

{{< margen pau >}}Adición: P1 a P12, P13 c), P14 a), P15 a), P16 c), P24 b) y P26 a).{{< /margen >}}

Son las reacciones típicas de los **alquenos y alquinos**: el enlace \(\pi\) se rompe y se une un átomo o grupo a cada uno de los dos carbonos.

| Reactivo | Producto y ejemplo |
| :--- | :--- |
| \(\ce{H2}\) (Ni, Pt o Pd) | alcano<br><small>\(\ce{CH3CH=CH2 + H2 -> CH3CH2CH3}\)</small> |
| \(\ce{X2}\) <span class="nw">(\(\ce{Cl2}\),</span> <span class="nw">\(\ce{Br2}\))</span> | dihalogenuro vecinal<br><small>\(\ce{CH3CH=CH2 + Br2 -> CH3CHBrCH2Br}\)</small> |
| \(\ce{HX}\) <span class="nw">(\(\ce{HCl}\),</span> <span class="nw">\(\ce{HBr}\))</span> | derivado halogenado<br><small>\(\ce{CH3CH=CH2 + HBr -> CH3CHBrCH3}\)</small> |
| \(\ce{H2O}\) (medio ácido) | alcohol<br><small>\(\ce{CH3CH=CH2 + H2O ->[H+] CH3CH(OH)CH3}\)</small> |

### La regla de Markovnikov

{{< margen error >}}Aplicar la regla al revés y escribir 1-bromopropano como producto principal del propeno con HBr.{{< /margen >}}

Cuando se adiciona \(\ce{HX}\) o \(\ce{H2O}\) a un alqueno asimétrico, pueden formarse dos productos. Se forma mayoritariamente uno, según la regla de Markovnikov:

{{< clave "Regla de Markovnikov" >}}
En la adición de \(\ce{HX}\) o de \(\ce{H2O}\) a un doble enlace, **el hidrógeno se une al carbono que ya tenía más hidrógenos** y el halógeno o el <span class="nw">\(\ce{-OH}\),</span> al que tenía menos.
{{< /clave >}}

Así, el propeno con \(\ce{HBr}\) da 2-bromopropano y con agua, propan-2-ol. Si el alqueno es simétrico (but-2-eno), los dos carbonos son equivalentes y solo hay un producto.

{{< margen >}}Conexión con el tema 9: la adición de HBr al but-1-eno da 2-bromobutano, que tiene un carbono quiral; la del propeno da 2-bromopropano, que no lo tiene.{{< /margen >}}

{{< resuelto "10.2" "Adiciones al but-1-eno" >}}
Escribe el producto mayoritario de la reacción del but-1-eno con: *a)* <span class="nw">\(\ce{H2}\);</span> *b)* <span class="nw">\(\ce{Cl2}\);</span> *c)* <span class="nw">\(\ce{HCl}\);</span> *d)* \(\ce{H2O}\) en medio ácido.
<!-- resolucion -->
*a)* Butano y *b)* 1,2-diclorobutano:

\[
\begin{aligned}
&\ce{CH2=CHCH2CH3 + H2 -> CH3CH2CH2CH3}\\
&\ce{CH2=CHCH2CH3 + Cl2 -> CH2ClCHClCH2CH3}
\end{aligned}
\]

*c)* El H va al C1 <span class="nw">(\(\ce{CH2=}\),</span> con dos H): <span class="nw">\(\ce{CH3CHClCH2CH3}\),</span> 2-clorobutano.

*d)* <span class="nw">\(\ce{CH3CH(OH)CH2CH3}\),</span> butan-2-ol.
{{< /resuelto >}}

### Adición a alquinos

Los alquinos tienen dos enlaces <span class="nw">\(\pi\),</span> así que pueden adicionar **uno o dos moles** de reactivo. Con un mol se obtiene un alqueno; con dos, un compuesto saturado: el etino con un mol de \(\ce{H2}\) da eteno y con dos, etano. También se cumple la regla de Markovnikov:

\[
\begin{aligned}
\text{1 mol de HCl:}\quad & \ce{CH#CCH2CH3 + HCl -> CH2=CClCH2CH3}\\
\text{2 mol de HCl:}\quad & \ce{CH#CCH2CH3 + 2 HCl -> CH3CCl2CH2CH3}
\end{aligned}
\]

## 10.5 Reacciones de eliminación

{{< margen pau >}}Eliminación: P13 b), P15 c), P16 b), P17 b), P18 b), P20 b), P21, P23, P24 a) y P28.{{< /margen >}}

En una eliminación se quitan átomos de dos carbonos vecinos y entre ellos se forma un doble enlace. Es la reacción contraria a la adición.

**Deshidratación de alcoholes.** Al calentar un alcohol con ácido sulfúrico concentrado, pierde una molécula de agua y da un alqueno:

\[
\ce{CH3CH2OH ->[\ce{H2SO4}\text{, calor}] CH2=CH2 + H2O}
\]

**Deshidrohalogenación.** Un derivado halogenado calentado con una base fuerte **disuelta en etanol** pierde \(\ce{HX}\) y da un alqueno:

\[
\ce{CH3CHBrCH3 + KOH ->[\text{etanol}] CH2=CHCH3 + KBr + H2O}
\]

{{< margen error >}}Olvidar que el disolvente cambia el producto. Con \(\ce{KOH}\) en agua, sustitución (alcohol); con \(\ce{KOH}\) en etanol y calor, eliminación (alqueno).{{< /margen >}}

{{< clave "Regla de Saytzeff" >}}
Si el doble enlace puede formarse hacia dos lados, el producto mayoritario es el **alqueno más sustituido**: el hidrógeno se elimina del carbono vecino que tiene menos hidrógenos.
{{< /clave >}}

{{< resuelto "10.3" "Deshidratación del butan-2-ol" >}}
¿Qué productos se obtienen al deshidratar el butan-2-ol? ¿Cuál es el mayoritario?
<!-- resolucion -->
El \(\ce{-OH}\) está en el C2. El H puede eliminarse del C1 (but-1-eno) o del C3 (but-2-eno). Según Saytzeff, el mayoritario es el **but-2-eno**, más sustituido:

\[
\ce{CH3CH(OH)CH2CH3 ->[\ce{H2SO4}\text{, calor}] CH3CH=CHCH3 + H2O}
\]
{{< /resuelto >}}

{{< margen >}}El but-2-eno tiene isomería geométrica: en realidad se obtiene una mezcla de cis- y trans-but-2-eno.{{< /margen >}}

## 10.6 Reacciones de condensación

{{< margen pau >}}Esterificación: P14 c), P16 a), P22 y P24 c).{{< /margen >}}

En una condensación se unen dos moléculas y se libera otra más pequeña, normalmente agua.

**Esterificación.** Un ácido carboxílico y un alcohol, calentados con un ácido como catalizador, dan un éster y agua. Es un **equilibrio** (tema 6):

\[
\ce{CH3COOH + CH3CH2OH <=> CH3COOCH2CH3 + H2O}
\]

{{< margen >}}La reacción inversa, la hidrólisis del éster, en medio básico se llama **saponificación**: los aceites y grasas, que son ésteres, dan con sosa los jabones.{{< /margen >}}

El \(\ce{-OH}\) del ácido y el H del alcohol forman el agua; el resto se une por el grupo éster <span class="nw">\(\ce{-COO-}\).</span>

**Formación de amidas.** Un ácido carboxílico y una amina dan una amida y agua:

\[
\ce{CH3COOH + CH3NH2 -> CH3CONHCH3 + H2O}
\]

Es el enlace que une los aminoácidos en las proteínas (**enlace peptídico**) y el que forma el nailon.

{{< resuelto "10.4" "Ésteres" >}}
*a)* Escribe la reacción del ácido etanoico con propan-1-ol. *b)* ¿Qué ácido y qué alcohol forman el metanoato de etilo?
<!-- resolucion -->
*a)* Se forma etanoato de propilo:

\[
\ce{CH3COOH + CH3CH2CH2OH <=> CH3COOCH2CH2CH3 + H2O}
\]

*b)* El «metanoato» viene del ácido metanoico y el «etilo», del etanol:

\[
\ce{HCOOH + CH3CH2OH <=> HCOOCH2CH3 + H2O}
\]
{{< /resuelto >}}

## 10.7 Reacciones redox

{{< margen pau >}}Oxidación de alcoholes: P27.{{< /margen >}}

En química orgánica, **oxidar** un compuesto suele ser añadirle oxígeno o quitarle hidrógeno; **reducirlo**, lo contrario. Los oxidantes habituales son el \(\ce{KMnO4}\) o el \(\ce{K2Cr2O7}\) en medio ácido (tema 8).

{{< clave "Oxidación de alcoholes" >}}
Alcohol **primario** → aldehído → ácido carboxílico.

Alcohol **secundario** → cetona.

Alcohol **terciario**: no se oxida (su carbono no tiene H).
{{< /clave >}}

{{< margen >}}La oxidación del etanol a ácido etanoico es la que convierte el vino en vinagre.{{< /margen >}}

\[
\begin{aligned}
\text{primario:}\quad & \ce{CH3CH2OH ->[\text{oxidación}] CH3CHO ->[\text{oxidación}] CH3COOH}\\
\text{secundario:}\quad & \ce{CH3CH(OH)CH3 ->[\text{oxidación}] CH3COCH3}
\end{aligned}
\]

La **reducción** es el proceso inverso: con \(\ce{H2}\) y un catalizador, un aldehído da un alcohol primario y una cetona, un alcohol secundario. La combustión también es una reacción redox.

{{< margen nota "Ejemplo 10.5" >}}Para obtener propanal se oxida el alcohol primario propan-1-ol, <span class="nw">\(\ce{CH3CH2CH2OH}\),</span> con un oxidante suave para que no siga hasta ácido propanoico; para la propanona, el secundario propan-2-ol. El metilpropan-2-ol es terciario: no se oxida.{{< /margen >}}

## 10.8 Polímeros

Un **polímero** es una macromolécula formada por la unión de muchas moléculas pequeñas, los **monómeros**. El número de monómeros que se unen es el **grado de polimerización**, <span class="nw">\(n\);</span> la masa molar del polímero es, aproximadamente, \(n\) veces la del monómero.

{{< margen nota "Naturales y sintéticos" >}}Son polímeros naturales la celulosa y el almidón (de glucosa), las proteínas (de aminoácidos), el ADN (de nucleótidos) y el caucho natural.{{< /margen >}}

Los polímeros pueden ser **naturales** o **sintéticos**. Los sintéticos, los plásticos, se fabrican sobre todo a partir del petróleo y se obtienen por dos tipos de reacciones.

### Polimerización por adición

Los monómeros tienen un **doble enlace**. Al abrirse, cada monómero se une a los vecinos y la cadena crece sin perder ningún átomo:

{{< figura src="polietileno.svg" alt="Tres moléculas de eteno, CH2=CH2, se unen por adición en una cadena larga de grupos CH2, el polietileno, que se escribe como [–CH2–CH2–] repetido n veces." ancho="460" pie="Polimerización del eteno. La unidad que se repite tiene los mismos átomos que el monómero, pero sin el doble enlace." >}}

| Polímero | Monómero y unidad que se repite |
| :--- | :--- |
| Polietileno (PE)<br><small>bolsas, envases, film</small> | eteno, \(\ce{CH2=CH2}\)<br><small>\(\ce{-CH2-CH2-}\)</small> |
| Polipropileno (PP)<br><small>tapones, envases, fibras</small> | propeno, \(\ce{CH2=CHCH3}\)<br><small>\(\ce{-CH2-CH(CH3)-}\)</small> |
| Policloruro de vinilo (PVC)<br><small>tuberías, ventanas, cables</small> | cloroeteno, \(\ce{CH2=CHCl}\)<br><small>\(\ce{-CH2-CHCl-}\)</small> |
| Poliestireno (PS)<br><small>vasos, embalajes</small> | feniletileno, \(\ce{CH2=CHC6H5}\)<br><small>\(\ce{-CH2-CH(C6H5)-}\)</small> |
| Teflón (PTFE)<br><small>sartenes antiadherentes</small> | tetrafluoroeteno, \(\ce{CF2=CF2}\)<br><small>\(\ce{-CF2-CF2-}\)</small> |

### Polimerización por condensación

{{< margen nota "Nailon" >}}Fue la primera fibra totalmente sintética. Se presentó en 1938 y sus primeros usos fueron los cepillos de dientes y las medias.{{< /margen >}}

Los monómeros tienen **dos grupos funcionales** cada uno y, al unirse, liberan una molécula pequeña, casi siempre agua. Son reacciones de esterificación o de formación de amidas repetidas miles de veces:

- **Poliésteres**: un diácido y un dialcohol. El más conocido es el **PET** (de las botellas de agua y de muchas fibras textiles), del ácido tereftálico y el etano-1,2-diol.
- **Poliamidas**: un diácido y una diamina. El **nailon 6,6** se obtiene del ácido hexanodioico y la hexano-1,6-diamina:

\[
\begin{aligned}
&n\,\ce{HOOC(CH2)4COOH} + n\,\ce{H2N(CH2)6NH2} \longrightarrow\\
&\quad \Big[\ce{-CO(CH2)4CO-NH(CH2)6NH-}\Big]_n + 2n\,\ce{H2O}
\end{aligned}
\]

### Propiedades y problemas ambientales

{{< margen >}}Códigos de reciclado: 1 PET, 2 PEAD (polietileno de alta densidad), 3 PVC, 4 PEBD (de baja densidad), 5 PP, 6 PS, 7 otros.{{< /margen >}}

Según cómo se comportan con el calor, los plásticos son:

- **Termoplásticos**: se ablandan al calentarlos y se pueden moldear de nuevo. Son la mayoría (PE, PP, PVC, PS, PET) y se reciclan con facilidad.
- **Termoestables**: al calentarlos no se funden, sino que se descomponen (baquelita, resinas epoxi).
- **Elastómeros**: se deforman y recuperan su forma (caucho, neopreno).

{{< margen error >}}Pensar que todos los plásticos se pueden reciclar igual. Los termoestables no se pueden volver a fundir y moldear.{{< /margen >}}

Los plásticos son baratos, ligeros y duraderos, pero esa misma durabilidad es su problema: la mayoría **no son biodegradables**, se acumulan en vertederos y en el mar y se rompen en **microplásticos**, que entran en las cadenas alimentarias. Las soluciones pasan por reducir su uso, reutilizarlos, reciclarlos (mecánica o químicamente) o aprovechar su energía, y por desarrollar **bioplásticos**, como el ácido poliláctico (PLA), que se obtiene de recursos renovables.

**Otros compuestos de interés.** Muchos medicamentos son compuestos orgánicos con varios grupos funcionales que se fabrican con las reacciones de este tema. Por ejemplo, el ácido acetilsalicílico (la aspirina) es un éster que se obtiene a partir del grupo \(\ce{-OH}\) del ácido salicílico.

## Así lo pregunta la PAU {.pau}

Seis de las 28 preguntas de reacciones orgánicas de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Pregunta 4A b)" >}}
Complete la reacción e indique de qué tipo es: <span class="nw">\(\ce{CH3CH2CH=CH2 + HBr ->}\)</span>
<!-- solucion -->
Adición. Por la regla de Markovnikov, el H va al C1, que tiene dos H:

\[
\ce{CH3CH2CH=CH2 + HBr -> CH3CH2CHBrCH3}
\]

Se forma 2-bromobutano.
{{< /pau >}}

{{< pau n="6" ref="Julio 2024 · Titular" apartado="Pregunta B6" >}}
Escriba las siguientes reacciones: *a)* \(\ce{CH3CH=CH2}\) con \(\ce{Cl2}\) *b)* \(\ce{CH#CH}\) con 1 mol de \(\ce{HBr}\) *c)* \(\ce{CH3CH=CHCH3}\) con <span class="nw">\(\ce{H2}\).</span>
<!-- solucion -->
*a)* 1,2-Dicloropropano; *b)* bromoeteno; *c)* butano:

\[
\begin{aligned}
\textit{a)}\ \ & \ce{CH3CH=CH2 + Cl2 -> CH3CHClCH2Cl}\\
\textit{b)}\ \ & \ce{CH#CH + HBr -> CH2=CHBr}\\
\textit{c)}\ \ & \ce{CH3CH=CHCH3 + H2 -> CH3CH2CH2CH3}
\end{aligned}
\]
{{< /pau >}}

{{< pau n="9" ref="Septiembre 2020 · Titular" apartado="Pregunta B6" >}}
Dado el compuesto <span class="nw">\(\ce{CH3CH=CHCH3}\),</span> justifique, utilizando las reacciones correspondientes, si las siguientes afirmaciones son verdaderas o falsas: *a)* El compuesto reacciona con \(\ce{H2O}\) en medio ácido para dar dos compuestos isómeros geométricos. *b)* El compuesto reacciona con \(\ce{HBr}\) para dar un compuesto que presenta isomería óptica. *c)* El compuesto reacciona con \(\ce{H2}\) para dar un alquino.
<!-- solucion -->
*a)* Falsa: da un solo compuesto, el butan-2-ol, sin doble enlace ni isomería geométrica:

\[
\ce{CH3CH=CHCH3 + H2O ->[H+] CH3CH(OH)CH2CH3}
\]

*b)* Verdadera: da 2-bromobutano, <span class="nw">\(\ce{CH3}\mathrm{C}^{*}\ce{HBrCH2CH3}\),</span> con un carbono quiral. *c)* Falsa: la adición de \(\ce{H2}\) da butano, un alcano.
{{< /pau >}}

{{< pau n="16" ref="Junio 2024 · Suplente" apartado="Pregunta B4" >}}
Indique los productos que se obtienen en cada una de las siguientes reacciones, especificando el tipo de reacción: *a)* <span class="nw">\(\ce{CH3CH2COOH + CH3OH ->[H+]}\)</span> *b)* <span class="nw">\(\ce{CH3CH2CHClCH3 ->[\ce{KOH}\text{/etanol}]}\)</span> *c)* <span class="nw">\(\ce{CH3CH=CH2 + H2O ->[H+]}\)</span>
<!-- solucion -->
*a)* <span class="nw">\(\ce{CH3CH2COOCH3 + H2O}\),</span> propanoato de metilo: condensación (esterificación). *b)* <span class="nw">\(\ce{CH3CH=CHCH3 + KCl + H2O}\),</span> but-2-eno (Saytzeff): eliminación. *c)* <span class="nw">\(\ce{CH3CH(OH)CH3}\),</span> propan-2-ol (Markovnikov): adición.
{{< /pau >}}

{{< pau n="17" ref="Junio 2022 · Reserva" apartado="Pregunta B6" >}}
Complete las siguientes reacciones e indique el tipo al que pertenecen: *a)* <span class="nw">\(\ce{CH3-CH2-CH2-CH3 + O2 ->}\)</span> *b)* <span class="nw">\(\ce{CH3-CH2OH + H2SO4 ->[\text{calor}]}\)</span> *c)* \(\ce{C6H6}\) (benceno) + <span class="nw">\(\ce{HNO3 ->[H2SO4]}\)</span>
<!-- solucion -->
*a)* Combustión: <span class="nw">\(\ce{2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O}\).</span> *b)* Eliminación (deshidratación): <span class="nw">\(\ce{CH3CH2OH -> CH2=CH2 + H2O}\).</span> *c)* Sustitución (nitración): <span class="nw">\(\ce{C6H6 + HNO3 -> C6H5NO2 + H2O}\).</span>
{{< /pau >}}

{{< pau n="23" ref="Julio 2025 · Titular" apartado="Pregunta 4B b)" >}}
Dados los compuestos: (1) \(\ce{CH3CH(OH)CH2CH2CH3}\) y (2) <span class="nw">\(\ce{CH3CH2CH2CH2CH2OH}\).</span> […] *b)* Identifique cuál de los compuestos se deshidrata con \(\ce{H2SO4}\) y calor para formar un producto con isomería geométrica. Dibuje los isómeros geométricos.
<!-- solucion -->
El (1): por la regla de Saytzeff da pent-2-eno, <span class="nw">\(\ce{CH3CH=CHCH2CH3}\),</span> en el que cada carbono del doble enlace tiene dos sustituyentes distintos. En el cis-pent-2-eno el \(\ce{CH3}\) y el \(\ce{CH2CH3}\) quedan al mismo lado del doble enlace; en el trans, en lados opuestos. El (2) solo puede dar pent-1-eno, con un doble enlace terminal.
{{< /pau >}}

Las 28 preguntas de la PAU, 18 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Combustión**

Compuesto + \(\ce{O2}\) → \(\ce{CO2}\) + <span class="nw">\(\ce{H2O}\).</span> Ajustar C, luego H, luego O.

**Sustitución**

Alcano + \(\ce{X2}\) (luz) → derivado halogenado + HX. Benceno: halogenación \(\ce{(FeCl3)}\) y nitración <span class="nw">\(\ce{(HNO3/H2SO4)}\).</span> R–X + KOH en agua → alcohol.

**Adición**

Alquenos y alquinos: \(\ce{H2}\) → alcano; \(\ce{X2}\) → dihalogenuro; HX → derivado halogenado; \(\ce{H2O}\) <span class="nw">(\(\ce{H+}\))</span> → alcohol.

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Markovnikov</p><p>El H se une al carbono que ya tenía más H.</p></div>
<!-- columna -->
**Eliminación**

Alcohol + <span class="nw">\(\ce{H2SO4}\),</span> calor → alqueno + <span class="nw">\(\ce{H2O}\).</span> R–X + KOH en etanol → alqueno. Saytzeff: el alqueno más sustituido.

**Condensación**

Ácido + alcohol ⇌ éster + agua. Ácido + amina → amida + agua.

**Redox**

Alcohol primario → aldehído → ácido. Secundario → cetona. Terciario: no se oxida.

**Polímeros**

Adición: monómeros con doble enlace (PE, PP, PVC, PS, teflón). Condensación: dos grupos funcionales, se libera agua (PET, nailon).

**Ideas que suelen preguntar**

- La adición da un solo producto.
- KOH en agua: sustitución; en etanol: eliminación.
- El benceno da sustitución, no adición.
{{< /resumen >}}
