---
title: "Tema 5: Cinética química"
description: "Tema 5 de Química de 2º de Bachillerato: velocidad de reacción, ecuación de velocidad, órdenes y unidades de k, método de las velocidades iniciales, teoría de colisiones, energía de activación, factores, catalizadores y cómo lo pregunta la PAU de Andalucía."
summary: "A qué velocidad ocurre una reacción: ecuación de velocidad, energía de activación, factores y catalizadores, con cuestiones de la PAU."
date: 2026-12-01
weight: 50
tema: 5
materia: ["quimica"]
pdf: "apuntes-cinetica.pdf"
paginas: 14
tags: ["velocidad de reacción", "ecuación de velocidad", "energía de activación", "teoría de colisiones", "catalizadores"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "¿Por qué la gasolina puede pasar años en un bidón, en contacto con el aire, sin arder, y con una chispa se quema en un instante?"
  texto: "La termodinámica dice si una reacción puede ocurrir; la cinética, a qué velocidad. Para reaccionar, las moléculas tienen que chocar con energía suficiente para superar una barrera, la energía de activación. La chispa da a unas pocas moléculas esa energía, y el calor de su combustión se la da a las siguientes."
  figura: "apertura.svg"
  figura_alt: "Gráfica de la concentración de un reactivo frente al tiempo a dos temperaturas: a 35 °C la curva baja mucho más deprisa que a 25 °C."
  cita:
    texto: "Un catalizador es toda sustancia que modifica la velocidad de una reacción química sin aparecer en sus productos finales."
    autor: "Wilhelm Ostwald"
    obra: "definición de 1894; premio Nobel en 1909"
  pau:
    n: 14
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen una cuestión de cinética: la ecuación de velocidad y sus unidades, los factores y los catalizadores."
---

{{< katex >}}

## 5.1 La velocidad de reacción

Algunas reacciones son casi instantáneas, como una explosión o la precipitación del cloruro de plata; otras tardan años, como la oxidación del hierro. La **cinética química** estudia la velocidad de las reacciones, los factores de los que depende y el camino por el que ocurren.

### Definición

{{< margen nota "Velocidad media" >}}Si la concentración de A pasa de 0,50 a 0,30 M en 40 s, la velocidad media de desaparición de A es <span class="nw">\(0{,}20/40 = 5{,}0\cdot 10^{-3}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>{{< /margen >}}

La velocidad de una reacción mide cuánto cambia la concentración de reactivos o productos por unidad de tiempo. Como cada sustancia se consume o se forma según su coeficiente, para la reacción

\[
a\,\ce{A} + b\,\ce{B} \longrightarrow c\,\ce{C} + d\,\ce{D}
\]

se define una única velocidad de reacción dividiendo por los coeficientes:

{{< formula >}}\begin{aligned} v &= -\frac{1}{a}\frac{\mathrm{d}[\ce{A}]}{\mathrm{d}t} = -\frac{1}{b}\frac{\mathrm{d}[\ce{B}]}{\mathrm{d}t}\\ &= \frac{1}{c}\frac{\mathrm{d}[\ce{C}]}{\mathrm{d}t} = \frac{1}{d}\frac{\mathrm{d}[\ce{D}]}{\mathrm{d}t}\end{aligned}{{< /formula >}}

{{< margen pau >}}Relación entre las velocidades de las sustancias: P2 d), P7 a), P11 a) y P15 c).{{< /margen >}}

El signo menos hace positiva la velocidad, porque la concentración de los reactivos disminuye. Se mide en mol·L⁻¹·s⁻¹.

{{< figura src="curvas.svg" alt="Gráfica de concentración frente al tiempo: la del reactivo A baja cada vez más despacio y la del producto C sube cada vez más despacio. En un punto de la curva de A se ha dibujado la tangente, cuya pendiente es la velocidad en ese instante." ancho="380" pie="Al principio la reacción es rápida; luego se frena porque quedan menos reactivos. La velocidad en un instante es la pendiente de la tangente a la curva." >}}

{{< margen error >}}Pensar que la velocidad es constante durante la reacción. Disminuye a medida que se consumen los reactivos (salvo en una reacción de orden cero).{{< /margen >}}

