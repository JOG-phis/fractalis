---
title: "Tema 4: Termodinámica química"
description: "Tema 4 de Química de 2º de Bachillerato: primer principio, entalpía, ecuaciones termoquímicas, ley de Hess, entalpías de formación y energías de enlace, entropía, energía de Gibbs, espontaneidad y cómo lo pregunta la PAU de Andalucía."
summary: "Entalpía, ley de Hess, entropía y energía de Gibbs: cuándo una reacción libera calor y cuándo es espontánea, con ejercicios de la PAU."
date: 2026-12-01
weight: 40
tema: 4
materia: ["quimica"]
pdf: "apuntes-termodinamica.pdf"
paginas: 17
tags: ["entalpía", "ley de Hess", "entropía", "energía de Gibbs", "espontaneidad"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "Si para fundir el hielo hay que darle energía, ¿por qué un cubito se funde solo encima de la mesa?"
  texto: "Porque lo que decide si un proceso ocurre por sí solo no es únicamente la energía. Las reacciones liberan o absorben calor (la entalpía), pero también cambian el desorden de la materia (la entropía). La energía de Gibbs combina las dos y, con la temperatura, dice si un proceso es espontáneo."
  figura: "apertura.svg"
  figura_alt: "Diagrama de entalpía de la combustión del metano: el nivel de CH4(g) + 2 O2(g) está arriba y el de CO2(g) + 2 H2O(l), abajo; una flecha hacia abajo indica ΔH = −890 kJ: la energía química se libera como calor."
  cita:
    texto: "La energía del universo es constante. La entropía del universo tiende a un máximo."
    autor: "Rudolf Clausius"
    obra: "1865"
  pau:
    n: 13
    de: 18
    texto: "exámenes desde 2024, cuando volvió al temario, tienen una cuestión o un problema de este tema: espontaneidad, entalpías de reacción o energía de Gibbs."
---

{{< katex >}}

## 4.1 Sistemas, energía y primer principio

La **termodinámica** estudia los intercambios de energía. En química sirve para saber cuánta energía libera o absorbe una reacción y si ocurrirá por sí sola.

### Sistema y entorno

El **sistema** es la parte del universo que estudiamos (por ejemplo, los reactivos y productos de una reacción); el **entorno** es todo lo demás. Según lo que intercambian:

- **Abierto**: intercambia materia y energía (un vaso de agua caliente).
- **Cerrado**: intercambia energía, pero no materia (una botella tapada).
- **Aislado**: no intercambia ni materia ni energía (un termo ideal).

{{< margen nota "Funciones de estado" >}}<span class="nw">\(U\),</span> <span class="nw">\(H\),</span> \(S\) y \(G\) lo son. El calor y el trabajo no: dependen de cómo se hace el proceso.{{< /margen >}}

El estado de un sistema se describe con **variables de estado**: presión, volumen, temperatura, composición. Una **función de estado** es una magnitud cuyo valor solo depende del estado del sistema, no de cómo ha llegado a él: su variación entre dos estados es siempre la misma, sea cual sea el camino.

### El primer principio

La **energía interna**, <span class="nw">\(U\),</span> es la suma de todas las energías de las partículas del sistema: cinética, de enlace, de interacción… No se puede medir su valor absoluto, pero sí su variación. El sistema puede cambiar su energía interna intercambiando **calor**, <span class="nw">\(Q\),</span> y **trabajo**, <span class="nw">\(W\),</span> con el entorno:

{{< formula >}}\Delta U = Q + W{{< /formula >}}

Es el **primer principio de la termodinámica**: la energía no se crea ni se destruye, solo se transfiere.

{{< figura src="signos.svg" alt="Un recuadro, el sistema, rodeado por el entorno. Las flechas de calor y trabajo que entran en el sistema llevan Q > 0 y W > 0; las que salen, Q < 0 y W < 0." ancho="300" pie="Criterio de signos de la IUPAC: el calor y el trabajo son positivos cuando los recibe el sistema y negativos cuando los cede." >}}

{{< margen >}}Algunos libros usan <span class="nw">\(\Delta U = Q - W\),</span> con el trabajo positivo cuando lo hace el sistema. La física es la misma; cambia solo el convenio.{{< /margen >}}

**Trabajo de expansión.** En las reacciones, el trabajo suele ser el que hace un gas al expandirse contra la presión exterior. A presión constante:

{{< formula >}}W = -p\,\Delta V{{< /formula >}}

{{< margen nota "Ejemplo 4.1" >}}Un gas absorbe 500 J de calor y se expande a \(1{,}0\cdot 10^{5}\) Pa de 2,0 a 4,0 L: \(W = -p\,\Delta V = -200\ \mathrm{J}\) y <span class="nw">\(\Delta U = 500 - 200 = +300\ \mathrm{J}\).</span> Pasa siempre el volumen a m³.{{< /margen >}}

Si el sistema se expande <span class="nw">\((\Delta V > 0)\),</span> hace trabajo sobre el entorno y <span class="nw">\(W < 0\);</span> si se comprime, lo recibe y <span class="nw">\(W > 0\).</span>

## 4.2 El calor de reacción: la entalpía

### Calor a volumen y a presión constante

- Si la reacción se hace a **volumen constante** (en un recipiente cerrado y rígido), no hay trabajo de expansión y todo el intercambio es calor: <span class="nw">\(Q_V = \Delta U\).</span>
- La mayoría de las reacciones se hacen a **presión constante**, en recipientes abiertos. El calor intercambiado se llama **entalpía**, <span class="nw">\(H = U + pV\):</span> <span class="nw">\(Q_p = \Delta H\).</span>

{{< margen pau >}}Relación entre \(Q_p\) y <span class="nw">\(Q_V\):</span> P4 b), P10, P11 a), P15 c), P18 a) y P19 b).{{< /margen >}}

