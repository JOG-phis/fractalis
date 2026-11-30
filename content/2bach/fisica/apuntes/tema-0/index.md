---
title: "Tema 0: Trabajo y energía"
description: "Tema 0 de Física de 2º de Bachillerato (repaso de 1º): fuerzas en el plano inclinado, trabajo, teorema de la energía cinética, energía potencial, conservación de la energía y cómo lo pregunta la PAU de Andalucía."
summary: "Repaso de 1º: fuerzas, trabajo, energía cinética y potencial y conservación de la energía, con ejercicios de la PAU."
date: 2026-11-29
weight: 1                           # el tema 0 no puede llevar weight 0 (Hugo lo trata como «sin peso» y lo manda al final)
tema: 0
materia: ["fisica"]
pdf: "apuntes-trabajo-energia.pdf"
paginas: 17
tags: ["trabajo", "energía cinética", "energía potencial", "conservación de la energía", "rozamiento"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Repaso de 1º de Bachillerato"
  pregunta: "¿Por qué una vagoneta nunca vuelve a subir tan alto como el punto desde el que salió?"
  texto: "La energía no desaparece: cambia de forma. Seguirle la pista —de potencial a cinética, de cinética a calor— es la manera más corta de resolver muchos problemas de movimiento."
  figura: "apertura.svg"
  figura_alt: "Una vagoneta en una montaña rusa en tres puntos, A (arriba), B (abajo) y C (a media altura), y debajo, para cada punto, una barra con la energía potencial, la cinética y el calor disipado por el rozamiento: la suma es siempre la misma, pero en C ya se ha perdido parte como calor."
  cita:
    texto: "Es importante darse cuenta de que, en la física actual, no sabemos qué es la energía."
    autor: "Richard Feynman"
    obra: "The Feynman Lectures on Physics, 1963"
  pau:
    n: 28
    de: 39
    texto: "exámenes de Andalucía desde 2020 traen un apartado de este tema, casi siempre en el bloque A."
---

{{< katex >}}

## 0.1 Las fuerzas de cada problema

Casi todos los problemas de energía de la PAU parten de la misma escena: un cuerpo que sube o baja por un plano inclinado, o que se arrastra por el suelo. Antes de hablar de energía hay que saber qué fuerzas actúan sobre él y cuánto vale cada una. Es el repaso de dinámica de 1º que vamos a necesitar en todo el tema.

### El diagrama de fuerzas

{{< margen pau >}}«Realice un esquema de las fuerzas…» aparece en casi todos los problemas y suele valer 0,25 puntos. Lo piden P7, P8, P9 y P11 a P14.{{< /margen >}}
{{< margen error >}}Dibujar una «fuerza del movimiento» en el sentido de la velocidad. Si el cuerpo se mueve con velocidad constante, las fuerzas se equilibran: no hace falta ninguna fuerza a favor del movimiento.{{< /margen >}}

Se dibuja el cuerpo aislado y, sobre él, todas las fuerzas que le hacen otros cuerpos, cada una como un vector con su origen en el cuerpo. No se dibujan las fuerzas que el cuerpo hace sobre los demás: la velocidad no es una fuerza.

| Fuerza | Dirección y sentido | Módulo |
| :--- | :--- | :--- |
| **Peso**, \(\vec P\) | Vertical, hacia abajo | \(P = m\,g\) |
| **Normal**, \(\vec N\) | Perpendicular a la superficie, hacia fuera | De la 2.ª ley en el eje perpendicular |
| **Rozamiento**, \(\vec F_r\) | Paralela a la superficie, opuesta a la velocidad | \(F_r = \mu\,N\) |
| **Tensión**, \(\vec T\) | A lo largo de la cuerda, tirando del cuerpo | Del enunciado o de la 2.ª ley |
| **Fuerza aplicada**, \(\vec F\) | La que indique el enunciado | Del enunciado |

{{< margen >}}En todos los temas: peso en <span class="c-peso">tinta</span>, normal en <span class="c-normal">verde</span>, rozamiento en <span class="c-rozamiento">naranja</span> y fuerza aplicada en <span class="c-aplicada">ocre</span>.{{< /margen >}}

Con el diagrama hecho, se elige un sistema de ejes y se aplica la segunda ley de Newton en cada eje: <span class="nw">\(\sum F_x = m\,a\),</span> y \(\sum F_y = 0\) si el cuerpo no se separa de la superficie.

### El plano inclinado

Se toma el eje \(x\) paralelo al plano y el eje \(y\) perpendicular a él. Así la normal y el rozamiento quedan sobre los ejes, y solo hay que descomponer el peso:

\[
P_x = m\,g\operatorname{sen}\alpha \qquad\qquad P_y = m\,g\cos\alpha
\]

{{< figura src="plano-inclinado.svg" alt="Bloque que sube por un plano inclinado un ángulo alfa. Sobre él actúan el peso, vertical hacia abajo, con sus componentes Px a lo largo del plano y Py perpendicular a él; la normal, perpendicular al plano; y el rozamiento, hacia abajo del plano, contrario a la velocidad." ancho="470" pie="Bloque que *sube* por un plano inclinado con rozamiento. \(P_x\) y \(P_y\) son las componentes del peso, no fuerzas nuevas. El ángulo entre \(\vec P\) y \(P_y\) es el mismo \(\alpha\) del plano: sus lados son perpendiculares a los del plano." >}}

{{< margen error >}}Cambiar seno y coseno en \(P_x\) y <span class="nw">\(P_y\).</span> Compruébalo con <span class="nw">\(\alpha = 0\):</span> en un suelo horizontal, \(P_x\) tiene que valer cero.{{< /margen >}}

Como el bloque no se separa del plano, en el eje \(y\) las fuerzas se equilibran:

{{< formula >}}N = m\,g\cos\alpha \;\Longrightarrow\; F_r = \mu\,m\,g\cos\alpha{{< /formula >}}

{{< margen pau >}}Plano inclinado con rozamiento: P7, P8, P11, P14 y P15.{{< /margen >}}

El rozamiento siempre se opone a la velocidad. Por eso su sentido cambia según el bloque suba o baje, y con él la aceleración:

- **Sube:** \(P_x\) y \(F_r\) apuntan hacia abajo del plano y las dos frenan al bloque.
- **Baja:** \(P_x\) lo acelera y <span class="nw">\(F_r\),</span> que ahora apunta hacia arriba, lo frena.

\[
\begin{aligned}
a_{\text{sube}} &= -\,g\,(\operatorname{sen}\alpha + \mu\cos\alpha)\\
a_{\text{baja}} &= g\,(\operatorname{sen}\alpha - \mu\cos\alpha)
\end{aligned}
\]

### Tirar de un cuerpo con una fuerza inclinada

{{< margen pau >}}Una maleta arrastrada con una correa (P9) y un bloque frenado por una fuerza inclinada hacia atrás (P12).{{< /margen >}}

Si la fuerza \(\vec F\) forma un ángulo \(\theta\) con el suelo, su componente vertical \(F\operatorname{sen}\theta\) ayuda a levantar el cuerpo y la normal disminuye. En el eje vertical:

\[
\begin{aligned}
N + F\operatorname{sen}\theta - m\,g &= 0\\
N &= m\,g - F\operatorname{sen}\theta
\end{aligned}
\]

{{< figura src="fuerza-inclinada.svg" alt="Bloque sobre el suelo del que se tira con una fuerza F que forma un ángulo theta con la horizontal; actúan también el peso, la normal y el rozamiento, hacia atrás." ancho="330" pie="Cuerpo arrastrado con una fuerza que forma un ángulo \(\theta\) con el suelo." >}}

{{< clave >}}
La normal **no siempre** vale <span class="nw">\(m\,g\).</span> Vale \(m\,g\) solo en un suelo horizontal sin otras fuerzas verticales; en el plano inclinado vale <span class="nw">\(m\,g\cos\alpha\),</span> y si se tira hacia arriba con un ángulo, <span class="nw">\(m\,g - F\operatorname{sen}\theta\).</span> Como <span class="nw">\(F_r = \mu N\),</span> un error en la normal arrastra un error en el rozamiento y en todo el balance de energía.
{{< /clave >}}

## 0.2 El trabajo de una fuerza

Una fuerza realiza trabajo cuando su punto de aplicación se desplaza y la fuerza tiene una componente en la dirección del desplazamiento. Para una fuerza constante y un desplazamiento rectilíneo, el trabajo es el producto escalar de la fuerza por el desplazamiento:

{{< margen >}}El trabajo es una magnitud **escalar**: puede ser positivo, negativo o nulo, pero no tiene dirección.{{< /margen >}}

{{< formula >}}W = \vec F\cdot\Delta\vec r = F\,\Delta r\cos\theta{{< /formula >}}

donde \(\theta\) es el ángulo que forman \(\vec F\) y <span class="nw">\(\Delta\vec r\).</span> En el SI se mide en julios: 1 J = 1 N · 1 m.

### El signo del trabajo

{{< margen error >}}Olvidar el signo. El trabajo del rozamiento siempre es negativo; el del peso es negativo al subir y positivo al bajar.{{< /margen >}}

El signo lo decide el ángulo <span class="nw">\(\theta\).</span> Una fuerza con una componente a favor del movimiento realiza trabajo positivo (*trabajo motor*); si su componente va en contra, el trabajo es negativo (*trabajo resistente*); si es perpendicular al desplazamiento, no realiza trabajo.

{{< figura src="signo-trabajo.svg" alt="Tres bloques con el mismo desplazamiento hacia la derecha y una fuerza F con distinto ángulo: menor de 90 grados, trabajo positivo; 90 grados, trabajo nulo; mayor de 90 grados, trabajo negativo." ancho="520" pie="Mismo desplazamiento, tres ángulos. Solo cuenta la componente de \(\vec F\) en la dirección de \(\Delta\vec r\)." >}}

### El trabajo de las fuerzas de siempre

{{< margen error >}}Decir que la normal y el peso no trabajan en un suelo horizontal porque «se anulan». No trabajan porque son perpendiculares al desplazamiento.{{< /margen >}}

Con lo visto en el apartado 0.1, el trabajo de cada fuerza en un desplazamiento \(d\) queda así:

| Fuerza | Trabajo | Por qué |
| :--- | :--- | :--- |
| **Normal** | \(W_N = 0\) | Siempre perpendicular al desplazamiento |
| **Peso** | \(W_P = -\,m\,g\,\Delta h\) | Solo cuenta el desnivel: negativo al subir, positivo al bajar |
| **Rozamiento** | \(W_r = -\,\mu\,N\,d\) | Siempre opuesto a la velocidad <span class="nw">(\(\theta = 180^\circ\))</span> |
| **Fuerza aplicada** | \(W_F = F\,d\cos\theta\) | <span class="nw">\(\theta\):</span> ángulo entre \(\vec F\) y el desplazamiento |

{{< margen >}}En un plano inclinado, \(W_P = -\,m\,g\operatorname{sen}\alpha\cdot d\) y <span class="nw">\(d\operatorname{sen}\alpha = h\):</span> por eso basta la altura.{{< /margen >}}

El **trabajo total** sobre un cuerpo es la suma de los trabajos de todas las fuerzas que actúan sobre él, y coincide con el trabajo de la fuerza resultante: <span class="nw">\(W_{\text{total}} = \vec F_R\cdot\Delta\vec r\).</span>

### Una fuerza variable: el muelle

{{< margen error >}}Calcular el trabajo del muelle como <span class="nw">\(W = k\,x\cdot x\).</span> La fuerza no es constante: sale el doble de lo correcto.{{< /margen >}}

Si la fuerza cambia a lo largo del recorrido, \(W = F\,d\) ya no sirve. Si solo depende de la posición, el trabajo es el **área bajo la gráfica \(F\)–\(x\)**. Para estirar o comprimir un muelle de constante \(k\) hay que hacer una fuerza \(F = k\,x\) (ley de Hooke), que crece con la deformación: el área es un triángulo.

{{< figura src="muelle-area.svg" alt="Gráfica de la fuerza frente a la deformación de un muelle: una recta que pasa por el origen, F = k x. El área del triángulo bajo la recta hasta x es el trabajo, un medio de k por x al cuadrado." ancho="300" pie="El trabajo para deformar un muelle desde \(0\) hasta \(x\) es el área del triángulo." >}}

El muelle, por su parte, hace sobre el cuerpo un trabajo igual y de signo contrario. Entre dos deformaciones \(x_1\) y <span class="nw">\(x_2\):</span>

\[
W_{\text{muelle}} = -\left(\tfrac12\,k\,x_2^2 - \tfrac12\,k\,x_1^2\right)
\]

{{< resuelto "0.2" "El trabajo de cada fuerza" >}}
Se arrastra una caja de 10 kg a lo largo de 5 m por un suelo horizontal tirando de una cuerda con una fuerza de 50 N que forma 37° con el suelo. El coeficiente de rozamiento es 0,3. Calcula el trabajo de cada fuerza y el trabajo total. Toma <span class="nw">\(g = 9{,}8\ \mathrm{m\,s^{-2}}\).</span>
<!-- resolucion -->
Normal (eje vertical) y rozamiento:

\[
\begin{aligned}
N &= m\,g - F\operatorname{sen}37^\circ = 98 - 30{,}1 = 67{,}9\ \mathrm{N}\\
F_r &= \mu N = 0{,}3\cdot 67{,}9 = 20{,}4\ \mathrm{N}
\end{aligned}
\]

Trabajo de cada fuerza:

\[
\begin{aligned}
W_F &= F\,d\cos 37^\circ = 50\cdot 5\cos 37^\circ\\
&= 199{,}7\ \mathrm{J}\\
W_r &= -F_r\,d = -20{,}4\cdot 5 = -101{,}9\ \mathrm{J}\\
W_P &= W_N = 0\\
W_{\text{total}} &= 199{,}7 - 101{,}9 = 97{,}8\ \mathrm{J}
\end{aligned}
\]
{{< /resuelto >}}

## 0.3 Energía cinética

La **energía** es la capacidad de un cuerpo o de un sistema para producir cambios: realizar un trabajo o transferir calor. En este tema nos ocupamos de la energía *mecánica*: la cinética y la potencial (gravitatoria y elástica). La energía cinética es la que tiene un cuerpo por estar en movimiento:

{{< formula >}}E_c = \tfrac12\,m\,v^2{{< /formula >}}

Nunca es negativa, porque \(m > 0\) y <span class="nw">\(v^2 \geq 0\),</span> y no depende del sentido de la velocidad, solo de su módulo.

### Teorema de la energía cinética

{{< margen nota "Otro nombre" >}}También se llama *teorema de las fuerzas vivas*, y así aparece a veces en la PAU.{{< /margen >}}

Si una fuerza resultante constante actúa sobre un cuerpo a lo largo de un desplazamiento <span class="nw">\(d\),</span> el cuerpo sigue un MRUA con <span class="nw">\(v_B^2 = v_A^2 + 2\,a\,d\).</span> Multiplicando por \(m/2\) y usando <span class="nw">\(F_R = m\,a\):</span>

\[
\tfrac12\,m\,v_B^2 - \tfrac12\,m\,v_A^2 = m\,a\,d = F_R\,d = W_{\text{total}}
\]

{{< ampliacion "Para cualquier fuerza y cualquier trayectoria" "Demostración general" >}}
El resultado no necesita que la fuerza sea constante ni que la trayectoria sea recta. En un desplazamiento elemental <span class="nw">\(d\vec r = \vec v\,dt\),</span> la fuerza resultante \(\vec F_R = m\,\dfrac{d\vec v}{dt}\) realiza un trabajo

\[
\begin{aligned}
dW &= \vec F_R\cdot d\vec r = m\,\frac{d\vec v}{dt}\cdot\vec v\,dt\\
&= m\,\vec v\cdot d\vec v = d\!\left(\tfrac12\,m\,v^2\right)
\end{aligned}
\]

porque <span class="nw">\(d(\vec v\cdot\vec v) = 2\,\vec v\cdot d\vec v\).</span> Sumando (integrando) estos trabajos elementales entre las posiciones A y B:

\[
W_{\text{total}} = \int_A^B dW = \tfrac12\,m\,v_B^2 - \tfrac12\,m\,v_A^2
\]
{{< /ampliacion >}}

{{< clave "Teorema de la energía cinética" >}}
El trabajo total que realizan todas las fuerzas que actúan sobre un cuerpo es igual a la variación de su energía cinética:

\[
W_{\text{total}} = \Delta E_c = E_{c,B} - E_{c,A}
\]

Si el trabajo total es positivo, el cuerpo gana velocidad; si es negativo, la pierde; si es nulo, el módulo de la velocidad no cambia.
{{< /clave >}}

{{< margen pau >}}Cuestiones sobre este teorema: P2 y P3.{{< /margen >}}
{{< margen >}}Una fuerza siempre perpendicular a la velocidad, como la centrípeta en un movimiento circular uniforme, no hace trabajo: cambia la dirección de la velocidad, pero no su módulo.{{< /margen >}}

Ojo con lo que dice el teorema: lo que decide si la energía cinética aumenta es el trabajo *total*. Una fuerza puede hacer trabajo positivo sobre un cuerpo que se frena, si otras fuerzas hacen más trabajo negativo.

## 0.4 Fuerzas conservativas y energía potencial

{{< margen pau >}}¿Hacen trabajo nulo las fuerzas conservativas? Es la cuestión P3.{{< /margen >}}

Una fuerza es **conservativa** si el trabajo que realiza entre dos puntos A y B no depende del camino seguido, solo de los puntos inicial y final. Una consecuencia directa: en una trayectoria cerrada, que vuelve al punto de partida, su trabajo es nulo.

Una fuerza es **no conservativa** si el trabajo que realiza entre A y B sí depende de la trayectoria. Es el caso del rozamiento: cuanto más largo es el camino, más energía se disipa.

{{< figura src="dos-caminos.svg" alt="Dos caminos entre los puntos A y B, separados por una altura h: el 1 es recto y el 2 es una curva más larga." ancho="330" pie="Para llevar un cuerpo de A a B, el trabajo del peso es \(-\,m\,g\,h\) por el camino 1 y por el camino 2. El del rozamiento sería mayor, en valor absoluto, por el camino 2, que es más largo." >}}

| Conservativas | No conservativas |
| :--- | :--- |
| Peso (gravitatoria), fuerza elástica del muelle, fuerza eléctrica | Rozamiento, resistencia del aire o del agua, fuerzas aplicadas (tirar, empujar), tensión de una cuerda, fuerza de un motor |

### Energía potencial

{{< margen >}}Lo que tiene sentido físico es la **variación** de energía potencial. El valor de \(E_p\) en un punto depende del origen elegido.{{< /margen >}}

A cada fuerza conservativa se le puede asociar una **energía potencial** <span class="nw">\(E_p\),</span> que depende solo de la posición, definida de modo que el trabajo de la fuerza sea igual a la disminución de esa energía:

{{< formula >}}W_{\text{cons}}(A\to B) = -\,\Delta E_p = E_{p,A} - E_{p,B}{{< /formula >}}

Si la fuerza conservativa hace trabajo positivo, la energía potencial disminuye; si hace trabajo negativo (el peso cuando un cuerpo sube), aumenta.

{{< margen nota "En el tema 1" >}}Lejos de la superficie, \(g\) no es constante y la energía potencial gravitatoria es <span class="nw">\(E_p = -\,G\,M\,m/r\),</span> con el origen en el infinito.{{< /margen >}}

- **Gravitatoria, cerca de la superficie:** como <span class="nw">\(W_P = -\,m\,g\,\Delta h\),</span> la energía potencial asociada al peso es <span class="nw">\(E_p = m\,g\,h\),</span> con \(h\) medida desde el nivel que elijamos como origen. Por debajo del origen es negativa; no pasa nada, porque solo importan las diferencias.
- **Elástica:** del trabajo del muelle, con el origen en la posición de equilibrio <span class="nw">(\(x = 0\)),</span> <span class="nw">\(E_{p,\text{el}} = \tfrac12\,k\,x^2\).</span>

## 0.5 Conservación de la energía

La **energía mecánica** de un cuerpo es la suma de su energía cinética y de su energía potencial:

{{< formula >}}E_m = E_c + E_p{{< /formula >}}

Separemos el trabajo total en el de las fuerzas conservativas y el de las no conservativas, <span class="nw">\(W_{\text{total}} = W_{\text{cons}} + W_{\text{nc}}\).</span> Por el teorema de la energía cinética, <span class="nw">\(W_{\text{total}} = \Delta E_c\),</span> y por la definición de energía potencial, <span class="nw">\(W_{\text{cons}} = -\,\Delta E_p\).</span> Entonces:

\[
\begin{aligned}
W_{\text{nc}} - \Delta E_p &= \Delta E_c\\
W_{\text{nc}} &= \Delta E_c + \Delta E_p
\end{aligned}
\]

{{< margen error >}}Sumar el trabajo del peso *y* la variación de energía potencial. Es contar dos veces lo mismo: o se usa \(W_P\) (con el teorema de la energía cinética) o se usa \(\Delta E_p\) (con la energía mecánica), nunca los dos.{{< /margen >}}
{{< margen pau >}}P4 y P6 son cuestiones sobre este balance.{{< /margen >}}

{{< clave "Balance de energía mecánica" >}}
El trabajo de las fuerzas no conservativas es igual a la variación de la energía mecánica:

\[
W_{\text{nc}} = \Delta E_m = E_{m,B} - E_{m,A}
\]
{{< /clave >}}

### Si solo trabajan fuerzas conservativas

{{< margen pau >}}Sin rozamiento: P1, P5 y los tramos sin rozamiento de P13 y P16.{{< /margen >}}
{{< margen >}}Fíjate en el matiz: pueden actuar fuerzas no conservativas, como la normal, siempre que no realicen trabajo.{{< /margen >}}

Si las fuerzas no conservativas no realizan trabajo <span class="nw">(\(W_{\text{nc}} = 0\)),</span> la energía mecánica se conserva:

{{< formula >}}E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}{{< /formula >}}

