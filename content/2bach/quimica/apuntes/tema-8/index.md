---
title: "Tema 8: Reacciones redox"
description: "Tema 8 de Química de 2º de Bachillerato: oxidación y reducción, número de oxidación, ajuste por el método del ion-electrón en medio ácido y básico, volumetrías redox, pilas galvánicas, potenciales de reducción, espontaneidad, electrólisis, leyes de Faraday, corrosión y cómo lo pregunta la PAU de Andalucía."
summary: "Reacciones en las que se transfieren electrones: ajuste por ion-electrón, pilas, potenciales, electrólisis y corrosión, con problemas de la PAU."
date: 2026-12-01
weight: 80
tema: 8
materia: ["quimica"]
pdf: "apuntes-redox.pdf"
paginas: 17
tags: ["redox", "ion-electrón", "pilas", "potenciales de reducción", "electrólisis"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "¿Cómo puede una reacción química encender una linterna?"
  texto: "En una reacción redox, unas especies pierden electrones y otras los ganan. Si las dos mitades de la reacción se separan y se unen con un cable, los electrones tienen que viajar por él: es una corriente eléctrica. Al revés, una corriente puede forzar una reacción que no ocurriría sola: es la electrólisis."
  figura: "apertura.svg"
  figura_alt: "Escala de potenciales estándar de reducción, de −3,04 V (Li⁺/Li) a +2,87 V (F₂/F⁻), con los pares del magnesio, aluminio, cinc, hierro, hidrógeno, cobre, plata y cloro. Hacia la izquierda, reductores más fuertes; hacia la derecha, oxidantes más fuertes."
  cita:
    texto: "Nada es demasiado maravilloso para ser cierto, si es coherente con las leyes de la naturaleza."
    autor: "Michael Faraday"
    obra: "diario de laboratorio, 1849"
  pau:
    n: 42
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen una pregunta de redox: un ajuste por ion-electrón con estequiometría, una pila o una electrólisis."
---

{{< katex >}}

## 8.1 Oxidación y reducción

{{< margen nota "Origen de los nombres" >}}Al principio, oxidarse era combinarse con oxígeno y reducirse, perderlo: al obtener un metal de su óxido, la masa del mineral se «reduce». El concepto actual es mucho más amplio.{{< /margen >}}

Cuando se introduce una lámina de cinc en una disolución de sulfato de cobre(II), el cinc se recubre de cobre y la disolución pierde su color azul: <span class="nw">\(\ce{Zn + Cu^{2+} -> Zn^{2+} + Cu}\).</span> El cinc ha cedido dos electrones a los iones cobre. Es una reacción de **oxidación-reducción** o **redox**:

{{< clave "Oxidación y reducción" >}}
**Oxidación**: pérdida de electrones. **Reducción**: ganancia de electrones. Las dos ocurren siempre a la vez.

El **oxidante** es la especie que gana electrones (se reduce); el **reductor**, la que los cede (se oxida).
{{< /clave >}}

{{< margen error >}}Decir que el oxidante «se oxida». El oxidante oxida a otro y, por eso, él se reduce.{{< /margen >}}

En el ejemplo, el \(\ce{Cu^{2+}}\) es el oxidante y el Zn, el reductor. Como en los ácidos y las bases, se forman **pares redox**: \(\ce{Cu^{2+}}/\ce{Cu}\) y \(\ce{Zn^{2+}}/\ce{Zn}\) (forma oxidada/forma reducida).

### El número de oxidación

{{< margen pau >}}Identificar reacciones redox, oxidante y reductor: P1, P2 y P3.{{< /margen >}}

En las reacciones entre moléculas no hay iones que pierdan o ganen electrones de forma visible. Para seguir los electrones se usa el **número de oxidación**: la carga que tendría un átomo si todos sus enlaces fueran iónicos. Un elemento **se oxida si su número de oxidación aumenta** y **se reduce si disminuye**.

| Regla | Ejemplo |
| :--- | :--- |
| Elementos sin combinar: 0 | <span class="nw">\(\ce{Na}\),</span> <span class="nw">\(\ce{O2}\),</span> <span class="nw">\(\ce{Cl2}\),</span> \(\ce{P4}\) |
| Iones monoatómicos: su carga | <span class="nw">\(\ce{Fe^{3+}}\):</span> +3; <span class="nw">\(\ce{Cl-}\):</span> −1 |
| Oxígeno: −2 (en los peróxidos, −1) | <span class="nw">\(\ce{H2O}\);</span> \(\ce{H2O2}\) |
| Hidrógeno: +1 (en los hidruros metálicos, −1) | <span class="nw">\(\ce{HCl}\);</span> \(\ce{NaH}\) |
| Alcalinos: +1; alcalinotérreos: +2; flúor: −1 | <span class="nw">\(\ce{KMnO4}\);</span> \(\ce{CaF2}\) |
| La suma es 0 en una molécula y la carga en un ion | <span class="nw">\(\ce{Cr2O7^{2-}}\):</span> <span class="nw">\(2x - 14 = -2\),</span> \(x = +6\) |

{{< resuelto "8.1" "¿Es una reacción redox?" >}}
Justifica si son reacciones redox e indica el oxidante y el reductor: *a)* <span class="nw">\(\ce{2 Al + 3 Cl2 -> 2 AlCl3}\);</span> *b)* <span class="nw">\(\ce{CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O}\).</span>
<!-- resolucion -->
*a)* El Al pasa de 0 a +3: se oxida, es el reductor. El Cl pasa de 0 a −1: se reduce, \(\ce{Cl2}\) es el oxidante. Es redox.