Las dos solo se diferencian en el trabajo de expansión, que es apreciable cuando en la reacción cambia el número de moles de gas. Para gases ideales:

{{< formula >}}\Delta H = \Delta U + \Delta n\,R\,T{{< /formula >}}

donde \(\Delta n\) es la variación del número de moles **de gas** (productos menos reactivos). Si <span class="nw">\(\Delta n = 0\),</span> los dos calores coinciden.

{{< margen >}}Cuidado con las unidades: \(R\,T\) sale en J y \(\Delta H\) suele estar en kJ.{{< /margen >}}

{{< resuelto "4.2" "Calor a volumen constante" >}}
La entalpía de combustión del monóxido de carbono a 25 °C es −283,0 kJ/mol: <span class="nw">\(\ce{CO(g) + 1/2 O2(g) -> CO2(g)}\).</span> Calcula el calor de reacción a volumen constante. Dato: <span class="nw">\(R = 8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}\).</span>
<!-- resolucion -->
De gases hay 1,5 mol de reactivos y 1 mol de productos: <span class="nw">\(\Delta n = 1 - 1{,}5 = -0{,}5\).</span> Despejando <span class="nw">\(\Delta U\):</span>

\[
\begin{aligned}
Q_V = \Delta U &= \Delta H - \Delta n\,R\,T\\
&= -283{,}0 - (-0{,}5) \cdot 8{,}31\cdot 10^{-3} \cdot 298\\
&= -281{,}8\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]

A volumen constante se desprende algo menos calor: a presión constante, el entorno comprime el sistema y aporta un poco de energía.
{{< /resuelto >}}

### Reacciones exotérmicas y endotérmicas

{{< margen nota "Por qué hay calor de reacción" >}}Al reaccionar se rompen unos enlaces (hay que aportar energía) y se forman otros (se libera). El balance es <span class="nw">\(\Delta H\).</span>{{< /margen >}}

Si la reacción **desprende** calor, la entalpía de los productos es menor que la de los reactivos: <span class="nw">\(\Delta H < 0\),</span> reacción **exotérmica**. Si lo **absorbe**, <span class="nw">\(\Delta H > 0\),</span> reacción **endotérmica**.

{{< figura src="diagramas.svg" alt="Dos diagramas entálpicos: en el de la reacción exotérmica, los productos están por debajo de los reactivos (ΔH < 0); en el de la endotérmica, por encima (ΔH > 0)." ancho="320" pie="Diagramas entálpicos. En una reacción exotérmica los productos tienen menos entalpía que los reactivos; en una endotérmica, más." >}}

### Ecuaciones termoquímicas

Una **ecuación termoquímica** es la ecuación ajustada con el estado físico de cada sustancia y su <span class="nw">\(\Delta H\):</span>

\[
\ce{CH4(g) + 2 O2(g) -> CO2(g) + 2 H2O(l)} \qquad \Delta H^\circ = -890{,}3\ \mathrm{kJ}
\]

{{< margen error >}}Olvidar los estados físicos. El \(\ce{H2O(l)}\) y el \(\ce{H2O(g)}\) no tienen la misma entalpía: con agua gaseosa, la combustión del metano desprende 88 kJ menos.{{< /margen >}}

- \(\Delta H\) se refiere a las cantidades de la ecuación: si se multiplican los coeficientes por 2, \(\Delta H\) se multiplica por 2.
- Si se invierte la ecuación, \(\Delta H\) cambia de signo.

{{< margen >}}La IUPAC fija la presión estándar en 1 bar. Muchos libros y la PAU usan 1 atm; la diferencia es despreciable.{{< /margen >}}