La velocidad no es constante: es máxima al principio y disminuye a medida que se gastan los reactivos. La **velocidad instantánea** es la pendiente de la curva concentración-tiempo en un instante; la que se mide al principio se llama **velocidad inicial**.

{{< margen nota "Ejemplo 5.1" >}}En <span class="nw">\(\ce{N2 + 3 H2 -> 2 NH3}\),</span> si el \(\ce{H2}\) desaparece a 0,060 mol·L⁻¹·s⁻¹, la velocidad de reacción es \(0{,}060/3 = 0{,}020\) y el \(\ce{NH3}\) se forma a <span class="nw">\(2 \cdot 0{,}020 = 0{,}040\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>{{< /margen >}}

## 5.2 La ecuación de velocidad

La velocidad depende de las concentraciones de los reactivos. La relación se obtiene **experimentalmente** y se llama **ecuación de velocidad** (o ley de velocidad):

{{< formula >}}v = k\,[\ce{A}]^{\alpha}\,[\ce{B}]^{\beta}{{< /formula >}}

- \(\alpha\) y \(\beta\) son los **órdenes parciales** respecto de A y B; su suma, <span class="nw">\(\alpha + \beta\),</span> es el **orden total**. Suelen ser números enteros pequeños (0, 1, 2) y **no tienen por qué coincidir con los coeficientes** de la ecuación química.
- \(k\) es la **constante de velocidad**. No depende de las concentraciones, pero sí de la reacción, de la **temperatura** y de la presencia de un **catalizador**.

{{< margen nota "Orden cero" >}}Si una reacción es de orden cero respecto de un reactivo, su concentración no influye en la velocidad: <span class="nw">\([\ce{A}]^0 = 1\).</span>{{< /margen >}}
{{< margen error >}}Escribir la ecuación de velocidad con los coeficientes de la reacción ajustada. Solo es correcto en las reacciones elementales; en general, los órdenes son datos experimentales.{{< /margen >}}
{{< margen pau >}}Ecuación de velocidad y órdenes: P1 a) y d), P2 a), P5 a), P8, P9 a), P10 a), P11 c), P15 a), P16 a), P17 a) y P18 b).{{< /margen >}}

Por ejemplo, para \(\ce{2 NO(g) + 2 H2(g) -> N2(g) + 2 H2O(g)}\) se ha medido <span class="nw">\(v = k\,[\ce{NO}]^2\,[\ce{H2}]\):</span> el orden respecto del \(\ce{H2}\) es 1, aunque su coeficiente es 2.

### Las unidades de k

{{< margen pau >}}Unidades de <span class="nw">\(k\):</span> P2 b), P5 b), P8 c), P9 b), P13, P14 a), P15 b) y P17 b).{{< /margen >}}

La velocidad siempre se mide en mol·L⁻¹·s⁻¹, así que las unidades de \(k\) dependen del orden total. Se obtienen despejando <span class="nw">\(k = v / ([\ce{A}]^{\alpha}[\ce{B}]^{\beta})\):</span>

| Orden total | Ejemplo | Unidades de \(k\) |
| :---: | :--- | :--- |
| 0 | \(v = k\) | mol·L⁻¹·s⁻¹ |
| 1 | \(v = k\,[\ce{A}]\) | s⁻¹ |
| 2 | \(v = k\,[\ce{A}]^2\) o \(v = k\,[\ce{A}][\ce{B}]\) | L·mol⁻¹·s⁻¹ |
| 3 | \(v = k\,[\ce{A}]^2[\ce{B}]\) | L²·mol⁻²·s⁻¹ |

{{< margen >}}En las reacciones entre gases, reducir el volumen (o aumentar la presión) aumenta las concentraciones de todos los gases a la vez.{{< /margen >}}

{{< resuelto "5.2" "Usar la ecuación de velocidad" >}}
La reacción \(\ce{2 NO(g) + O2(g) -> 2 NO2(g)}\) tiene la ecuación de velocidad <span class="nw">\(v = k\,[\ce{NO}]^2[\ce{O2}]\),</span> con \(k = 7{,}1\cdot 10^{3}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}\) a cierta temperatura. *a)* Calcula la velocidad cuando \([\ce{NO}] = 0{,}010\ \mathrm{M}\) y <span class="nw">\([\ce{O2}] = 0{,}020\ \mathrm{M}\).</span> *b)* ¿Cómo cambia la velocidad si el volumen del recipiente se reduce a la mitad?
<!-- resolucion -->
*a)* \(v\) \(= 7{,}1\cdot 10^{3} \cdot (0{,}010)^2 \cdot 0{,}020\) <span class="nw">\(= 1{,}4\cdot 10^{-2}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>

*b)* Al reducir el volumen a la mitad, las dos concentraciones se duplican:

\[
v' = k\,(2[\ce{NO}])^2\,(2[\ce{O2}]) = 2^2 \cdot 2 \cdot v = 8v
\]

La velocidad se multiplica por 8.
{{< /resuelto >}}

### El método de las velocidades iniciales

Para obtener los órdenes se hacen varios experimentos cambiando la concentración de un solo reactivo cada vez y se mide la velocidad inicial. Si al duplicar [A] la velocidad se duplica, el orden respecto de A es 1; si se cuadruplica, 2; si no cambia, 0.

{{< resuelto "5.3" "Obtener la ecuación de velocidad" >}}
Para la reacción \(\ce{A + B -> C}\) se han medido estas velocidades iniciales. Determina la ecuación de velocidad y el valor de <span class="nw">\(k\).</span>

| Experimento | \([\ce{A}]_0\) (M) | \([\ce{B}]_0\) (M) | \(v_0\) (mol·L⁻¹·s⁻¹) |
| :---: | :---: | :---: | :---: |
| 1 | 0,10 | 0,10 | \(2{,}0\cdot 10^{-3}\) |
| 2 | 0,20 | 0,10 | \(8{,}0\cdot 10^{-3}\) |
| 3 | 0,10 | 0,20 | \(4{,}0\cdot 10^{-3}\) |
<!-- resolucion -->
De 1 a 2 se duplica [A] con [B] constante y la velocidad se multiplica por <span class="nw">\(4 = 2^2\):</span> orden 2 respecto de A. De 1 a 3 se duplica [B] y la velocidad se duplica: orden 1 respecto de B. Por tanto, <span class="nw">\(v = k\,[\ce{A}]^2[\ce{B}]\),</span> de orden total 3. Con el experimento 1:

\[
k = \frac{v}{[\ce{A}]^2[\ce{B}]} = \frac{2{,}0\cdot 10^{-3}}{(0{,}10)^2 \cdot 0{,}10} = 2{,}0\ \mathrm{L^2\,mol^{-2}\,s^{-1}}
\]
{{< /resuelto >}}

### Mecanismos de reacción

{{< margen nota "Molecularidad" >}}Número de partículas que chocan en una etapa elemental. Casi siempre es 1 o 2: es muy improbable que tres partículas choquen a la vez.{{< /margen >}}

La mayoría de las reacciones no ocurren en un solo paso, sino en una serie de **etapas elementales**, que forman el **mecanismo** de la reacción. En una etapa elemental, los órdenes sí coinciden con los coeficientes. Si una etapa es mucho más lenta que las demás, es la **etapa limitante**: la velocidad de la reacción global es la de esa etapa.

{{< margen pau >}}Reacciones elementales: P1 y P17.{{< /margen >}}

Por eso, si el enunciado dice que una reacción es **elemental**, su ecuación de velocidad se escribe con los coeficientes: para la etapa elemental <span class="nw">\(\ce{CO + Cl2 -> COCl2}\),</span> <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}]\).</span>

## 5.3 Teoría de colisiones y energía de activación

### Teoría de colisiones

Para que dos moléculas reaccionen tienen que **chocar**. Pero en un gas se producen miles de millones de choques por segundo, y si todos dieran lugar a reacción, todas las reacciones serían instantáneas. Solo son **choques eficaces** los que cumplen dos condiciones:

- Las moléculas chocan con una **energía suficiente** para romper los enlaces: igual o mayor que la **energía de activación**, <span class="nw">\(E_a\).</span>
- Chocan con la **orientación adecuada**, de modo que los átomos que tienen que unirse queden en contacto.

### El complejo activado

{{< margen nota "Teoría del estado de transición" >}}Explica la reacción a través del complejo activado, una especie inestable con enlaces a medio romper y a medio formar, que dura un instante.{{< /margen >}}

Durante el choque eficaz se forma una agrupación de máxima energía, el **complejo activado**, que puede descomponerse dando los productos o volver a los reactivos. La energía de activación es la diferencia de energía entre el complejo activado y los reactivos: es la **barrera** que hay que superar.