*b)* Ca (+2), C (+4), O (−2), H (+1) y Cl (−1) mantienen su número de oxidación: no es redox, es una reacción ácido-base.
{{< /resuelto >}}

{{< margen >}}Un método rápido: si en la reacción aparece un elemento libre (Al, <span class="nw">\(\ce{Cl2}\),</span> <span class="nw">\(\ce{O2}\)…)</span> que pasa a estar combinado o al revés, es redox.{{< /margen >}}

## 8.2 Ajuste por el método del ion-electrón

{{< margen pau >}}Ajuste por ion-electrón: P12 a P19 a).{{< /margen >}}

Las reacciones redox suelen ser difíciles de ajustar a ojo. El método del ion-electrón separa la reacción en dos semirreacciones y hace que los electrones cedidos sean igual a los ganados.

### En medio ácido

1. Se asignan los números de oxidación y se identifican la especie que se oxida y la que se reduce.
2. Se escriben las dos semirreacciones con las especies que realmente existen en disolución (iones; los óxidos, los elementos y los compuestos covalentes, como moléculas).
3. Se ajustan los átomos que no son O ni H.
4. Se ajusta el oxígeno añadiendo \(\ce{H2O}\) y el hidrógeno añadiendo <span class="nw">\(\ce{H+}\).</span>
5. Se ajusta la carga añadiendo electrones.
6. Se multiplican las semirreacciones para que los electrones se igualen y se suman: es la **ecuación iónica**.
7. Se pasan los coeficientes a la **ecuación molecular**, añadiendo los iones espectadores y comprobando todos los átomos.

{{< resuelto "8.2" "Permanganato e hierro(II) en medio ácido" >}}
Ajusta:

\[
\begin{aligned}
&\ce{KMnO4 + FeSO4 + H2SO4 ->}\\
&\quad\ce{MnSO4 + Fe2(SO4)3 + K2SO4 + H2O}
\end{aligned}
\]
<!-- resolucion -->
El Mn pasa de +7 a +2 (se reduce) y el Fe, de +2 a +3 (se oxida).

\[
\begin{aligned}
\text{Reducción:}\quad & \ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\\
\text{Oxidación:}\quad & \ce{Fe^{2+} -> Fe^{3+} + e-} \qquad (\times 5)
\end{aligned}
\]

Iónica:

\[
\ce{MnO4- + 5 Fe^{2+} + 8 H+ -> Mn^{2+} + 5 Fe^{3+} + 4 H2O}
\]

Como el \(\ce{Fe2(SO4)3}\) tiene dos hierros, se multiplica todo por 2 y se completan los sulfatos y el potasio:

\[
\begin{aligned}
&\ce{2 KMnO4 + 10 FeSO4 + 8 H2SO4 ->}\\
&\quad\ce{2 MnSO4 + 5 Fe2(SO4)3 + K2SO4 + 8 H2O}
\end{aligned}
\]
{{< /resuelto >}}

{{< margen >}}En medio ácido, el permanganato siempre pasa a \(\ce{Mn^{2+}}\) ganando 5 electrones. Conviene recordarlo.{{< /margen >}}

### En medio básico

{{< margen error >}}Dejar \(\ce{H+}\) en una ecuación en medio básico. Al final no puede quedar ningún <span class="nw">\(\ce{H+}\):</span> todo debe estar expresado con \(\ce{OH-}\) y <span class="nw">\(\ce{H2O}\).</span>{{< /margen >}}

Se ajusta igual, pero el oxígeno se ajusta con \(\ce{OH-}\) y <span class="nw">\(\ce{H2O}\):</span> donde sobra oxígeno se añaden tantas moléculas de agua como oxígenos sobran y, al otro lado, el doble de <span class="nw">\(\ce{OH-}\).</span> Otra forma equivalente es ajustar como en medio ácido y, al final, añadir a los dos lados tantos \(\ce{OH-}\) como \(\ce{H+}\) haya, que se combinan en agua.

{{< resuelto "8.3" "Permanganato y sulfito en medio básico" >}}
Ajusta:

\[
\begin{aligned}
&\ce{KMnO4 + Na2SO3 + H2O ->}\\
&\quad\ce{MnO2 + Na2SO4 + KOH}
\end{aligned}
\]
<!-- resolucion -->
\[
\begin{aligned}
\text{Reducción:}\quad & \ce{MnO4- + 2 H2O + 3 e- -> MnO2 + 4 OH-} \quad (\times 2)\\
\text{Oxidación:}\quad & \ce{SO3^{2-} + 2 OH- -> SO4^{2-} + H2O + 2 e-} \quad (\times 3)
\end{aligned}
\]