**Estado estándar.** Como \(\Delta H\) depende de la presión, la temperatura y el estado de las sustancias, se tabula en condiciones estándar: sustancias puras a 1 bar (o 1 atm) y disoluciones 1 M, normalmente a 25 °C. Se indica con el símbolo °: <span class="nw">\(\Delta H^\circ\).</span>

### Entalpías de formación y de combustión

{{< margen pau >}}Entalpías de formación: P5 a), P6 a) y P8 a).{{< /margen >}}

La **entalpía de formación estándar**, <span class="nw">\(\Delta H_f^\circ\),</span> es la variación de entalpía cuando se forma **un mol** de una sustancia a partir de sus **elementos** en estado estándar:

\[
\ce{C(s) + 2 H2(g) -> CH4(g)} \qquad \Delta H_f^\circ = -74{,}8\ \mathrm{kJ\,mol^{-1}}
\]

Por definición, la entalpía de formación de un **elemento en su forma estable** es cero: <span class="nw">\(\ce{O2(g)}\),</span> <span class="nw">\(\ce{H2(g)}\),</span> \(\ce{C(s)}\) (grafito), \(\ce{Fe(s)}\)…

La **entalpía de combustión** es la variación de entalpía cuando se quema un mol de sustancia con oxígeno. En la combustión completa de un compuesto orgánico se forman \(\ce{CO2(g)}\) y <span class="nw">\(\ce{H2O(l)}\).</span>

**Calor y cantidad de sustancia.** La entalpía es proporcional a la cantidad que reacciona: con los moles se calcula el calor de cualquier cantidad. Por ejemplo (ejemplo 4.3 del PDF), 1,0 kg de metano son 62,5 mol, y al quemarlo a presión constante se desprenden <span class="nw">\(62{,}5 \cdot 890{,}3 = 5{,}56\cdot 10^{4}\ \mathrm{kJ}\).</span>

## 4.3 La ley de Hess

{{< margen nota "Hess, 1840" >}}Germain Hess, químico suizo afincado en Rusia, la enunció midiendo calores de reacción, antes de que se formulara el primer principio.{{< /margen >}}

Como la entalpía es una función de estado, su variación no depende del camino:

{{< clave "Ley de Hess" >}}
Si una reacción se puede escribir como suma de otras, su \(\Delta H\) es la suma de las \(\Delta H\) de esas reacciones.
{{< /clave >}}

{{< margen pau >}}Ley de Hess: P1 b), P2, P5 y P6 a).{{< /margen >}}

Sirve para calcular entalpías de reacciones que no se pueden medir directamente. El método es combinar las ecuaciones dadas, multiplicándolas por un número o invirtiéndolas, hasta que su suma dé la ecuación buscada; las \(\Delta H\) se combinan igual.

{{< figura src="hess.svg" alt="Diagrama de entalpía con tres niveles: C(s) + O2(g) arriba, CO(g) + ½ O2(g) en medio y CO2(g) abajo. Del primero al último hay un salto de −393,5 kJ; por el camino en dos pasos, uno desconocido hasta el CO y otro de −283,0 kJ del CO al CO2." ancho="320" pie="La ley de Hess. El carbono puede pasar a \(\ce{CO2}\) en un paso o en dos, pasando por \(\ce{CO}\). La variación de entalpía total es la misma." >}}

{{< margen >}}Comprueba siempre que, al sumar, se cancelan las especies que no aparecen en la ecuación buscada (aquí, el \(\ce{CO2}\) y medio mol de <span class="nw">\(\ce{O2}\)).</span>{{< /margen >}}

{{< resuelto "4.4" "Entalpía de formación del monóxido de carbono" >}}
No se puede quemar carbono formando solo <span class="nw">\(\ce{CO}\):</span> siempre se forma algo de <span class="nw">\(\ce{CO2}\).</span> Calcula \(\Delta H_f^\circ\) del \(\ce{CO}\) con estos datos:

\[
\begin{aligned}
&(1)\ \ \ce{C(s) + O2(g) -> CO2(g)} && \Delta H_1 = -393{,}5\ \mathrm{kJ}\\
&(2)\ \ \ce{CO(g) + 1/2 O2(g) -> CO2(g)} && \Delta H_2 = -283{,}0\ \mathrm{kJ}
\end{aligned}
\]
<!-- resolucion -->
Buscamos <span class="nw">\(\ce{C(s) + 1/2 O2(g) -> CO(g)}\).</span> El \(\ce{C}\) está como reactivo en (1): se deja igual. El \(\ce{CO}\) tiene que quedar como producto: se invierte (2), <span class="nw">\(\ce{CO2(g) -> CO(g) + 1/2 O2(g)}\),</span> con <span class="nw">\(\Delta H = +283{,}0\ \mathrm{kJ}\).</span> Sumando:

\[
\begin{aligned}
\Delta H_f^\circ(\ce{CO}) &= \Delta H_1 - \Delta H_2 = -393{,}5 + 283{,}0\\
&= -110{,}5\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

## 4.4 Cálculo de entalpías de reacción

### A partir de las entalpías de formación

{{< margen pau >}}Entalpía de reacción con entalpías de formación: P3, P7, P8, P10, P20 a), P21 y P22 a).{{< /margen >}}

Aplicando la ley de Hess, cualquier reacción equivale a descomponer los reactivos en sus elementos y formar con ellos los productos. Por eso:

{{< formula >}}\Delta H^\circ = \sum n\,\Delta H_f^\circ(\text{prod.}) - \sum n\,\Delta H_f^\circ(\text{react.}){{< /formula >}}

donde \(n\) son los coeficientes de la ecuación ajustada.

{{< margen >}}El \(\ce{O2}\) es un elemento: su entalpía de formación es cero y no aparece en la cuenta.{{< /margen >}}

{{< resuelto "4.5" "Combustión del propano" >}}
Calcula la entalpía de combustión del propano. \(\Delta H_f^\circ\) (kJ/mol): <span class="nw">\(\ce{C3H8(g)}\),</span> −103,8; <span class="nw">\(\ce{CO2(g)}\),</span> −393,5; <span class="nw">\(\ce{H2O(l)}\),</span> −285,8.
<!-- resolucion -->
La combustión ajustada es \(\ce{C3H8(g) + 5 O2(g)}\) <span class="nw">\(\ce{-> 3 CO2(g) + 4 H2O(l)}\):</span>

\[
\begin{aligned}
\Delta H^\circ &= [3(-393{,}5) + 4(-285{,}8)] - (-103{,}8)\\
&= -2323{,}7 + 103{,}8 = -2219{,}9\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

### A partir de las energías de enlace

{{< margen >}}Energías medias de enlace (kJ/mol): H–H 436; C–H 413; C–C 347; C=C 614; O=O 498; O–H 463; C=O 799 (en el <span class="nw">\(\ce{CO2}\));</span> N≡N 945; N–H 391; Cl–Cl 243; H–Cl 432.{{< /margen >}}

La **energía de enlace** es la energía necesaria para romper un mol de enlaces en estado gaseoso. En una reacción, romper los enlaces de los reactivos cuesta energía y formar los de los productos la libera:

{{< formula >}}\Delta H \approx \sum E(\text{rotos}) - \sum E(\text{formados}){{< /formula >}}

{{< margen error >}}Restar al revés. Con energías de formación se resta «productos menos reactivos»; con energías de enlace, «rotos menos formados», es decir, reactivos menos productos.{{< /margen >}}
{{< margen pau >}}Energías de enlace: P4 a), P9 y P11 b).{{< /margen >}}

El resultado es aproximado, porque las energías de enlace son valores medios (un enlace C–H no tiene exactamente la misma energía en todas las moléculas) y solo vale para reacciones entre gases.

{{< margen >}}Los cuatro enlaces C–H del eteno no se rompen: solo cuentan los enlaces que cambian. Contarlos todos da el mismo resultado.{{< /margen >}}

{{< resuelto "4.6" "Hidrogenación del eteno" >}}
Calcula, con las energías de enlace del margen, la entalpía de la reacción <span class="nw">\(\ce{CH2=CH2(g) + H2(g) -> CH3-CH3(g)}\).</span>
<!-- resolucion -->
Se rompen un enlace C=C y uno H–H; se forman un enlace C–C y dos C–H nuevos:

\[
\begin{aligned}
\Delta H &\approx (614 + 436) - (347 + 2 \cdot 413)\\
&= 1050 - 1173 = -123\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]

El valor experimental es −137 kJ/mol: la diferencia se debe a que las energías de enlace son medias.
{{< /resuelto >}}

### Combustibles y alimentos

{{< margen nota "Calorías" >}}En nutrición se usa la kilocaloría: 1 kcal = 4,18 kJ. La «caloría» de las etiquetas de los alimentos es en realidad una kilocaloría.{{< /margen >}}

Las reacciones de combustión son la principal fuente de energía de nuestra sociedad, y la respiración celular, que «quema» la glucosa, la de los seres vivos. Para comparar combustibles se usa el **poder calorífico**, el calor desprendido por gramo:

|  | Hidrógeno | Metano | Etanol | Glucosa |
| :--- | ---: | ---: | ---: | ---: |
| **\(\Delta H_c^\circ\) (kJ/mol)** | −285,8 | −890,3 | −1367 | −2803 |
| **Poder calorífico (kJ/g)** | 142 | 55,5 | 29,7 | 15,6 |

El hidrógeno es el combustible con más energía por gramo y su combustión solo produce agua. La de los combustibles fósiles produce <span class="nw">\(\ce{CO2}\),</span> el principal gas responsable del aumento del efecto invernadero.