Es el **principio de conservación de la energía mecánica**. No exige que la fuerza resultante sea nula: en una caída libre la resultante es el peso, y la energía mecánica se conserva. Lo que ocurre es un intercambio: lo que gana la energía cinética lo pierde la potencial.

### Con rozamiento: la energía se disipa

{{< margen pau >}}Con rozamiento: P7, P10, P11, P15 y P16. Es el problema más repetido del tema.{{< /margen >}}
{{< margen >}}La energía total —mecánica más interna— se conserva siempre. Lo que no se conserva con rozamiento es la energía *mecánica*.{{< /margen >}}

El trabajo del rozamiento es siempre negativo, así que la energía mecánica disminuye. Esa energía no desaparece: se transforma en energía interna de las superficies en contacto, que se calientan. Si la única fuerza no conservativa que trabaja es el rozamiento:

\[
E_{m,B} = E_{m,A} + W_r = E_{m,A} - F_r\,d
\]

{{< figura src="balance-rozamiento.svg" alt="Dos barras de energía. En A, toda la energía mecánica. En B, la misma altura total repartida entre energía potencial, energía cinética y el calor disipado por el rozamiento." ancho="300" pie="Con rozamiento, la energía mecánica en B es menor que en A. La diferencia es la energía disipada en forma de calor, \(|W_r|\)." >}}