Iónica:

\[
\ce{2 MnO4- + 3 SO3^{2-} + H2O -> 2 MnO2 + 3 SO4^{2-} + 2 OH-}
\]

Molecular:

\[
\begin{aligned}
&\ce{2 KMnO4 + 3 Na2SO3 + H2O ->}\\
&\quad\ce{2 MnO2 + 3 Na2SO4 + 2 KOH}
\end{aligned}
\]
{{< /resuelto >}}

{{< margen >}}En medio básico o neutro, el permanganato se reduce a \(\ce{MnO2}\) ganando 3 electrones.{{< /margen >}}

**Dismutación.** A veces la misma especie se oxida y se reduce a la vez: es una **dismutación** (o desproporción). Por ejemplo, el cloro en medio básico: <span class="nw">\(\ce{Cl2 + 2 OH- -> Cl- + ClO- + H2O}\).</span> Se ajusta igual, escribiendo dos semirreacciones con el <span class="nw">\(\ce{Cl2}\).</span>

## 8.3 Estequiometría y volumetrías redox

{{< margen pau >}}Cálculos estequiométricos con reacciones redox: P12 a P19 b).{{< /margen >}}

Una vez ajustada, una reacción redox se usa como cualquier otra para los cálculos estequiométricos (tema 0): moles, reactivo limitante, riqueza, gases, disoluciones.

{{< margen >}}El permanganato es violeta intenso y el <span class="nw">\(\ce{Mn^{2+}}\),</span> casi incoloro: la primera gota en exceso tiñe la disolución de rosa. Hace de su propio indicador.{{< /margen >}}

Una **volumetría redox** es como una ácido-base: se añade desde una bureta un oxidante (o un reductor) de concentración conocida hasta que reacciona toda la especie problema. Las más usadas son la **permanganimetría**, con \(\ce{KMnO4}\) en medio ácido, y las valoraciones con dicromato de potasio. En el punto de equivalencia, los moles de electrones cedidos por el reductor igualan a los ganados por el oxidante.

{{< margen nota "Ejemplo 8.4" >}}Para valorar 25,0 mL de \(\ce{Fe^{2+}}\) en medio ácido se gastan 18,0 mL de \(\ce{KMnO4}\) 0,020 M: <span class="nw">\(3{,}6\cdot 10^{-4}\) mol</span> de <span class="nw">\(\ce{MnO4-}\).</span> Cada uno oxida 5 <span class="nw">\(\ce{Fe^{2+}}\)</span> (ejemplo 8.2): <span class="nw">\(1{,}8\cdot 10^{-3}\) mol,</span> y <span class="nw">\([\ce{Fe^{2+}}] = 1{,}8\cdot 10^{-3}/0{,}0250 = 0{,}072\ \mathrm{M}\).</span>{{< /margen >}}

## 8.4 Las pilas galvánicas

Si se mete una lámina de cinc en sulfato de cobre, los electrones pasan directamente del cinc a los iones cobre y la energía se libera como calor. Si se separan las dos semirreacciones en dos recipientes y se conectan con un hilo conductor, los electrones tienen que viajar por el hilo: se obtiene una **corriente eléctrica**. Es una **pila galvánica** (o voltaica), que transforma energía química en eléctrica.

{{< figura src="daniell.svg" alt="Pila Daniell: un vaso con una lámina de cinc en disolución de Zn²⁺ y otro con una lámina de cobre en disolución de Cu²⁺, unidos por un puente salino. Un cable con un voltímetro une los electrodos, y los electrones van del cinc (ánodo, polo negativo) al cobre (cátodo, polo positivo)." ancho="330" pie="La pila Daniell. Los electrones van por el circuito externo del ánodo de cinc al cátodo de cobre; el puente salino cierra el circuito y mantiene neutras las dos disoluciones." >}}

{{< margen pau >}}Pilas: ánodo, cátodo, notación y potencial: P4, P6, P7, P9 y P10.{{< /margen >}}

- **Ánodo**: el electrodo donde ocurre la **oxidación**. En una pila es el polo negativo.
- **Cátodo**: el electrodo donde ocurre la **reducción**. En una pila es el polo positivo.
- **Puente salino**: un tubo con una disolución de una sal inerte <span class="nw">(\(\ce{KCl}\),</span> <span class="nw">\(\ce{KNO3}\))</span> que deja pasar iones entre los dos recipientes y cierra el circuito.

{{< margen nota "Regla para recordar" >}}«Ánodo» y «oxidación» empiezan por vocal; «cátodo» y «reducción», por consonante. Vale en las pilas y en la electrólisis.{{< /margen >}}

**Notación de una pila.** Se escribe a la izquierda el ánodo y a la derecha el cátodo; una barra separa fases distintas y dos barras, el puente salino:

\[
\ce{Zn(s)} \mid \ce{Zn^{2+}(aq)} \parallel \ce{Cu^{2+}(aq)} \mid \ce{Cu(s)}
\]

## 8.5 Potenciales de reducción

### El electrodo de hidrógeno