## 4.5 La entropía

### Procesos espontáneos

Un proceso **espontáneo** es el que ocurre por sí solo, sin una acción externa continua: el hierro se oxida, el agua cae, un perfume se difunde. El proceso inverso no es espontáneo.

{{< margen error >}}Confundir espontáneo con rápido. El diamante se transforma espontáneamente en grafito, pero tan despacio que no se nota. La rapidez es cosa de la cinética (tema 5).{{< /margen >}}

Muchos procesos espontáneos son exotérmicos, pero no todos: el hielo se funde a temperatura ambiente, el nitrato de amonio se disuelve en agua enfriándola y el carbonato de calcio se descompone al calentarlo, y los tres son endotérmicos. El signo de \(\Delta H\) no basta para predecir la espontaneidad.

### La entropía

La **entropía**, <span class="nw">\(S\),</span> es una función de estado que mide la **dispersión de la energía** y de la materia, lo que suele describirse como el **desorden** del sistema: cuantas más formas tienen las partículas de repartirse y moverse, mayor es la entropía.

{{< figura src="estados.svg" alt="Tres recipientes: en el sólido, partículas ordenadas en filas; en el líquido, juntas pero desordenadas; en el gas, separadas y moviéndose en todas direcciones. Una flecha indica que la entropía aumenta." ancho="320" pie="La entropía de una sustancia aumenta de sólido a líquido y de líquido a gas: las partículas tienen cada vez más libertad para moverse y repartirse." >}}

{{< clave "Segundo principio de la termodinámica" >}}
En todo proceso espontáneo, la entropía **del universo** aumenta: <span class="nw">\(\Delta S_{\text{universo}} = \Delta S_{\text{sistema}} + \Delta S_{\text{entorno}} > 0\).</span>
{{< /clave >}}

{{< margen >}}Cuando el agua se congela, su entropía disminuye; pero el calor que cede aumenta la entropía del entorno, y por debajo de 0 °C el aumento es mayor.{{< /margen >}}

La entropía del *sistema* puede disminuir en un proceso espontáneo, siempre que la del entorno aumente más. Por eso no basta con mirar \(\Delta S\) del sistema.

**Tercer principio.** La entropía de un cristal perfecto a 0 K es cero. A diferencia de la entalpía, la entropía de cada sustancia tiene un valor absoluto, <span class="nw">\(S^\circ\),</span> que se tabula en J·mol⁻¹·K⁻¹. Los elementos no tienen entropía cero.

### El signo de ΔS

{{< margen pau >}}Predecir el signo de <span class="nw">\(\Delta S\):</span> P12, P13 d), P14 b), P15 b) y d), P16 c), P17 b) y P18 b).{{< /margen >}}

La entropía de un sistema **aumenta** \((\Delta S > 0)\) cuando:

- una sustancia funde, se evapora o sublima;
- un sólido se disuelve en un líquido;
- en una reacción **aumenta el número de moles de gas**. Es el criterio más útil: los gases tienen mucha más entropía que los sólidos y los líquidos.

**Cálculo.** Como la entropía es función de estado, la variación de entropía de una reacción se calcula igual que la entalpía:

{{< formula >}}\Delta S^\circ = \sum n\,S^\circ(\text{prod.}) - \sum n\,S^\circ(\text{react.}){{< /formula >}}

{{< margen nota "Ejemplo 4.7" >}}En \(\ce{2 SO2(g) + O2(g) -> 2 SO3(g)}\) se pasa de 3 moles de gas a 2: la entropía debe disminuir. Con \(S^\circ\) de 248,2, 205,2 y 256,8 J·mol⁻¹·K⁻¹: <span class="nw">\(\Delta S^\circ = 513{,}6 - 701{,}6 = -188{,}0\ \mathrm{J\,K^{-1}}\).</span>{{< /margen >}}

{{< ampliacion "Entropía y probabilidad" >}}
Boltzmann relacionó la entropía con el número de formas, <span class="nw">\(W\),</span> en que se pueden colocar las partículas y repartir la energía sin que cambie el estado del sistema: <span class="nw">\(S = k \ln W\),</span> donde \(k\) es la constante de Boltzmann. Un gas que ocupa todo el recipiente tiene muchísimas más configuraciones que uno concentrado en una esquina; por eso un gas se expande espontáneamente y nunca se concentra solo. Esta ecuación está grabada en su tumba, en Viena.
{{< /ampliacion >}}

## 4.6 La energía de Gibbs y la espontaneidad

{{< margen nota "Gibbs, 1876" >}}Josiah Willard Gibbs, físico estadounidense, introdujo esta función, que permite estudiar la espontaneidad mirando solo el sistema.{{< /margen >}}