{{< resuelto "0.6" "El mismo problema, por dinámica y por energía" >}}
Se deja caer una masa de 10 kg desde lo alto de un plano inclinado de 3 m de altura que forma 30° con la horizontal. El coeficiente de rozamiento es 0,1. Calcula la velocidad al final del plano por dinámica y por energía. Toma <span class="nw">\(g = 9{,}8\ \mathrm{m\,s^{-2}}\).</span>
<!-- resolucion -->
La longitud del plano es <span class="nw">\(s = h/\operatorname{sen}30^\circ = 6\ \mathrm{m}\).</span>

**1) Por dinámica.** En la dirección del plano actúan <span class="nw">\(P_x = m\,g\operatorname{sen}\theta\),</span> hacia abajo, y el rozamiento <span class="nw">\(F_r = \mu\,m\,g\cos\theta\),</span> hacia arriba:

\[
\begin{aligned}
a &= g\,(\operatorname{sen}\theta - \mu\cos\theta)\\
&= 9{,}8\,(0{,}5 - 0{,}0866) = 4{,}05\ \mathrm{m\,s^{-2}}\\
v &= \sqrt{2\,a\,s} = \sqrt{2\cdot 4{,}05\cdot 6} = 6{,}97\ \mathrm{m\,s^{-1}}
\end{aligned}
\]