La diferencia de potencial entre los electrodos de una pila es su **fuerza electromotriz**. No se puede medir el potencial de un electrodo aislado, así que se toma uno como referencia: el **electrodo estándar de hidrógeno** (platino en una disolución 1 M de \(\ce{H+}\) con \(\ce{H2}\) a 1 bar), al que se asigna 0 V. El **potencial estándar de reducción**, <span class="nw">\(E^\circ\),</span> de un electrodo es el de la pila que forma con el de hidrógeno, en condiciones estándar (1 M, 1 bar, 25 °C). En las tablas se escribe cada par como forma oxidada/forma reducida, y el potencial se refiere siempre a la semirreacción de reducción (por ejemplo, <span class="nw">\(\ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\)).</span>

| Par | \(E^\circ\) (V) | Par | \(E^\circ\) (V) |
| :--- | ---: | :--- | ---: |
| \(\ce{F2}/\ce{F-}\) | +2,87 | \(\ce{Cu^{2+}}/\ce{Cu}\) | +0,34 |
| \(\ce{MnO4-}/\ce{Mn^{2+}}\) | +1,51 | \(\ce{H+}/\ce{H2}\) | 0,00 |
| \(\ce{Au^{3+}}/\ce{Au}\) | +1,50 | \(\ce{Pb^{2+}}/\ce{Pb}\) | −0,13 |
| \(\ce{Cl2}/\ce{Cl-}\) | +1,36 | \(\ce{Sn^{2+}}/\ce{Sn}\) | −0,14 |
| \(\ce{Cr2O7^{2-}}/\ce{Cr^{3+}}\) | +1,33 | \(\ce{Ni^{2+}}/\ce{Ni}\) | −0,25 |
| \(\ce{O2}/\ce{H2O}\) | +1,23 | \(\ce{Fe^{2+}}/\ce{Fe}\) | −0,44 |
| \(\ce{Br2}/\ce{Br-}\) | +1,07 | \(\ce{Zn^{2+}}/\ce{Zn}\) | −0,76 |
| \(\ce{NO3-}/\ce{NO}\) | +0,96 | \(\ce{Al^{3+}}/\ce{Al}\) | −1,66 |
| \(\ce{Ag+}/\ce{Ag}\) | +0,80 | \(\ce{Mg^{2+}}/\ce{Mg}\) | −2,37 |
| \(\ce{Fe^{3+}}/\ce{Fe^{2+}}\) | +0,77 | \(\ce{Na+}/\ce{Na}\) | −2,71 |
| \(\ce{I2}/\ce{I-}\) | +0,54 | \(\ce{Li+}/\ce{Li}\) | −3,04 |

{{< margen pau >}}Poder oxidante y reductor: P6 a) y P8 d).{{< /margen >}}

Cuanto **mayor** es <span class="nw">\(E^\circ\),</span> más tendencia tiene la forma oxidada a reducirse: es un **oxidante más fuerte** (el <span class="nw">\(\ce{F2}\),</span> el <span class="nw">\(\ce{MnO4-}\)).</span> Cuanto **menor** es <span class="nw">\(E^\circ\),</span> más tendencia tiene la forma reducida a oxidarse: es un **reductor más fuerte** (los alcalinos, el magnesio).

### El potencial de una pila

En una pila, el electrodo de mayor potencial de reducción hace de cátodo y el de menor, de ánodo:

{{< formula >}}E^\circ_{\text{pila}} = E^\circ_{\text{cátodo}} - E^\circ_{\text{ánodo}}{{< /formula >}}

{{< margen error >}}Multiplicar el potencial por el coeficiente al ajustar los electrones. El potencial no depende de la cantidad: la semirreacción se multiplica, \(E^\circ\) no.{{< /margen >}}

Para la pila Daniell: <span class="nw">\(E^\circ = 0{,}34 - (-0{,}76) = 1{,}10\ \mathrm{V}\).</span>

### Espontaneidad

{{< margen pau >}}Predecir si una reacción ocurre: P4 d), P5 d), P6 d), P8 y P9 a).{{< /margen >}}

La energía eléctrica que puede dar una pila está relacionada con la energía de Gibbs del tema 4:

{{< formula >}}\Delta G^\circ = -n\,F\,E^\circ{{< /formula >}}

donde \(n\) son los moles de electrones intercambiados y \(F = 96\,500\ \mathrm{C\,mol^{-1}}\) es la constante de Faraday (la carga de un mol de electrones). Si <span class="nw">\(E^\circ > 0\),</span> <span class="nw">\(\Delta G^\circ < 0\):</span> **la reacción es espontánea** tal como está escrita. Si <span class="nw">\(E^\circ < 0\),</span> es espontánea la inversa.

{{< resuelto "8.5" "Una pila de magnesio y cobre" >}}
Se construye una pila con electrodos de Mg y Cu en disoluciones 1 M de sus iones. Escribe las semirreacciones, la notación y calcula \(E^\circ\) y <span class="nw">\(\Delta G^\circ\).</span>
<!-- resolucion -->
El Cu tiene mayor <span class="nw">\(E^\circ\):</span> es el cátodo. Ánodo: <span class="nw">\(\ce{Mg -> Mg^{2+} + 2 e-}\);</span> cátodo: <span class="nw">\(\ce{Cu^{2+} + 2 e- -> Cu}\).</span> Notación: <span class="nw">\(\ce{Mg(s)} \mid \ce{Mg^{2+}} \parallel \ce{Cu^{2+}} \mid \ce{Cu(s)}\).</span>