Medir la entropía del entorno es incómodo. A presión y temperatura constantes, el segundo principio se puede escribir solo con magnitudes del sistema usando la **energía de Gibbs** (o energía libre), <span class="nw">\(G = H - TS\):</span>

{{< formula >}}\Delta G = \Delta H - T\,\Delta S{{< /formula >}}

- <span class="nw">\(\Delta G < 0\):</span> el proceso es **espontáneo**.
- <span class="nw">\(\Delta G > 0\):</span> no es espontáneo; lo es el proceso inverso.
- <span class="nw">\(\Delta G = 0\):</span> el sistema está en **equilibrio**.

### Los cuatro casos

{{< margen pau >}}Espontaneidad según los signos de \(\Delta H\) y <span class="nw">\(\Delta S\):</span> P12 a P19, P23 a).{{< /margen >}}

El signo de \(\Delta G\) depende de los signos de \(\Delta H\) y \(\Delta S\) y, a veces, de la temperatura. Un \(\Delta H\) negativo favorece la espontaneidad, y un \(\Delta S\) positivo también, tanto más cuanto mayor es <span class="nw">\(T\):</span>

{{< figura src="cuadrantes.svg" alt="Diagrama de cuatro cuadrantes con ΔS en el eje horizontal y ΔH en el vertical: ΔH > 0 y ΔS > 0, espontánea a T alta; ΔH > 0 y ΔS < 0, nunca espontánea; ΔH < 0 y ΔS > 0, siempre espontánea; ΔH < 0 y ΔS < 0, espontánea a T baja." ancho="300" pie="Espontaneidad según los signos de \(\Delta H\) y \(\Delta S\). Cuando los dos tienen el mismo signo, decide la temperatura." >}}

{{< margen error >}}Mezclar unidades. \(\Delta H\) suele venir en kJ y \(\Delta S\) en J/K: pasa \(\Delta S\) a kJ/K antes de multiplicar por <span class="nw">\(T\),</span> y la temperatura siempre en kelvin.{{< /margen >}}

**La temperatura de equilibrio.** Si \(\Delta H\) y \(\Delta S\) tienen el mismo signo, hay una temperatura en la que <span class="nw">\(\Delta G = 0\).</span> Suponiendo que \(\Delta H\) y \(\Delta S\) no cambian con la temperatura:

{{< formula >}}T_{\text{eq}} = \frac{\Delta H}{\Delta S}{{< /formula >}}

Si \(\Delta H > 0\) y <span class="nw">\(\Delta S > 0\),</span> la reacción es espontánea por encima de esa temperatura; si \(\Delta H < 0\) y <span class="nw">\(\Delta S < 0\),</span> por debajo.

{{< margen >}}Esta reacción es el paso clave de la fabricación del ácido sulfúrico. Se hace a unos 450 °C (por debajo de <span class="nw">\(T_{\text{eq}}\))</span> y con un catalizador, para que sea rápida.{{< /margen >}}

{{< resuelto "4.8" "¿Es espontánea la oxidación del dióxido de azufre?" >}}
Para la reacción <span class="nw">\(\ce{2 SO2(g) + O2(g) -> 2 SO3(g)}\),</span> \(\Delta H^\circ = -197{,}8\ \mathrm{kJ}\) y \(\Delta S^\circ = -188{,}0\ \mathrm{J\,K^{-1}}\) (ejemplo 4.7). ¿Es espontánea a 25 °C? ¿Hasta qué temperatura lo es?
<!-- resolucion -->
A 298 K, pasando \(\Delta S\) a kJ/K:

\[
\begin{aligned}
\Delta G^\circ &= \Delta H^\circ - T\,\Delta S^\circ = -197{,}8 - 298 \cdot (-0{,}1880)\\
&= -197{,}8 + 56{,}0 = -141{,}8\ \mathrm{kJ}
\end{aligned}
\]

Es espontánea. Como \(\Delta H < 0\) y <span class="nw">\(\Delta S < 0\),</span> lo es a temperaturas bajas, hasta

\[
T_{\text{eq}} = \frac{\Delta H}{\Delta S} = \frac{-197{,}8}{-0{,}1880} = 1052\ \mathrm{K}
\]

Por encima de 1052 K (779 °C) deja de ser espontánea y lo es la descomposición del <span class="nw">\(\ce{SO3}\).</span>
{{< /resuelto >}}

### Cómo resolver los problemas

{{< clave "Estrategia" >}}
1. Escribe la ecuación ajustada, con los estados físicos.
2. Calcula \(\Delta H^\circ\) con las entalpías de formación, la ley de Hess o las energías de enlace, según los datos.
3. Calcula \(\Delta S^\circ\) con las entropías absolutas.
4. Pasa \(\Delta S\) a kJ/K y \(T\) a kelvin, y calcula <span class="nw">\(\Delta G = \Delta H - T\,\Delta S\).</span>
5. Interpreta el signo y, si hace falta, calcula <span class="nw">\(T_{\text{eq}} = \Delta H / \Delta S\).</span>
{{< /clave >}}