**2) Por energía.** Con el origen de \(E_p\) en la base del plano y <span class="nw">\(E_{c,A} = 0\):</span>

\[
m\,g\,h - \mu\,m\,g\cos\theta\cdot s = \tfrac12\,m\,v^2
\]

\[
\begin{aligned}
v^2 &= 2\,g\,h\,(1 - \mu\cot\theta)\\
v &= \sqrt{2\cdot 9{,}8\cdot 3\,(1 - 0{,}1\cot 30^\circ)}\\
&= 6{,}97\ \mathrm{m\,s^{-1}}
\end{aligned}
\]

Los dos métodos coinciden, y en los dos se simplifica la masa: la velocidad final no depende de <span class="nw">\(m\).</span> El energético es más corto y no exige que la aceleración sea constante: por eso es el que se pide en la PAU cuando dice «mediante consideraciones energéticas».
{{< /resuelto >}}

## 0.6 Cómo resolver un problema de energía

Los criterios de corrección de la PAU valoran el razonamiento tanto como el resultado: explicar la situación, decir qué ley se aplica, seguir una estrategia clara e interpretar lo que sale. Estos pasos sirven para casi todos los problemas de este tipo del bloque A.

{{< margen nota "Criterios de la PAU" >}}El esquema suele valer 0,25 puntos. Cada error de unidades, de redondeo o de potencias de diez resta 0,1 puntos.{{< /margen >}}
{{< margen error >}}Usar la misma normal en todos los tramos. Si el cuerpo pasa del plano al suelo, \(N\) cambia de \(m\,g\cos\alpha\) a <span class="nw">\(m\,g\),</span> y con ella el rozamiento.{{< /margen >}}