{{< figura src="perfil.svg" alt="Perfil de energía de una reacción exotérmica: la curva sube desde los reactivos hasta un máximo, el complejo activado, y baja hasta los productos, más abajo que los reactivos. Se marcan Ea (de los reactivos al máximo), Ea' (de los productos al máximo) y ΔH." ancho="340" pie="Perfil de energía de una reacción exotérmica. Cuanto más alta es la barrera, \(E_a\), más lenta es la reacción." >}}

{{< margen pau >}}Energías de activación directa e inversa: P21 b).{{< /margen >}}

La reacción inversa también tiene que pasar por el complejo activado. Las dos energías de activación y la entalpía están relacionadas:

{{< formula >}}\Delta H = E_a - E_a'{{< /formula >}}

En una reacción exotérmica, la energía de activación inversa es mayor que la directa; en una endotérmica, menor. Por ejemplo (ejemplo 5.4 del PDF), si \(E_a = 120\ \mathrm{kJ\,mol^{-1}}\) y <span class="nw">\(\Delta H = -40\ \mathrm{kJ\,mol^{-1}}\),</span> <span class="nw">\(E_a' = E_a - \Delta H = 160\ \mathrm{kJ\,mol^{-1}}\):</span> desde los productos, la barrera es 40 kJ más alta.

{{< margen error >}}Relacionar la velocidad con <span class="nw">\(\Delta H\).</span> Una reacción muy exotérmica puede ser lentísima si su energía de activación es alta: la velocidad depende de la barrera, no de la diferencia entre reactivos y productos.{{< /margen >}}

**Velocidad y espontaneidad.** La termodinámica y la cinética responden a preguntas distintas. La combustión de la gasolina es muy espontánea <span class="nw">\((\Delta G \ll 0)\),</span> pero su energía de activación es alta y, sin chispa, no ocurre a una velocidad apreciable.

## 5.4 Factores que influyen en la velocidad

{{< margen pau >}}Factores: P5 c), P7 b), P9 c), P10 c), P14 c), P16 b), P18 c) y P19 c) y d).{{< /margen >}}

Todos los factores se explican con la teoría de colisiones: aumentan la velocidad si aumentan el número de choques eficaces por segundo.

### Naturaleza de los reactivos

Las reacciones en las que se rompen pocos enlaces, o enlaces débiles, son rápidas: las reacciones entre iones en disolución (precipitaciones, neutralizaciones) son casi instantáneas. Las que exigen romper muchos enlaces covalentes, como las de las sustancias orgánicas, suelen ser lentas.

### Concentración y presión

Al aumentar la concentración de los reactivos hay más partículas por unidad de volumen y más choques por segundo; la ecuación de velocidad dice cuánto aumenta. En los gases, aumentar la presión reduciendo el volumen aumenta las concentraciones y, con ellas, la velocidad (salvo que la reacción sea de orden cero).

### Temperatura

{{< margen >}}Como orientación, en muchas reacciones la velocidad se duplica o triplica al subir la temperatura 10 °C.{{< /margen >}}

Al aumentar la temperatura, la velocidad aumenta mucho. Las moléculas se mueven más deprisa y chocan más veces, pero, sobre todo, aumenta mucho la **fracción de moléculas con energía igual o mayor que \(E_a\)**.

{{< figura src="maxwell.svg" alt="Dos curvas de distribución de energías de las moléculas: a T1 la curva es más alta y estrecha; a T2, mayor que T1, más baja y extendida hacia energías altas. Por encima de la energía de activación, el área bajo la curva de T2 es mucho mayor." ancho="360" pie="Distribución de energías de las moléculas a dos temperaturas. A mayor temperatura, la fracción de moléculas con energía mayor que \(E_a\) (área coloreada) es mucho mayor." >}}

{{< margen nota "Arrhenius, 1889" >}}Svante Arrhenius, químico sueco, obtuvo esta ecuación empíricamente. \(A\) es el factor de frecuencia, relacionado con el número de choques y su orientación.{{< /margen >}}

La constante de velocidad aumenta con la temperatura según la **ecuación de Arrhenius**:

{{< formula >}}k = A\,e^{-E_a/RT}{{< /formula >}}