## Así lo pregunta la PAU {.pau}

Cinco de los 23 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. El tema volvió a la PAU en 2024; antes de 2017 también se preguntaba, con problemas muy parecidos. De las situaciones contextualizadas (pregunta 5) se copia solo la parte del texto y los apartados de este tema. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Julio 2026 · Suplente 2" apartado="Pregunta 5 b) y c)" datos="\text{Masas atómicas relativas: Ag} = 108 | \text{O} = 16" >}}
**Las pilas de botón.** […] Una de las pilas de botón más usuales es la de plata, basada en una reacción redox entre el cinc y el <span class="nw">\(\ce{Ag2O}\).</span> En el interior de la pila el cinc se oxida a óxido de cinc, mientras que el \(\ce{Ag2O}\) se reduce a plata. […] *b)* Calcule la entalpía de la reacción redox mencionada en el texto a partir de las siguientes reacciones químicas: <span class="nw">\(\ce{Zn(s) + 1/2 O2(g) -> ZnO(s)}\),</span> <span class="nw">\(\Delta H^\circ = -348{,}3\ \mathrm{kJ\,mol^{-1}}\);</span> <span class="nw">\(\ce{4 Ag(s) + O2(g) -> 2 Ag2O(s)}\),</span> <span class="nw">\(\Delta H^\circ = -62{,}2\ \mathrm{kJ\,mol^{-1}}\).</span> *c)* Calcule la energía liberada durante la vida útil de la pila de botón, si esta contiene 0,25 g de <span class="nw">\(\ce{Ag2O}\).</span>
<!-- solucion -->
*b)* \(\ce{Zn + Ag2O -> ZnO + 2 Ag}\) es la primera reacción más la mitad de la segunda invertida: <span class="nw">\(\Delta H = -348{,}3 - \tfrac12(-62{,}2) = -317{,}2\ \mathrm{kJ\,mol^{-1}}\).</span> *c)* 0,25 g de \(\ce{Ag2O}\) \((M = 232\ \mathrm{g\,mol^{-1}})\) son \(1{,}08\cdot 10^{-3}\) mol: se liberan 0,34 kJ.
{{< /pau >}}

{{< pau n="4" ref="Junio 2024 · Suplente" apartado="Pregunta C2" datos="R = 8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}" >}}
Para la siguiente reacción: <span class="nw">\(\ce{4 NH3(g) + 3 O2(g) -> 6 H2O(l) + 2 N2(g)}\).</span> Calcule: *a)* La entalpía de reacción estándar. *b)* La variación de energía interna (calor a volumen constante) a 25 ºC. Energías de enlace (kJ/mol): N–H, 390; O=O, 499; N≡N, 946; O–H, 460.
<!-- solucion -->
*a)* Se rompen 12 enlaces N–H y 3 O=O; se forman 12 O–H y 2 N≡N: \(\Delta H\) \(\approx (12 \cdot 390 + 3 \cdot 499) - (12 \cdot 460 + 2 \cdot 946)\) <span class="nw">\(= -1235\ \mathrm{kJ}\).</span> *b)* De gases, <span class="nw">\(\Delta n = 2 - 7 = -5\):</span> <span class="nw">\(\Delta U = \Delta H - \Delta n\,RT = -1223\ \mathrm{kJ}\).</span>
{{< /pau >}}

{{< pau n="12" ref="Junio 2026 · Titular" apartado="Pregunta 2A" >}}
Justifique la espontaneidad de cada uno de los siguientes procesos en función de la temperatura: *a)* <span class="nw">\(\ce{CaCO3(s) -> CaO(s) + CO2(g)}\),</span> <span class="nw">\(\Delta H > 0\).</span> *b)* <span class="nw">\(\ce{2 NO2(g) -> 2 NO(g) + O2(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> *c)* <span class="nw">\(\ce{Fe(s) + 2 HCl(aq) -> FeCl2(aq) + H2(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> *d)* <span class="nw">\(\ce{H2(g) + CO(g) -> HCHO(g)}\),</span> <span class="nw">\(\Delta H > 0\).</span>
<!-- solucion -->
*a)* \(\Delta S > 0\) (se forma un gas): espontánea a \(T\) alta. *b)* \(\Delta S > 0\) (de 2 a 3 mol de gas) y <span class="nw">\(\Delta H < 0\):</span> siempre. *c)* \(\Delta S > 0\) (se forma un gas) y <span class="nw">\(\Delta H < 0\):</span> siempre. *d)* \(\Delta S < 0\) (de 2 a 1 mol de gas) y <span class="nw">\(\Delta H > 0\):</span> nunca.
{{< /pau >}}