\[
E^\circ = 0{,}34 - (-2{,}37) = 2{,}71\ \mathrm{V}
\]

\[
\Delta G^\circ = -2 \cdot 96\,500 \cdot 2{,}71 = -523\ \mathrm{kJ}
\]
{{< /resuelto >}}

{{< margen >}}Con \(E^\circ\) en voltios y \(F\) en C/mol, \(\Delta G\) sale en julios.{{< /margen >}}

{{< resuelto "8.6" "¿Qué metales se disuelven en ácido?" >}}
¿Se desprende hidrógeno al echar cinc en ácido clorhídrico? ¿Y cobre?
<!-- resolucion -->
<span class="nw">\(\ce{Zn + 2 H+ -> Zn^{2+} + H2}\):</span> <span class="nw">\(E^\circ = 0 - (-0{,}76) = +0{,}76\ \mathrm{V} > 0\):</span> sí reacciona.

<span class="nw">\(\ce{Cu + 2 H+ -> Cu^{2+} + H2}\):</span> <span class="nw">\(E^\circ = 0 - 0{,}34 = -0{,}34\ \mathrm{V} < 0\):</span> no reacciona. Los metales con \(E^\circ\) negativo desplazan al hidrógeno de los ácidos; los de \(E^\circ\) positivo (Cu, Ag, Au), no. El cobre sí se disuelve en ácido nítrico, porque el oxidante es el \(\ce{NO3-}\) <span class="nw">(\(E^\circ = 0{,}96\ \mathrm{V}\)).</span>
{{< /resuelto >}}

## 8.6 La electrólisis

{{< margen pau >}}Electrólisis: P11 y P20 a P25.{{< /margen >}}

En la **electrólisis** se usa una corriente eléctrica para provocar una reacción redox **no espontánea**: se transforma energía eléctrica en química. Se hace en una **cuba electrolítica**, con dos electrodos conectados a un generador y sumergidos en un electrolito fundido o disuelto, para que los iones puedan moverse.

{{< figura src="electrolisis.svg" alt="Cuba electrolítica con cloruro de sodio fundido y dos electrodos unidos a un generador. Los aniones van al electrodo positivo, el ánodo, donde el cloruro se oxida a cloro; los cationes van al negativo, el cátodo, donde el sodio se reduce." ancho="280" pie="Electrólisis del cloruro de sodio fundido. Los cationes van al cátodo, donde se reducen; los aniones, al ánodo, donde se oxidan." >}}

{{< margen error >}}Pensar que el ánodo es siempre el polo negativo. En la electrólisis el ánodo (oxidación) está unido al polo positivo del generador; en la pila, el ánodo es el polo negativo.{{< /margen >}}

- **Cátodo**, unido al polo **negativo**: llegan los cationes y se **reducen**.
- **Ánodo**, unido al polo **positivo**: llegan los aniones y se **oxidan**.

**Electrólisis en disolución acuosa.** En disolución, también puede reaccionar el agua: en el cátodo puede reducirse a \(\ce{H2}\) y en el ánodo, oxidarse a <span class="nw">\(\ce{O2}\).</span> Por ejemplo, al electrolizar \(\ce{CuSO4}\) acuoso se deposita cobre en el cátodo y se desprende oxígeno en el ánodo: <span class="nw">\(\ce{2 H2O -> O2 + 4 H+ + 4 e-}\).</span>

### Las leyes de Faraday

{{< margen nota "Faraday, 1833" >}}Descubrió que la masa depositada es proporcional a la carga que pasa. La explicación llegó después: cada ion necesita un número fijo de electrones.{{< /margen >}}

La cantidad de sustancia que se deposita o se desprende en un electrodo es proporcional a la carga que circula, <span class="nw">\(Q = I\,t\).</span> Si cada ion intercambia \(n\) electrones:

{{< formula >}}m = \frac{I\,t}{n\,F}\,M{{< /formula >}}

donde \(M\) es la masa molar. El razonamiento es siempre el mismo: carga → moles de electrones <span class="nw">(\(Q/F\))</span> → moles de sustancia (dividiendo por <span class="nw">\(n\))</span> → masa o volumen.

{{< margen nota "Ejemplo 8.7" >}}Un cromado: al pasar 10 A durante 1 h por una disolución de <span class="nw">\(\ce{Cr^{3+}}\),</span> <span class="nw">\(Q = 36\,000\ \mathrm{C}\),</span> 0,373 mol de electrones. Con <span class="nw">\(\ce{Cr^{3+} + 3 e- -> Cr}\),</span> se depositan 0,124 mol de Cr: <span class="nw">\(m = 0{,}124 \cdot 52 = 6{,}5\ \mathrm{g}\).</span>{{< /margen >}}