1. **Esquema.** Dibuja la situación con los puntos inicial (A) y final (B) y el diagrama de fuerzas en cada tramo.
2. **Origen de energía potencial.** Elige el nivel \(h = 0\) y escríbelo (normalmente, el punto más bajo).
3. **¿Qué fuerzas hacen trabajo?** Si solo las conservativas, \(E_m\) se conserva; si no, <span class="nw">\(W_{\text{nc}} = \Delta E_m\).</span>
4. **Ecuación.** Escribe \(E_{c,A} + E_{p,A} + W_{\text{nc}} = E_{c,B} + E_{p,B}\) y sustituye cada término con su signo. Si hay varios tramos (plano y suelo), calcula el rozamiento de cada uno por separado: la normal cambia.
5. **Resultado.** Despeja, calcula con unidades y comenta si el valor es razonable.

### Las cuestiones de verdadero o falso

{{< margen pau >}}Las cuestiones P1 a P4 son de este tipo.{{< /margen >}}

El apartado a) suele pedir que se razone si una afirmación es cierta. Lo que se valora:

- Enunciar la ley o el teorema que decide la cuestión (casi siempre \(W_{\text{total}} = \Delta E_c\) o <span class="nw">\(W_{\text{nc}} = \Delta E_m\)).</span>
- Aplicarlo al caso. Si la afirmación es falsa, basta **un contraejemplo**; si es verdadera, hay que justificarla en general.
- Terminar con una conclusión explícita: «La afirmación es falsa».