{{< pau n="13" ref="Julio 2026 · Titular" apartado="Pregunta 2A" >}}
Razone si las siguientes afirmaciones son verdaderas o falsas: *a)* Los procesos exotérmicos siempre ocurren de manera espontánea. *b)* En una reacción no espontánea puede ocurrir que \(\Delta H > 0\) y que <span class="nw">\(\Delta S < 0\).</span> *c)* Un aumento de la temperatura favorece la espontaneidad si \(\Delta H > 0\) y <span class="nw">\(\Delta S > 0\).</span> *d)* Durante el proceso de fusión del hielo aumenta la entropía.
<!-- solucion -->
*a)* Falsa: si <span class="nw">\(\Delta S < 0\),</span> solo lo son a temperatura baja. *b)* Verdadera: entonces \(\Delta G = \Delta H - T\Delta S > 0\) siempre. *c)* Verdadera: el término \(-T\Delta S\) se hace más negativo. *d)* Verdadera: se pasa de sólido a líquido.
{{< /pau >}}

{{< pau n="20" ref="Junio 2026 · Suplente 2" apartado="Pregunta 3B" >}}
El dióxido de manganeso puede reducirse con monóxido de carbono: <span class="nw">\(\ce{MnO2(s) + CO(g) -> MnO(s) + CO2(g)}\).</span> *a)* Calcule la variación de entalpía estándar para esta reacción. *b)* Determine la variación de energía libre a 600 °C e indique si la reacción es espontánea.

|  | \(\ce{MnO2(s)}\) | \(\ce{CO(g)}\) | \(\ce{CO2(g)}\) | \(\ce{MnO(s)}\) |
| :--- | ---: | ---: | ---: | ---: |
| \(\Delta H_f^\circ\) (kJ/mol) | −520,0 | −110,6 | −393,5 | −385,0 |
| \(S^\circ\) (J·K⁻¹·mol⁻¹) | 54,0 | 197,7 | 213,8 | 44,0 |
<!-- solucion -->
*a)* \(\Delta H^\circ\) \(= (-385{,}0 - 393{,}5) - (-520{,}0 - 110{,}6)\) <span class="nw">\(= -147{,}9\ \mathrm{kJ}\).</span> *b)* \(\Delta S^\circ\) \(= (44{,}0 + 213{,}8) - (54{,}0 + 197{,}7)\) <span class="nw">\(= +6{,}1\ \mathrm{J\,K^{-1}}\);</span> a 873 K, <span class="nw">\(\Delta G = -147{,}9 - 873 \cdot 0{,}0061 = -153{,}2\ \mathrm{kJ}\):</span> espontánea.
{{< /pau >}}

Los 23 ejercicios de la PAU, 15 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Primer principio**

\(\Delta U = Q + W\) (positivo lo que recibe el sistema) · \(W = -p\,\Delta V\)

\(Q_V = \Delta U\) · \(Q_p = \Delta H\) · \(\Delta H = \Delta U + \Delta n\,RT\) (moles de gas)

**Entalpía**

Exotérmica <span class="nw">\(\Delta H < 0\);</span> endotérmica <span class="nw">\(\Delta H > 0\).</span> Invertir: cambia el signo. Multiplicar: se multiplica.

\(\Delta H_f^\circ\) de los elementos en su forma estable = 0.

**Cálculo de ΔH**

Hess: se combinan las ecuaciones y sus <span class="nw">\(\Delta H\).</span>

\(\Delta H^\circ\) \(= \sum n\,\Delta H_f^\circ(\text{prod.})\) \(- \sum n\,\Delta H_f^\circ(\text{react.})\)

Enlaces: \(\Delta H \approx \sum E(\text{rotos}) - \sum E(\text{formados})\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Espontaneidad</p><p>\(\Delta G = \Delta H - T\,\Delta S\)&emsp;<span class="nw">\(\Delta G < 0\):</span> espontánea<br>\(T_{\text{eq}} = \Delta H/\Delta S\)</p></div>

**Entropía**

Aumenta al fundir, evaporar, disolver y si aumentan los moles de gas. 2.º principio: <span class="nw">\(\Delta S_{\text{universo}} > 0\).</span>

**Los cuatro casos**

<span class="nw">\(\Delta H < 0,\ \Delta S > 0\):</span> siempre · <span class="nw">\(\Delta H > 0,\ \Delta S < 0\):</span> nunca · mismo signo: decide <span class="nw">\(T\).</span>

**Ideas que suelen preguntar**

- Exotérmica no significa espontánea.
- Espontánea no significa rápida.
- \(\Delta S\) en J/K y \(\Delta H\) en kJ: unifica antes de calcular.
- \(Q_p = Q_V\) solo si <span class="nw">\(\Delta n_{\text{gas}} = 0\).</span>
{{< /resumen >}}