{{< margen >}}Las piezas en serie reciben la misma carga: si se conectan dos cubas, los moles de electrones son los mismos en las dos.{{< /margen >}}

**Aplicaciones.** La electrólisis permite obtener metales muy reductores, que no se pueden extraer de otra forma (sodio, magnesio, aluminio); refinar el cobre hasta una pureza del 99,99 %; obtener cloro, hidrógeno y sosa a partir de la salmuera, y recubrir objetos con una capa fina de otro metal (**galvanoplastia**: cromado, niquelado, plateado, dorado).

## 8.7 Baterías, pilas de combustible y corrosión

### Pilas y baterías

- Las **pilas primarias** no se pueden recargar: la pila alcalina (cinc y dióxido de manganeso, 1,5 V) o las pilas de botón de plata y de litio.
- Las **baterías** o pilas secundarias son recargables: al cargarlas, una corriente externa invierte la reacción (es una electrólisis). Son la batería de plomo de los coches y las de **ion-litio** de móviles y coches eléctricos, en las que los iones \(\ce{Li+}\) van de un electrodo a otro.

### Pilas de combustible

{{< margen nota "Ventaja" >}}Su único producto es agua y su rendimiento es mayor que el de un motor de combustión. El inconveniente es producir y almacenar el hidrógeno.{{< /margen >}}

En una **pila de combustible** los reactivos se suministran de forma continua desde fuera. La más común usa hidrógeno y oxígeno: en el ánodo, <span class="nw">\(\ce{2 H2 -> 4 H+ + 4 e-}\);</span> en el cátodo, <span class="nw">\(\ce{O2 + 4 H+ + 4 e- -> 2 H2O}\).</span> La reacción global es <span class="nw">\(\ce{2 H2 + O2 -> 2 H2O}\),</span> con <span class="nw">\(E^\circ = 1{,}23\ \mathrm{V}\).</span>

### La corrosión y su prevención

{{< margen pau >}}Corrosión y ánodos de sacrificio: P25.{{< /margen >}}

La **corrosión** es la oxidación de un metal por el ambiente. El hierro, en presencia de agua y oxígeno, forma una pila diminuta: unas zonas del metal hacen de ánodo <span class="nw">(\(\ce{Fe -> Fe^{2+} + 2 e-}\))</span> y otras de cátodo, donde se reduce el oxígeno; el \(\ce{Fe^{2+}}\) acaba formando óxido de hierro(III) hidratado, la herrumbre. Se previene:

- aislando el metal con **pintura**, plástico o aceite;
- recubriéndolo con un metal que se pasiva o que se oxida antes que el hierro: el **galvanizado** es un recubrimiento de cinc;
- con **ánodos de sacrificio**: piezas de un metal más reductor (Zn, Mg, Al) unidas al hierro, que se oxidan en su lugar; el hierro hace de cátodo y queda protegido (**protección catódica**). Se usan en barcos, tuberías y depósitos.

## Así lo pregunta la PAU {.pau}

Seis de las 25 preguntas de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución. Si no se da, <span class="nw">\(F = 96\,500\ \mathrm{C\,mol^{-1}}\).</span>

{{< pau n="1" ref="Junio 2023 · Reserva" apartado="Pregunta B2" >}}
Razone la veracidad o falsedad de las siguientes afirmaciones: *a)* Todas las reacciones de combustión son procesos redox. *b)* El agente oxidante es la especie que dona electrones en un proceso redox. *c)* Cuando el \(\ce{HNO3}\) se transforma en NO, el nitrógeno se oxida.
<!-- solucion -->
*a)* Verdadera: el combustible se oxida y el \(\ce{O2}\) se reduce. *b)* Falsa: el oxidante acepta electrones (y se reduce). *c)* Falsa: el N pasa de +5 a +2; se reduce.
{{< /pau >}}

{{< pau n="4" ref="Junio 2026 · Suplente 1" apartado="Pregunta 2B" >}}
Se construye una pila con un electrodo de cinc metálico sumergido en una disolución de \(\ce{Zn(NO3)2}\) y otro electrodo de plata metálica sumergido en una disolución de <span class="nw">\(\ce{AgNO3}\).</span> *a)* Identifique y escriba las semirreacciones de oxidación y reducción de la pila. *b)* Escriba la notación de la pila. *c)* Escriba la reacción global ajustada y calcule el potencial estándar de la pila. *d)* Razone si se disolverá un trozo de plata metálica en una disolución de <span class="nw">\(\ce{Zn(NO3)2}\).</span> Datos: <span class="nw">\(E^\circ(\ce{Zn^{2+}}/\ce{Zn}) = -0{,}76\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{Ag+}/\ce{Ag}) = 0{,}80\ \mathrm{V}\).</span>
<!-- solucion -->
*a)* Oxidación (ánodo): <span class="nw">\(\ce{Zn -> Zn^{2+} + 2 e-}\);</span> reducción (cátodo): <span class="nw">\(\ce{Ag+ + e- -> Ag}\).</span> *b)* <span class="nw">\(\ce{Zn(s)} \mid \ce{Zn^{2+}(aq)} \parallel \ce{Ag+(aq)} \mid \ce{Ag(s)}\).</span> *c)* <span class="nw">\(\ce{Zn + 2 Ag+ -> Zn^{2+} + 2 Ag}\);</span> <span class="nw">\(E^\circ = 0{,}80 - (-0{,}76) = 1{,}56\ \mathrm{V}\).</span> *d)* No: para <span class="nw">\(\ce{2 Ag + Zn^{2+} -> 2 Ag+ + Zn}\),</span> <span class="nw">\(E^\circ = -0{,}76 - 0{,}80 = -1{,}56\ \mathrm{V} < 0\).</span>
{{< /pau >}}