{{< resuelto "0.7" "Una cuestión razonada" >}}
Razone si es cierta la siguiente afirmación: «Si un cuerpo se mueve con velocidad constante, su energía mecánica no varía».
<!-- resolucion -->
Si la velocidad es constante, <span class="nw">\(\Delta E_c = 0\),</span> pero la energía potencial puede cambiar. Por ejemplo, una caja que una grúa sube con velocidad constante gana energía potencial <span class="nw">(\(\Delta E_p = m\,g\,h > 0\))</span> mientras su energía cinética no cambia, así que <span class="nw">\(\Delta E_m = m\,g\,h > 0\).</span> Esa energía la aporta el trabajo de la tensión del cable, una fuerza no conservativa: <span class="nw">\(W_{\text{nc}} = \Delta E_m\).</span> **La afirmación es falsa.**
{{< /resuelto >}}

## Así lo pregunta la PAU {.pau}

Tres de los 16 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Bloque A, apartado a)" >}}
Razone la veracidad de las siguientes afirmaciones: *i)* para que la energía mecánica se conserve es necesario que la resultante de todas las fuerzas que actúan sobre un cuerpo sea nula; *ii)* la energía mecánica se conserva cuando sobre un cuerpo actúan solo fuerzas conservativas.
<!-- solucion -->
*i)* Falso: basta que no trabajen fuerzas no conservativas. En una caída libre la resultante es el peso y la energía mecánica se conserva. *ii)* Verdadero: si solo actúan fuerzas conservativas, \(W_{\text{nc}} = 0\) y <span class="nw">\(\Delta E_m = 0\).</span>
{{< /pau >}}