Cuanto **mayor** es la temperatura y **menor** la energía de activación, mayor es <span class="nw">\(k\).</span>

{{< ampliacion "Cuánto aumenta la velocidad con la temperatura" >}}
Para una reacción con <span class="nw">\(E_a = 50\ \mathrm{kJ\,mol^{-1}}\),</span> al pasar de 25 °C a 35 °C:

\[
\begin{aligned}
\frac{k_{308}}{k_{298}} &= e^{\frac{E_a}{R}\left(\frac{1}{298} - \frac{1}{308}\right)}\\
&= e^{\frac{50\,000}{8{,}31}\cdot 1{,}09\cdot 10^{-4}} = e^{0{,}66} \approx 1{,}9
\end{aligned}
\]

La velocidad casi se duplica con solo 10 °C más. Por eso los alimentos se conservan mucho más tiempo en el frigorífico y aún más en el congelador.
{{< /ampliacion >}}

### Superficie de contacto

En las reacciones en las que interviene un sólido, solo reaccionan las partículas de su superficie. Cuanto más dividido está el sólido, mayor es la superficie de contacto y más rápida la reacción: un trozo de hierro se oxida en meses, pero el hierro en polvo fino arde en el aire; las astillas prenden antes que un tronco.

### Catalizadores

Los catalizadores aumentan la velocidad sin consumirse. Por su importancia, los estudiamos aparte.

{{< resuelto "5.5" "Un comprimido efervescente" >}}
Explica por qué un comprimido efervescente se disuelve antes si se tritura y si el agua está caliente.
<!-- resolucion -->
Al triturarlo aumenta la superficie de contacto con el agua: hay más partículas expuestas y más choques por segundo. Al calentar el agua, las partículas se mueven más rápido y, sobre todo, es mayor la fracción de choques con energía suficiente para superar la energía de activación. Los dos factores aumentan el número de choques eficaces.
{{< /resuelto >}}

## 5.5 Los catalizadores

{{< margen pau >}}Catalizadores: P3 d), P17 c), P19 b), P20 c), P21 c) y P22.{{< /margen >}}

Un **catalizador** es una sustancia que aumenta la velocidad de una reacción sin consumirse en ella: se recupera intacto al final. Actúa proporcionando un **camino alternativo** (un mecanismo distinto) con una **energía de activación menor**.

{{< figura src="catalizador.svg" alt="Dos perfiles de energía de la misma reacción: sin catalizador, con un máximo alto; con catalizador, en trazo discontinuo, con un máximo más bajo. Los reactivos y los productos están a la misma altura en los dos, así que ΔH es igual." ancho="340" pie="Un catalizador rebaja la barrera de energía de activación. No cambia la energía de los reactivos ni la de los productos, y por tanto tampoco \(\Delta H\)." >}}

{{< clave "Lo que hace y lo que no hace un catalizador" >}}
**Sí**: disminuye la energía de activación y aumenta la velocidad; rebaja por igual la barrera de la reacción directa y la de la inversa, así que acelera las dos.

**No**: no se consume, no cambia \(\Delta H\) ni <span class="nw">\(\Delta G\),</span> no hace espontánea una reacción que no lo es y no modifica la posición del equilibrio (solo hace que se alcance antes).
{{< /clave >}}

{{< margen error >}}Decir que un catalizador «aporta energía» o que «disminuye la entalpía». Solo cambia el camino de la reacción.{{< /margen >}}

**Inhibidores.** Algunas sustancias disminuyen la velocidad de una reacción: son los inhibidores. Se usan, por ejemplo, como conservantes en los alimentos o como anticorrosivos.

### Tipos de catalizadores y aplicaciones

- **Homogéneos**: están en la misma fase que los reactivos, normalmente en disolución (los ácidos que catalizan la esterificación).
- **Heterogéneos**: están en otra fase, casi siempre un sólido sobre cuya superficie se adsorben los reactivos. Son los más usados en la industria: hierro en la síntesis del amoníaco (proceso Haber-Bosch); óxido de vanadio(V), <span class="nw">\(\ce{V2O5}\),</span> en la fabricación del ácido sulfúrico (método de contacto); platino, paladio y rodio en los catalizadores de los coches, que transforman <span class="nw">\(\ce{CO}\),</span> óxidos de nitrógeno e hidrocarburos sin quemar en <span class="nw">\(\ce{CO2}\),</span> \(\ce{N2}\) y <span class="nw">\(\ce{H2O}\);</span> níquel en la hidrogenación de aceites vegetales para fabricar margarinas.
- **Biológicos**: las **enzimas**, proteínas que catalizan las reacciones de los seres vivos con una eficacia y una selectividad enormes. Cada enzima actúa sobre una sustancia concreta, su sustrato.