{{< pau n="8" ref="Junio 2025 · Suplente 2" apartado="Pregunta 2A" >}}
Dados los siguientes potenciales normales de reducción: <span class="nw">\(E^\circ(\ce{Cu^{2+}}/\ce{Cu}) = +0{,}34\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{Ni^{2+}}/\ce{Ni}) = -0{,}25\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{HNO3}/\ce{NO}) = +0{,}96\ \mathrm{V}\).</span> Razone cuáles de las siguientes afirmaciones son verdaderas o falsas: *a)* Cuando se introduce un trozo de Cu metálico en ácido nítrico <span class="nw">(\(\ce{HNO3}\)),</span> el Cu pasa a la disolución como iones <span class="nw">\(\ce{Cu^{2+}}\).</span> *b)* Al introducir Ni metálico en una disolución de <span class="nw">\(\ce{Cu^{2+}}\),</span> el Ni se oxida a <span class="nw">\(\ce{Ni^{2+}}\).</span> *c)* Si se añade Ni metálico a una disolución de ácido nítrico, el Ni no se oxida. *d)* El \(\ce{HNO3}\) es la especie más oxidante.
<!-- solucion -->
*a)* Verdadera: <span class="nw">\(E^\circ = 0{,}96 - 0{,}34 = 0{,}62\ \mathrm{V} > 0\).</span> *b)* Verdadera: <span class="nw">\(E^\circ = 0{,}34 - (-0{,}25) = 0{,}59\ \mathrm{V}\).</span> *c)* Falsa: <span class="nw">\(E^\circ = 0{,}96 - (-0{,}25) = 1{,}21\ \mathrm{V}\);</span> se oxida. *d)* Verdadera: es la de mayor potencial de reducción.
{{< /pau >}}

{{< pau n="14" ref="Julio 2025 · Titular" apartado="Pregunta 3B" >}}
Al hacer reaccionar ácido clorhídrico (HCl) con dicromato de potasio <span class="nw">(\(\ce{K2Cr2O7}\))</span> se forma tricloruro de cromo <span class="nw">(\(\ce{CrCl3}\)),</span> dicloro <span class="nw">(\(\ce{Cl2}\)),</span> cloruro de potasio (KCl) y agua <span class="nw">(\(\ce{H2O}\)).</span> *a)* Ajuste la reacción molecular por el método del ion-electrón. *b)* ¿Qué volumen de HCl del 37 % de riqueza en masa y densidad 1,19 g·mL⁻¹ se necesitará para que reaccionen 7 g de <span class="nw">\(\ce{K2Cr2O7}\)?</span> Datos: Masas atómicas relativas: H = 1; O = 16; Cl = 35,5; K = 39; Cr = 52.
<!-- solucion -->
*a)* Reducción: <span class="nw">\(\ce{Cr2O7^{2-} + 14 H+ + 6 e- -> 2 Cr^{3+} + 7 H2O}\);</span> oxidación: <span class="nw">\(\ce{2 Cl- -> Cl2 + 2 e-}\)</span> (×3). Molecular:

\[
\ce{K2Cr2O7 + 14 HCl -> 2 CrCl3 + 3 Cl2 + 2 KCl + 7 H2O}
\]

*b)* <span class="nw">\(7/294 = 0{,}0238\) mol</span> de dicromato; de HCl, <span class="nw">\(14 \cdot 0{,}0238 = 0{,}333\) mol,</span> 12,2 g. De disolución: <span class="nw">\(12{,}2/0{,}37 = 32{,}9\) g,</span> que ocupan <span class="nw">\(32{,}9/1{,}19 = 27{,}6\) mL.</span>
{{< /pau >}}

{{< pau n="17" ref="Junio 2023 · Suplente" apartado="Pregunta C4" >}}
El permanganato de potasio reacciona con peróxido de hidrógeno en disolución de ácido sulfúrico dando lugar a sulfato de manganeso(II), agua, oxígeno y sulfato de potasio:

\[
\begin{aligned}
&\ce{KMnO4 + H2O2 + H2SO4 ->}\\
&\quad\ce{MnSO4 + H2O + O2 + K2SO4}
\end{aligned}
\]

*a)* Ajuste las ecuaciones iónica y molecular por el método del ion-electrón. *b)* Si se consumen 20 mL de una disolución 0,2 M de \(\ce{KMnO4}\) para valorar 100 mL de \(\ce{H2O2}\) ¿cuál será la concentración del <span class="nw">\(\ce{H2O2}\)?</span>
<!-- solucion -->
*a)* Reducción: <span class="nw">\(\ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\)</span> (×2); oxidación: <span class="nw">\(\ce{H2O2 -> O2 + 2 H+ + 2 e-}\)</span> (×5).