{{< pau n="7" ref="Junio 2026 · Titular" apartado="Bloque A, apartado b) · obligatorio" datos="g = 9{,}8\ \mathrm{m\,s^{-2}}" >}}
Un niño de 15 kg resbala desde el reposo a lo largo de un tobogán de 2 m de altura cuya inclinación con respecto a la horizontal es de 30°. Sabiendo que el coeficiente de rozamiento dinámico es 0,25: *i)* realice un esquema con las fuerzas que actúan sobre el niño y determine el trabajo de la fuerza de rozamiento. *ii)* Calcule la energía cinética del niño al final del tobogán y la velocidad con la que llega. Responda razonadamente.
<!-- solucion -->
*i)* Recorre \(d = h/\operatorname{sen}30^\circ = 4\ \mathrm{m}\) con <span class="nw">\(N = m\,g\cos 30^\circ = 127\ \mathrm{N}\):</span> <span class="nw">\(W_r = -\mu\,N\,d = -127\ \mathrm{J}\).</span> *ii)* \(E_c = m\,g\,h + W_r = 167\ \mathrm{J}\) y <span class="nw">\(v = 4{,}71\ \mathrm{m\,s^{-1}}\).</span>
{{< /pau >}}

{{< pau n="15" ref="Julio 2022 · Titular" apartado="Bloque A, ejercicio A1 b)" datos="g = 9{,}8\ \mathrm{m\,s^{-2}}" >}}
Un bloque de 2 kg asciende con una velocidad inicial de 8 m s⁻¹ por un plano inclinado que forma un ángulo de 30° con la horizontal hasta detenerse momentáneamente. A continuación, el bloque desciende hasta llegar al punto de partida. El coeficiente de rozamiento entre el bloque y el plano es 0,2. Determine mediante consideraciones energéticas: *i)* la altura máxima a la que llega el bloque y *ii)* la velocidad con la que regresa el bloque al punto de partida.
<!-- solucion -->
*i)* Sube \(d = 4{,}85\ \mathrm{m}\) por el plano: <span class="nw">\(h = 2{,}43\ \mathrm{m}\).</span> *ii)* El rozamiento vuelve a quitar energía en la bajada: <span class="nw">\(v = 5{,}57\ \mathrm{m\,s^{-1}}\),</span> menos que los 8 m s⁻¹ con que salió.
{{< /pau >}}