{{< margen >}}Gracias al hierro, la síntesis del amoníaco se hace a unos 450 °C. A esa temperatura el equilibrio es menos favorable que en frío, pero sin catalizador la reacción sería demasiado lenta (tema 6).{{< /margen >}}

En la industria, el catalizador permite trabajar a temperaturas más bajas, ahorrando energía y obteniendo más producto cuando la temperatura alta perjudicaría al equilibrio.

## Así lo pregunta la PAU {.pau}

Cinco de las 22 cuestiones de la PAU de Andalucía que trae el PDF (las de 2020-2026 y una selección de las de 2012-2019, que son muy parecidas), con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Pregunta 2B" >}}
Dada la ecuación elemental <span class="nw">\(\ce{CO + Cl2 -> COCl2}\),</span> justifique si son verdaderas o falsas las siguientes afirmaciones: *a)* Su ecuación de velocidad es <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}][\ce{COCl2}]\).</span> *b)* La velocidad de reacción varía durante el transcurso de la reacción. *c)* La constante \(k\) es independiente de la temperatura. *d)* Si duplicamos la concentración de \(\ce{Cl2}\) la velocidad se duplica.
<!-- solucion -->
*a)* Falsa: al ser elemental, <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}]\);</span> los productos no aparecen. *b)* Verdadera: disminuye al gastarse los reactivos. *c)* Falsa: aumenta con la temperatura (Arrhenius). *d)* Verdadera: el orden respecto del \(\ce{Cl2}\) es 1.
{{< /pau >}}

{{< pau n="3" ref="Junio 2025 · Suplente 2" apartado="Pregunta 2B" >}}
La reacción \(\ce{A + 2 B -> C}\) es de primer orden respecto a cada uno de los reactivos. Cuando la concentración de A es 0,2 M y la de B es 0,8 M, la velocidad de formación de C es <span class="nw">\(5{,}6\cdot 10^{-1}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *a)* Determine la constante de velocidad. *b)* ¿Cuánto valdrá la velocidad en el momento en que \([\ce{A}] = 0{,}1\ \mathrm{mol\,L^{-1}}\) y \([\ce{B}] = 0{,}4\ \mathrm{mol\,L^{-1}}\)? *c)* ¿Cuál es el orden total de la reacción? *d)* Razone cómo afectaría a la velocidad de la reacción la adición de un catalizador.
<!-- solucion -->
*a)* El coeficiente de C es 1, así que <span class="nw">\(v = 0{,}56\):</span> <span class="nw">\(k = 0{,}56/(0{,}2 \cdot 0{,}8) = 3{,}5\ \mathrm{L\,mol^{-1}\,s^{-1}}\).</span> *b)* <span class="nw">\(v = 3{,}5 \cdot 0{,}1 \cdot 0{,}4 = 0{,}14\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *c)* 2. *d)* La aumentaría: rebaja la energía de activación y aumenta <span class="nw">\(k\).</span>
{{< /pau >}}

{{< pau n="10" ref="Junio 2021 · Suplente" apartado="Pregunta B2" >}}
Para la siguiente reacción: <span class="nw">\(\ce{2 NO(g) + 2 H2(g) -> N2(g) + 2 H2O(g)}\),</span> la ecuación de velocidad hallada experimentalmente es: <span class="nw">\(v = k\,[\ce{NO}]^2\,[\ce{H2}]\).</span> *a)* ¿Cuáles son los órdenes parciales de reacción? ¿Y el orden total? *b)* Si la constante de velocidad para esta reacción a 1000 K es <span class="nw">\(6{,}0\cdot 10^{4}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}\),</span> calcule la velocidad de reacción cuando \([\ce{NO}] = 0{,}015\ \mathrm{M}\) y <span class="nw">\([\ce{H2}] = 0{,}035\ \mathrm{M}\).</span> *c)* ¿Cómo afectará a la velocidad de reacción un aumento de la presión, si se mantiene constante la temperatura? Justifique la respuesta.
<!-- solucion -->
*a)* 2 respecto del NO y 1 respecto del <span class="nw">\(\ce{H2}\);</span> orden total 3. *b)* \(v\) \(= 6{,}0\cdot 10^{4} \cdot (0{,}015)^2 \cdot 0{,}035\) <span class="nw">\(= 0{,}47\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *c)* Aumenta: al aumentar la presión aumentan las concentraciones de los gases.
{{< /pau >}}