\[
\ce{2 MnO4- + 5 H2O2 + 6 H+ -> 2 Mn^{2+} + 5 O2 + 8 H2O}
\]

\[
\begin{aligned}
&\ce{2 KMnO4 + 5 H2O2 + 3 H2SO4 ->}\\
&\quad\ce{2 MnSO4 + 5 O2 + K2SO4 + 8 H2O}
\end{aligned}
\]

*b)* <span class="nw">\(0{,}020 \cdot 0{,}2 = 4{,}0\cdot 10^{-3}\) mol</span> de <span class="nw">\(\ce{MnO4-}\);</span> de <span class="nw">\(\ce{H2O2}\),</span> <span class="nw">\(\tfrac{5}{2} \cdot 4{,}0\cdot 10^{-3} = 0{,}010\) mol</span> en 0,100 L: 0,10 M.
{{< /pau >}}

{{< pau n="22" ref="Julio 2025 · Suplente 1" apartado="Pregunta 3B" >}}
Queremos platear electroquímicamente una tetera con 15 g de plata haciendo pasar una corriente de 5 A a través de una disolución acuosa de <span class="nw">\(\ce{AgNO3}\).</span> *a)* Escriba la semirreacción de reducción y calcule el tiempo necesario para ello. *b)* Determine la cantidad de oro que se depositará al usar una disolución de <span class="nw">\(\ce{AuCl3}\),</span> utilizando la misma intensidad de corriente que en el apartado anterior durante 45 min. Escriba la semirreacción correspondiente. Datos: <span class="nw">\(F = 96\,500\ \mathrm{C\,mol^{-1}}\);</span> Masas atómicas relativas: Ag = 108; Au = 197.
<!-- solucion -->
*a)* <span class="nw">\(\ce{Ag+ + e- -> Ag}\).</span> <span class="nw">\(15/108 = 0{,}139\) mol</span> de Ag y de electrones: <span class="nw">\(Q = 0{,}139 \cdot 96\,500 = 1{,}34\cdot 10^{4}\ \mathrm{C}\);</span> <span class="nw">\(t = Q/I = 2681\ \mathrm{s}\),</span> unos 44,7 min.

*b)* <span class="nw">\(\ce{Au^{3+} + 3 e- -> Au}\).</span> <span class="nw">\(Q = 5 \cdot 2700 = 13\,500\ \mathrm{C}\),</span> 0,140 mol de electrones y <span class="nw">\(0{,}140/3 = 0{,}0466\) mol</span> de Au: 9,19 g.
{{< /pau >}}

Las 25 preguntas de la PAU, 17 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Redox**

Oxidación: pérdida de electrones (sube el número de oxidación). Reducción: ganancia (baja). El oxidante se reduce; el reductor se oxida.

**Ion-electrón**

Semirreacciones → ajustar átomos → O con <span class="nw">\(\ce{H2O}\),</span> H con \(\ce{H+}\) (en medio básico, con \(\ce{OH-}\) y <span class="nw">\(\ce{H2O}\))</span> → carga con \(e^-\) → igualar electrones y sumar → ecuación molecular.

<span class="nw">\(\ce{MnO4-}\):</span> a \(\ce{Mn^{2+}}\) (5 e⁻) en medio ácido; a \(\ce{MnO2}\) (3 e⁻) en básico. <span class="nw">\(\ce{Cr2O7^{2-}}\):</span> a \(\ce{Cr^{3+}}\) (6 e⁻).

**Pilas**

Ánodo: oxidación, polo −. Cátodo: reducción, polo +. Notación: ánodo | ion ‖ ion | cátodo.

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Potencial y espontaneidad</p><p><span class="nw">\(E^\circ_{\text{pila}} = E^\circ_{\text{cátodo}} - E^\circ_{\text{ánodo}}\)</span> · <span class="nw">\(\Delta G^\circ = -nFE^\circ\):</span> espontánea si <span class="nw">\(E^\circ > 0\).</span></p></div>
<!-- columna -->
**Potenciales**

Mayor <span class="nw">\(E^\circ\):</span> oxidante más fuerte. Menor <span class="nw">\(E^\circ\):</span> reductor más fuerte. Los metales con \(E^\circ < 0\) desplazan al \(\ce{H2}\) de los ácidos.

**Electrólisis**

Reacción no espontánea forzada por una corriente. Cátodo (−): reducción. Ánodo (+): oxidación.

<span class="nw">\(m = \frac{I\,t}{n\,F}\,M\)</span> · carga → moles de \(e^-\) → moles → masa.

**Corrosión**

Pintura, galvanizado, ánodos de sacrificio (Zn, Mg, Al).

**Ideas que suelen preguntar**

- El oxidante gana electrones.
- \(E^\circ\) no se multiplica por los coeficientes.
- En la pila el ánodo es −; en la electrólisis, +.
- El electrolito debe estar fundido o disuelto.
{{< /resumen >}}