Los 16 ejercicios de la PAU, 15 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Fuerzas**

\(P = m\,g\)&emsp;\(F_r = \mu\,N\)

Plano inclinado: <span class="nw">\(P_x = m\,g\operatorname{sen}\alpha\),</span> \(N = m\,g\cos\alpha\)

Fuerza con ángulo \(\theta\) sobre la horizontal: \(N = m\,g - F\operatorname{sen}\theta\)

**Trabajo**

\(W = F\,\Delta r\cos\theta\) (J)

\(W_N = 0\)&emsp;\(W_P = -\,m\,g\,\Delta h\)&emsp;\(W_r = -\,F_r\,d\)

Muelle: \(W = -\,\Delta\!\left(\tfrac12 k x^2\right)\)

**Energía**

\(E_c = \tfrac12\,m\,v^2\)&emsp;\(E_p = m\,g\,h\)&emsp;\(E_{p,\text{el}} = \tfrac12\,k\,x^2\)

\(E_m = E_c + E_p\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Las tres ecuaciones del tema</p><p>\(W_{\text{total}} = \Delta E_c\)<br>\(W_{\text{cons}} = -\,\Delta E_p\)<br>\(W_{\text{nc}} = \Delta E_m\)</p></div>

Si <span class="nw">\(W_{\text{nc}} = 0\):</span> \(E_{c,A} + E_{p,A} = E_{c,B} + E_{p,B}\)

Con rozamiento: <span class="nw">\(E_{m,B} = E_{m,A} - F_r\,d\);</span> la energía perdida se disipa como calor.

**Ideas que suelen preguntar**

- La normal no siempre vale <span class="nw">\(m\,g\).</span>
- Solo tienen sentido físico las variaciones de <span class="nw">\(E_p\).</span>
- \(E_m\) se conserva aunque la resultante no sea nula.
- Una fuerza perpendicular a la velocidad no hace trabajo.
- Una fuerza conservativa en una trayectoria cerrada: <span class="nw">\(W = 0\).</span>
{{< /resumen >}}