{{< pau n="19" ref="Julio 2026 · Suplente 1" apartado="Pregunta 2B" >}}
Indique, de forma razonada, si las siguientes afirmaciones son verdaderas o falsas: *a)* El valor de la energía de activación no afecta a la constante de velocidad. *b)* La adición de un catalizador afecta a la reacción directa pero no a la inversa. *c)* El aluminio en polvo arde más rápidamente que una pieza de aluminio. *d)* El tiempo de conservación de un alimento congelado depende de la temperatura del congelador.
<!-- solucion -->
*a)* Falsa: por la ecuación de Arrhenius, cuanto mayor es <span class="nw">\(E_a\),</span> menor es <span class="nw">\(k\).</span> *b)* Falsa: rebaja por igual las dos barreras y acelera las dos reacciones. *c)* Verdadera: mayor superficie de contacto. *d)* Verdadera: a menor temperatura, las reacciones de descomposición son más lentas.
{{< /pau >}}

{{< pau n="21" ref="2012 · Modelo 3" apartado="Opción B, cuestión 3" >}}
En una reacción endotérmica: *a)* Dibuja el diagrama entálpico de la reacción. *b)* ¿Cuál es mayor, la energía de activación directa o la inversa? *c)* ¿Cómo afectará al diagrama anterior la adición de un catalizador?
<!-- solucion -->
*a)* Como la figura del apartado 5.3, pero con los productos por encima de los reactivos. *b)* La directa: <span class="nw">\(E_a = E_a' + \Delta H\),</span> con <span class="nw">\(\Delta H > 0\).</span> *c)* Baja el máximo (y con él las dos energías de activación); \(\Delta H\) no cambia.
{{< /pau >}}

Las 22 cuestiones de la PAU, 14 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Velocidad**

\(v = -\frac{1}{a}\frac{\mathrm{d}[\ce{A}]}{\mathrm{d}t} = \frac{1}{c}\frac{\mathrm{d}[\ce{C}]}{\mathrm{d}t}\) (mol·L⁻¹·s⁻¹). Disminuye a medida que se gastan los reactivos.

**Ecuación de velocidad**

<span class="nw">\(v = k\,[\ce{A}]^{\alpha}[\ce{B}]^{\beta}\):</span> órdenes experimentales (iguales a los coeficientes solo si la reacción es elemental).

Unidades de <span class="nw">\(k\):</span> orden 1, s⁻¹ · orden 2, L·mol⁻¹·s⁻¹ · orden 3, L²·mol⁻²·s⁻¹

Velocidades iniciales: duplicar [A] → ×2 (orden 1), ×4 (orden 2), igual (orden 0).

**Energía de activación**

Choques eficaces: energía ≥ \(E_a\) y orientación adecuada. <span class="nw">\(\Delta H = E_a - E_a'\).</span>
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Arrhenius</p><p><span class="nw">\(k = A\,e^{-E_a/RT}\):</span> más \(T\) o menos <span class="nw">\(E_a\),</span> mayor <span class="nw">\(k\).</span></p></div>

**Factores**

Naturaleza · concentración y presión · temperatura · superficie de contacto · catalizadores.

**Catalizadores**

Camino alternativo con menor <span class="nw">\(E_a\).</span> Aceleran la directa y la inversa. No cambian <span class="nw">\(\Delta H\),</span> \(\Delta G\) ni el equilibrio. Homogéneos, heterogéneos y enzimas.

**Ideas que suelen preguntar**

- Los órdenes no son los coeficientes (salvo en las elementales).
- \(k\) depende de \(T\) y del catalizador, no de las concentraciones.
- Una reacción espontánea puede ser lentísima.
- Reducir el volumen a la mitad: se duplican todas las concentraciones.
{{< /resumen >}}
