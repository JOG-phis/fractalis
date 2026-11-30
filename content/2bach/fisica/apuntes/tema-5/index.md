---
title: "Tema 5: Vibraciones y ondas"
description: "Tema 5 de Física de 2º de Bachillerato: movimiento armónico simple, el muelle, la energía del oscilador, tipos y magnitudes de las ondas, ecuación de una onda armónica, diferencia de fase, fenómenos ondulatorios, ondas estacionarias y cómo lo pregunta la PAU de Andalucía."
summary: "Movimiento armónico simple, ecuación de una onda armónica, fenómenos ondulatorios y ondas estacionarias, con ejercicios de la PAU."
date: 2026-11-30
weight: 50
tema: 5
materia: ["fisica"]
pdf: "apuntes-ondas.pdf"
paginas: 17
tags: ["movimiento armónico simple", "ondas", "onda armónica", "ondas estacionarias", "fenómenos ondulatorios"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque C de la PAU"
  pregunta: "¿Qué viaja por una cuerda cuando la sacudes, si cada trozo de cuerda vuelve a su sitio?"
  texto: "Una vibración es un movimiento que se repite; una onda es una vibración que se propaga. Las ondas transportan energía de un lugar a otro sin transportar materia: así nos llegan el sonido, la luz y los terremotos."
  figura: "apertura.svg"
  figura_alt: "Una masa cuelga de un muelle y oscila arriba y abajo entre dos líneas a trazos separadas una amplitud A del equilibrio. Unida a la masa, una línea dibuja sobre un papel que avanza hacia la derecha una sinusoide; se marca la longitud de un periodo."
  figura_pie: "Una masa que oscila en un muelle dibuja una sinusoide sobre un papel que avanza."
  cita:
    texto: "La onda huye del lugar donde se creó, pero el agua no; como las olas que el viento forma en un campo de trigo: vemos correr las olas por el campo, mientras el trigo permanece en su sitio."
    autor: "Leonardo da Vinci"
    obra: "Cuadernos, hacia 1500"
  pau:
    n: 52
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020. La ecuación de una onda armónica y el muelle que oscila son los más repetidos."
---

{{< katex >}}

## 5.1 El movimiento armónico simple

{{< margen >}}Galileo observó, según la tradición en la catedral de Pisa, que una lámpara que oscila tarda lo mismo en cada oscilación aunque la amplitud vaya disminuyendo.{{< /margen >}}

Un péndulo, una masa colgada de un muelle, la cuerda de una guitarra o los átomos de un sólido *vibran*: se mueven de un lado a otro de una posición de equilibrio repitiendo el movimiento. El caso más sencillo, y el que sirve de modelo para todos, es el **movimiento armónico simple** (MAS).

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 1602, Galileo, el péndulo tarda lo mismo en cada oscilación; 1678, Hooke, la fuerza del muelle es proporcional al alargamiento; 1690, Huygens, cada punto de un frente es un nuevo foco; 1747, d'Alembert, ecuación de la cuerda vibrante; 1801, Young, interferencia de la luz; 1842, Doppler, la frecuencia depende del movimiento; 1887, Hertz produce ondas electromagnéticas." pie="De las oscilaciones del péndulo a las ondas electromagnéticas." >}}

### Ecuación del MAS

{{< margen nota "Unidades" >}}\(A\) en m; \(\omega\) en rad/s; \(\varphi_0\) en rad; \(T\) en s; \(f\) en Hz (s⁻¹).{{< /margen >}}

Un cuerpo describe un MAS cuando su posición varía con el tiempo como una función seno o coseno:

{{< formula >}}x(t) = A\sin(\omega t + \varphi_0) \qquad \omega = 2\pi f = \frac{2\pi}{T}{{< /formula >}}

- **Elongación** <span class="nw">\(x\):</span> posición respecto al equilibrio. **Amplitud** <span class="nw">\(A\):</span> elongación máxima.
- **Frecuencia angular** <span class="nw">\(\omega\),</span> **periodo** \(T\) (tiempo de una oscilación completa) y **frecuencia** \(f = 1/T\) (oscilaciones por segundo).
- **Fase** \(\omega t + \varphi_0\) y **fase inicial** <span class="nw">\(\varphi_0\),</span> que se obtiene de la posición en <span class="nw">\(t = 0\).</span>

{{< margen error >}}Calcular la fase inicial con la calculadora en grados. En las ecuaciones del MAS y de las ondas, los ángulos van en radianes.{{< /margen >}}

También se puede escribir con coseno: <span class="nw">\(x = A\cos(\omega t + \varphi_0')\).</span> Si el cuerpo se suelta desde el extremo en <span class="nw">\(t = 0\),</span> la forma más cómoda es <span class="nw">\(x = A\cos(\omega t)\).</span>

{{< figura src="mas.svg" alt="A la izquierda, una masa sobre una superficie horizontal unida a un muelle fijo a la pared, con una escala de menos A a más A y la posición de equilibrio en x igual a 0. A la derecha, la gráfica de la posición frente al tiempo: una función coseno que empieza en A, con el periodo T marcado." ancho="500" pie="Masa unida a un muelle que oscila entre \(-A\) y \(+A\), y su posición frente al tiempo si se suelta desde \(+A\)." >}}

### Velocidad y aceleración

{{< margen >}}La aceleración del MAS siempre apunta hacia el equilibrio y es proporcional a la distancia a él: esa es la «firma» del MAS.{{< /margen >}}
{{< margen pau >}}Velocidad y aceleración máximas: P7, P12 y P17.{{< /margen >}}

Derivando la posición:

{{< formula >}}\begin{aligned}
v &= \frac{dx}{dt} = A\,\omega\cos(\omega t + \varphi_0)\\
a &= \frac{dv}{dt} = -\,A\,\omega^2\sin(\omega t + \varphi_0) = -\,\omega^2\,x
\end{aligned}{{< /formula >}}

- La velocidad es máxima, <span class="nw">\(v_{\max} = A\,\omega\),</span> al pasar por el equilibrio, y nula en los extremos. En una posición cualquiera, <span class="nw">\(v = \pm\,\omega\sqrt{A^2 - x^2}\).</span>
- La aceleración es máxima, <span class="nw">\(a_{\max} = A\,\omega^2\),</span> en los extremos, y nula en el equilibrio.

### El muelle: oscilador armónico

{{< margen error >}}Pensar que el periodo depende de la amplitud. Si se separa más la masa, tarda lo mismo: recorre más camino, pero más deprisa.{{< /margen >}}
{{< margen pau >}}Muelles: P2, P12 y P17.{{< /margen >}}

Una masa \(m\) unida a un muelle de constante \(k\) sufre la fuerza \(F = -\,k\,x\) (ley de Hooke). Con la segunda ley de Newton, <span class="nw">\(-k\,x = m\,a = -\,m\,\omega^2 x\),</span> así que

{{< formula >}}\omega = \sqrt{\frac{k}{m}} \qquad T = 2\pi\sqrt{\frac{m}{k}}{{< /formula >}}

El periodo depende de la masa y del muelle, pero **no de la amplitud**. Lo mismo ocurre si el muelle cuelga en vertical: el peso solo desplaza la posición de equilibrio.

{{< resuelto "5.1" "Una masa en un muelle" >}}
Una masa de 0,5 kg unida a un muelle de 50 N/m se separa 10 cm del equilibrio y se suelta en <span class="nw">\(t = 0\).</span> Escribe su posición en función del tiempo y calcula el periodo, la velocidad máxima y la aceleración máxima.
<!-- resolucion -->
\[
\begin{aligned}
\omega &= \sqrt{\frac{k}{m}} = \sqrt{\frac{50}{0{,}5}} = 10\ \mathrm{rad/s}\\
T &= \frac{2\pi}{\omega} = 0{,}628\ \mathrm{s}\\
x(t) &= 0{,}1\cos(10\,t)\ \ \mathrm{m}
\end{aligned}
\]

Con seno sería <span class="nw">\(x = 0{,}1\sin(10t + \pi/2)\):</span> es la misma función. Además, \(v_{\max} = A\,\omega = 0{,}1\cdot 10 = 1\) m/s y \(a_{\max} = A\,\omega^2 = 0{,}1\cdot 100 = 10\) m/s².
{{< /resuelto >}}

{{< ampliacion "El péndulo simple" >}}
Una masa colgada de un hilo de longitud \(L\) que oscila con ángulos pequeños (menos de unos 10°) describe, con muy buena aproximación, un MAS de periodo <span class="nw">\(T = 2\pi\sqrt{L/g}\).</span> No depende de la masa ni de la amplitud, como observó Galileo. Por eso los péndulos sirvieron durante siglos para medir el tiempo y para medir <span class="nw">\(g\).</span>
{{< /ampliacion >}}

## 5.2 La energía del movimiento armónico simple

La fuerza del muelle es conservativa y su energía potencial es <span class="nw">\(E_p = \tfrac12\,k\,x^2\).</span> Sin rozamiento, la energía mecánica se conserva:

{{< margen error >}}Creer que al duplicar la amplitud se duplica la energía. Va con el cuadrado: se multiplica por cuatro.{{< /margen >}}
{{< margen pau >}}Energía del MAS: P3 y P5.{{< /margen >}}

{{< formula >}}\begin{aligned}
E_m &= \tfrac12\,m\,v^2 + \tfrac12\,k\,x^2\\
&= \tfrac12\,k\,A^2 = \tfrac12\,m\,\omega^2 A^2
\end{aligned}{{< /formula >}}

En los extremos toda la energía es potencial; en el equilibrio, toda es cinética. La energía mecánica es proporcional al **cuadrado de la amplitud**.

{{< figura src="energia.svg" alt="Gráfica de las energías frente a la posición, entre menos A y más A: la energía potencial es una parábola con mínimo en el centro, la cinética una parábola invertida con máximo en el centro, y la mecánica una recta horizontal de valor un medio de k por A al cuadrado." ancho="300" pie="Energías de un oscilador frente a la posición. La suma de \(E_c\) y \(E_p\) es constante." >}}

Por ejemplo, para la masa del ejemplo 5.1, <span class="nw">\(E_m = \tfrac12\cdot 50\cdot 0{,}1^2 = 0{,}25\)</span> J. A 5 cm del equilibrio, \(E_p = \tfrac12\cdot 50\cdot 0{,}05^2 = 0{,}0625\) J, así que <span class="nw">\(E_c = 0{,}1875\)</span> J y, de <span class="nw">\(\tfrac12\,m\,v^2 = E_c\),</span> <span class="nw">\(v = 0{,}866\)</span> m/s.

## 5.3 Ondas: tipos y magnitudes

{{< margen >}}En una ola del mar, el agua sube y baja casi en el mismo sitio: lo que avanza es la forma de la ola y su energía.{{< /margen >}}

Una **onda** es la propagación de una perturbación (una vibración) de un punto a otro. Cada punto del medio vibra alrededor de su posición de equilibrio, sin desplazarse con la onda: **las ondas transportan energía, pero no materia**.

**Según el medio.**

- **Mecánicas:** necesitan un medio material (cuerdas, sonido, olas, ondas sísmicas).
- **Electromagnéticas:** son campos eléctricos y magnéticos que vibran; se propagan también en el vacío (luz, radio, rayos X). Se verán en el tema 6.

{{< margen pau >}}Tipos de ondas: P6.{{< /margen >}}

**Según la dirección de vibración.**

- **Transversales:** los puntos vibran perpendicularmente a la dirección de propagación (cuerda, luz, ondas sísmicas S).
- **Longitudinales:** los puntos vibran en la misma dirección de propagación, formando compresiones y enrarecimientos (sonido, un muelle que se empuja, ondas sísmicas P).

{{< figura src="tipos.svg" alt="Izquierda: una onda en una cuerda; un punto vibra hacia arriba y abajo mientras la onda se propaga hacia la derecha. Derecha: las espiras de un muelle forman zonas apretadas y separadas; cada espira vibra a izquierda y derecha, en la misma dirección en la que se propaga la onda." ancho="500" pie="Onda transversal en una cuerda y onda longitudinal en un muelle." >}}

### Magnitudes

{{< margen nota "Número de onda" >}}<span class="nw">\(k = 2\pi/\lambda\),</span> en rad/m. Es al espacio lo que \(\omega\) es al tiempo.{{< /margen >}}

Si el foco vibra con un MAS, la onda es **armónica**. Además de la amplitud <span class="nw">\(A\),</span> el periodo \(T\) y la frecuencia \(f\) del foco, se definen:

- **Longitud de onda** <span class="nw">\(\lambda\):</span> distancia entre dos puntos consecutivos que vibran igual (dos crestas).
- **Velocidad de propagación** <span class="nw">\(v\):</span> la onda avanza una longitud de onda en un periodo,

{{< margen error >}}Pensar que la velocidad de propagación depende de la frecuencia. Depende del medio; si cambia la frecuencia, cambia <span class="nw">\(\lambda\).</span>{{< /margen >}}
{{< margen pau >}}Relaciones entre <span class="nw">\(\lambda\),</span> <span class="nw">\(f\),</span> \(v\) y amplitud: P1, P4 y P7.{{< /margen >}}

{{< formula >}}v = \frac{\lambda}{T} = \lambda\,f = \frac{\omega}{k}{{< /formula >}}

La velocidad de propagación depende del **medio** (de la tensión de la cuerda, de la temperatura del aire…), no del foco. La frecuencia la impone el foco.

## 5.4 La ecuación de una onda armónica

La elongación de cada punto \(x\) del medio en cada instante \(t\) es

{{< margen nota "Signo" >}}<span class="nw">\(\omega t - kx\):</span> hacia <span class="nw">\(+x\).</span> <span class="nw">\(\omega t + kx\):</span> hacia <span class="nw">\(-x\).</span> También vale <span class="nw">\(\sin(kx - \omega t)\):</span> el sentido lo dan los signos *relativos* de los dos términos.{{< /margen >}}
{{< margen pau >}}Calcular magnitudes a partir de la ecuación o escribirla: P13, P14, P15, P18, P19, P21 y P22.{{< /margen >}}

{{< formula >}}y(x,t) = A\sin(\omega t \mp k x + \varphi_0){{< /formula >}}

con el signo \(-\) si la onda avanza en el sentido positivo del eje X y el signo \(+\) si avanza en el negativo. La fase inicial \(\varphi_0\) se obtiene de la elongación (y, si hace falta, de la velocidad) del punto \(x = 0\) en <span class="nw">\(t = 0\).</span>

### Doble periodicidad

{{< margen pau >}}Doble periodicidad: P9.{{< /margen >}}

La ecuación depende de dos variables. Si se fija un instante, \(y(x)\) es la «foto» de la onda: una sinusoide que se repite cada <span class="nw">\(\lambda\).</span> Si se fija un punto, \(y(t)\) es el MAS de ese punto: se repite cada <span class="nw">\(T\).</span> Por eso se dice que una onda armónica es **doblemente periódica**.

{{< figura src="doble.svg" alt="Izquierda: la elongación frente a la posición en un instante, una sinusoide con la longitud de onda y la amplitud marcadas y la velocidad de propagación hacia la derecha. Derecha: la elongación de un punto frente al tiempo, una sinusoide con el periodo marcado." ancho="570" pie="La onda se repite en el espacio cada \(\lambda\) y, en cada punto, en el tiempo cada \(T\)." >}}

### Velocidad de propagación y velocidad de vibración

{{< margen error >}}Confundir las dos velocidades. La de propagación es constante; la de vibración cambia en cada punto y en cada instante.{{< /margen >}}

- La **velocidad de propagación** \(v = \omega/k\) es la de la onda. Es constante y dirigida según el eje X.
- La **velocidad de vibración** es la de cada punto del medio: se obtiene derivando respecto al tiempo con \(x\) fija,

\[
\begin{aligned}
v_y &= \frac{\partial y}{\partial t} = A\,\omega\cos(\omega t \mp kx + \varphi_0)\\
a_y &= -\,\omega^2\,y
\end{aligned}
\]

con <span class="nw">\(v_{y,\max} = A\,\omega\)</span> y <span class="nw">\(a_{y,\max} = A\,\omega^2\).</span> En una onda transversal la vibración es perpendicular a la propagación, y los dos valores pueden ser muy distintos.

### Diferencia de fase

{{< margen >}}Los puntos separados \(\lambda/4\) están en *cuadratura*: cuando uno pasa por el equilibrio, el otro está en un extremo.{{< /margen >}}

Dos puntos separados una distancia \(\Delta x\) tienen, en el mismo instante, una diferencia de fase <span class="nw">\(\Delta\varphi = k\,\Delta x\):</span>

- **En fase** <span class="nw">(\(\Delta\varphi = 2\pi n\)):</span> vibran igual. Están separados un número entero de longitudes de onda, <span class="nw">\(\Delta x = n\,\lambda\).</span>
- **En oposición de fase** <span class="nw">(\(\Delta\varphi = (2n+1)\pi\)):</span> uno arriba cuando el otro abajo. <span class="nw">\(\Delta x = (2n+1)\,\lambda/2\).</span>

{{< margen pau >}}Diferencia de fase: P14, P15 y P21.{{< /margen >}}

Del mismo modo, un mismo punto en dos instantes separados \(\Delta t\) tiene <span class="nw">\(\Delta\varphi = \omega\,\Delta t\).</span>

{{< figura src="fase.svg" alt="Una sinusoide con tres puntos: P y Q en dos crestas consecutivas, separados una longitud de onda, y R en el valle intermedio, a media longitud de onda de P." ancho="370" pie="P y Q, separados una longitud de onda, están en fase. P y R, separados media longitud de onda, en oposición." >}}

{{< resuelto "5.3" "Leer la ecuación de una onda" >}}
Una onda tiene por ecuación \(y(x,t) = 0{,}05\sin(4\pi t - 2\pi x)\) (SI). Calcula su amplitud, frecuencia, longitud de onda y velocidad, su sentido de propagación y la velocidad máxima de vibración. ¿Qué diferencia de fase hay entre dos puntos separados 25 cm?
<!-- resolucion -->
Se compara término a término con <span class="nw">\(A\sin(\omega t - kx + \varphi_0)\):</span> <span class="nw">\(A = 0{,}05\)</span> m; \(\omega = 4\pi\) rad/s, así que \(f = 2\) Hz y \(T = 0{,}5\) s; \(k = 2\pi\) rad/m, así que <span class="nw">\(\lambda = 1\)</span> m.

\[
\begin{aligned}
v &= \frac{\omega}{k} = \frac{4\pi}{2\pi} = 2\ \mathrm{m/s}\ \ \text{(sentido $+x$)}\\
v_{y,\max} &= A\,\omega = 0{,}05\cdot 4\pi = 0{,}628\ \mathrm{m/s}
\end{aligned}
\]

\(\Delta\varphi = k\,\Delta x = 2\pi\cdot 0{,}25 = \pi/2\) rad: están en cuadratura.
{{< /resuelto >}}

{{< resuelto "5.4" "Escribir la ecuación de una onda" >}}
Una onda de 2 cm de amplitud y 10 Hz se propaga a 5 m/s en el sentido negativo del eje X. En <span class="nw">\(t = 0\),</span> el punto \(x = 0\) está en el equilibrio y subiendo. Escribe su ecuación.
<!-- resolucion -->
\(\omega = 2\pi f = 20\pi\) rad/s y \(k = \omega/v = 4\pi\) rad/m. Hacia <span class="nw">\(-x\),</span> signo <span class="nw">\(+\):</span> <span class="nw">\(y = 0{,}02\sin(20\pi t + 4\pi x + \varphi_0)\).</span> En <span class="nw">\(t = 0\),</span> <span class="nw">\(x = 0\):</span> \(y = 0{,}02\sin\varphi_0 = 0\) y <span class="nw">\(v_y = 0{,}02\cdot 20\pi\cos\varphi_0 > 0\),</span> así que <span class="nw">\(\varphi_0 = 0\):</span>

\[
y(x,t) = 0{,}02\sin(20\pi t + 4\pi x)\ \ \mathrm{m}
\]

Si el punto estuviera en el equilibrio bajando, sería <span class="nw">\(\varphi_0 = \pi\);</span> si estuviera arriba, <span class="nw">\(\varphi_0 = \pi/2\).</span>
{{< /resuelto >}}

{{< ampliacion "Energía e intensidad del sonido" >}}
La energía que transporta una onda es proporcional al cuadrado de su amplitud y de su frecuencia. La *intensidad* es la potencia que atraviesa cada metro cuadrado; para un foco puntual disminuye como <span class="nw">\(1/r^2\).</span> El oído percibe intensidades desde \(10^{-12}\) hasta unos 1 W/m², y por eso se usa una escala logarítmica, el *decibelio*: <span class="nw">\(\beta = 10\log(I/I_0)\),</span> con \(I_0 = 10^{-12}\) W/m². Cada 10 dB más supone una intensidad diez veces mayor.
{{< /ampliacion >}}

## 5.5 Fenómenos ondulatorios

### El principio de Huygens

{{< margen >}}Un *frente de onda* une los puntos que vibran en fase. Los *rayos* son perpendiculares a los frentes e indican la dirección de propagación.{{< /margen >}}

Huygens propuso en 1690 que cada punto de un frente de onda se comporta como un foco de ondas secundarias, y que el nuevo frente es la envolvente de todas ellas. Con esta idea se explican la reflexión, la refracción y la difracción.

{{< figura src="huygens.svg" alt="Izquierda: cinco puntos de un frente de onda plano emiten ondas secundarias semicirculares; el nuevo frente, a trazos, es la línea que las envuelve. Derecha: frentes planos que llegan a una pared con una rendija estrecha; detrás de ella salen frentes circulares." ancho="430" pie="Principio de Huygens y difracción de una onda plana al atravesar una rendija estrecha." >}}

### Reflexión y refracción

{{< margen error >}}Pensar que al cambiar de medio cambia la frecuencia. La frecuencia la marca el foco y no cambia; cambian la velocidad y la longitud de onda.{{< /margen >}}
{{< margen pau >}}Cambio de medio: P1.{{< /margen >}}

Cuando una onda llega a la frontera entre dos medios, una parte vuelve al primer medio (**reflexión**) y otra pasa al segundo (**refracción**).

- La onda reflejada tiene la misma velocidad, frecuencia y longitud de onda que la incidente.
- La onda refractada tiene la **misma frecuencia**, pero otra velocidad y, por tanto, otra longitud de onda: <span class="nw">\(\lambda_2/\lambda_1 = v_2/v_1\).</span> Si incide oblicuamente, cambia de dirección.

Las leyes de la reflexión y de la refracción (ley de Snell) se aplicarán a la luz en el tema 6.

{{< figura src="refraccion.svg" alt="Una onda pasa de un medio a otro sombreado. En el segundo medio las oscilaciones están más juntas: la longitud de onda es menor porque la velocidad es menor, y la frecuencia no cambia." ancho="310" pie="Al pasar a un medio en el que la onda es más lenta, la frecuencia se mantiene y la longitud de onda disminuye." >}}

### Interferencia y difracción

- **Interferencia:** cuando dos ondas coinciden en un punto, sus elongaciones se suman (principio de superposición). Si llegan en fase, la amplitud aumenta (interferencia *constructiva*); si llegan en oposición de fase, se anulan total o parcialmente (*destructiva*).
- **Difracción:** una onda que encuentra un obstáculo o una rendija lo rodea y se propaga detrás de él. El efecto es apreciable cuando el tamaño del obstáculo es **comparable a la longitud de onda**.

{{< margen >}}El sonido <span class="nw">(\(\lambda\)</span> de centímetros a metros) se difracta en puertas y esquinas; la luz <span class="nw">(\(\lambda \approx 500\ \mathrm{nm}\)),</span> no. Por eso oímos a alguien que está detrás de una esquina sin verlo.{{< /margen >}}

Estos dos fenómenos son característicos de las ondas: las partículas no los presentan. Cuando en 1801 Young observó interferencias con la luz, demostró que la luz es una onda.

{{< ampliacion "El efecto Doppler" >}}
Si el foco y el observador se acercan, el observador percibe una frecuencia mayor que la emitida; si se alejan, menor. Es el cambio de tono de la sirena de una ambulancia al pasar. Con la luz de las galaxias lejanas, que llega desplazada hacia el rojo, Hubble descubrió que el universo se expande.
{{< /ampliacion >}}

## 5.6 Ondas estacionarias

{{< margen >}}No es una onda que viaje: no transporta energía de un extremo a otro. Cada punto vibra con su propia amplitud.{{< /margen >}}
{{< margen pau >}}Ondas estacionarias: P8, P10, P11, P16 y P20.{{< /margen >}}

Cuando dos ondas **iguales** (misma amplitud, frecuencia y longitud de onda) se propagan por el mismo medio en **sentidos opuestos**, interfieren y forman una **onda estacionaria**. Ocurre, por ejemplo, en una cuerda con los extremos fijos, donde la onda se refleja una y otra vez. Para dos ondas \(A\sin(\omega t - kx)\) y <span class="nw">\(A\sin(\omega t + kx)\),</span> la onda resultante es

{{< formula >}}y(x,t) = 2A\cos(kx)\sin(\omega t){{< /formula >}}

o, con otro origen o con las ondas escritas de otra forma, <span class="nw">\(y = 2A\sin(kx)\cos(\omega t)\).</span> Cada punto vibra con un MAS de frecuencia \(\omega\) y amplitud \(A_r(x) = 2A\,|\sin(kx)|\) (o con coseno), que **depende de la posición**.

{{< margen error >}}Tomar como amplitud de las ondas que interfieren la que aparece en la ecuación estacionaria. Esa es <span class="nw">\(2A\):</span> la de cada onda es la mitad.{{< /margen >}}

**Nodos y vientres.**

- **Nodos:** puntos que no vibran nunca (amplitud nula).
- **Vientres:** puntos que vibran con amplitud máxima, <span class="nw">\(2A\).</span>
- Dos nodos consecutivos (o dos vientres) están separados <span class="nw">\(\lambda/2\);</span> un nodo y el vientre siguiente, <span class="nw">\(\lambda/4\).</span>

Para <span class="nw">\(y = 2A\sin(kx)\cos(\omega t)\),</span> los nodos están donde <span class="nw">\(\sin(kx) = 0\):</span> <span class="nw">\(x = n\,\lambda/2\);</span> y los vientres donde <span class="nw">\(|\sin(kx)| = 1\):</span> <span class="nw">\(x = (2n+1)\,\lambda/4\).</span> Si la ecuación lleva <span class="nw">\(\cos(kx)\),</span> se intercambian.

{{< figura src="estacionaria.svg" alt="Varias posiciones de una cuerda que vibra en onda estacionaria, superpuestas. Tres nodos, marcados con N, no se mueven; entre ellos, tres vientres, marcados con V, vibran con la máxima amplitud. Entre dos nodos hay media longitud de onda y entre un nodo y un vientre, un cuarto." ancho="330" pie="Varias «fotos» de una onda estacionaria. Los nodos (N) están quietos y los vientres (V) vibran con la máxima amplitud." >}}

### Cuerda con los extremos fijos

Los extremos fijos tienen que ser nodos, así que en la cuerda cabe un número entero de medias longitudes de onda <span class="nw">(\(n = 1, 2, 3\ldots\)):</span>

{{< formula >}}L = n\,\frac{\lambda}{2} \qquad f_n = n\,\frac{v}{2L}{{< /formula >}}

El modo con \(n = 1\) es el **fundamental**; los demás son los **armónicos**. Por eso una cuerda de guitarra solo puede vibrar con ciertas frecuencias.

{{< figura src="armonicos.svg" alt="Tres cuerdas con los extremos fijos: la primera vibra en un solo huso, con L igual a media longitud de onda; la segunda en dos husos, con L igual a una longitud de onda; la tercera en tres husos, con L igual a tres medias longitudes de onda." ancho="370" pie="Los tres primeros modos de vibración de una cuerda con los extremos fijos." >}}

{{< resuelto "5.5" "Una onda estacionaria" >}}
Una cuerda vibra según \(y(x,t) = 0{,}04\sin(2\pi x)\cos(100\pi t)\) (SI). Calcula la amplitud, la longitud de onda y la velocidad de las ondas que la forman, y la posición de nodos y vientres.
<!-- resolucion -->
Comparando con <span class="nw">\(2A\sin(kx)\cos(\omega t)\):</span> <span class="nw">\(2A = 0{,}04\),</span> así que \(A = 0{,}02\) m; \(k = 2\pi\) rad/m, <span class="nw">\(\lambda = 1\)</span> m; \(\omega = 100\pi\) rad/s, y <span class="nw">\(v = \omega/k = 50\)</span> m/s.

Nodos: <span class="nw">\(\sin(2\pi x) = 0\),</span> \(x = 0;\ 0{,}5;\ 1\ldots\) m. Vientres: \(x = 0{,}25;\ 0{,}75\ldots\) m.
{{< /resuelto >}}

{{< ampliacion "Resonancia" >}}
Todo objeto tiene frecuencias propias de vibración, como los armónicos de una cuerda. Si se le aplica una fuerza periódica de la misma frecuencia, la amplitud crece mucho: es la *resonancia*. Explica que una copa se rompa con una nota aguda, que se pueda empujar un columpio con poco esfuerzo o que los ingenieros tengan que calcular las frecuencias propias de puentes y edificios.
{{< /ampliacion >}}

## 5.7 Cómo resolver un problema de ondas

**MAS y muelles.**

- <span class="nw">\(\omega = \sqrt{k/m}\),</span> <span class="nw">\(T = 2\pi/\omega\).</span> Si se suelta desde el extremo, <span class="nw">\(x = A\cos(\omega t)\).</span>
- <span class="nw">\(v_{\max} = A\omega\),</span> <span class="nw">\(a_{\max} = A\omega^2\),</span> <span class="nw">\(E_m = \tfrac12 kA^2\).</span>
- Para valores en un instante, sustituye \(t\) con la calculadora en **radianes**.

{{< margen error >}}Escribir la velocidad de vibración como <span class="nw">\(\omega/k\).</span> Esa es la de propagación; la de vibración se obtiene derivando \(y\) respecto a <span class="nw">\(t\).</span>{{< /margen >}}

**Onda armónica.**

- Compara la ecuación término a término con <span class="nw">\(A\sin(\omega t \mp kx + \varphi_0)\):</span> <span class="nw">\(A\),</span> <span class="nw">\(\omega\),</span> \(k\) y el sentido.
- <span class="nw">\(f = \omega/2\pi\),</span> <span class="nw">\(\lambda = 2\pi/k\),</span> <span class="nw">\(v = \omega/k = \lambda f\).</span>
- Para escribir la ecuación: calcula \(\omega\) y <span class="nw">\(k\),</span> elige el signo según el sentido y obtén \(\varphi_0\) con las condiciones en <span class="nw">\(x = 0\),</span> <span class="nw">\(t = 0\).</span>
- Diferencia de fase: <span class="nw">\(\Delta\varphi = k\,\Delta x\).</span> En fase: <span class="nw">\(\Delta x = n\lambda\);</span> en oposición: <span class="nw">\(\Delta x = (2n+1)\lambda/2\).</span>

**Ondas estacionarias.** La amplitud de cada onda es la mitad del coeficiente; \(\lambda\) y \(v\) se sacan igual que en una onda viajera. Nodos y vientres, igualando \(\sin(kx)\) o \(\cos(kx)\) a 0 o a <span class="nw">\(\pm 1\).</span>

**Cuestiones con «¿cómo cambia…?».** Escribe la fórmula, decide qué se mantiene constante (el medio fija <span class="nw">\(v\);</span> el foco fija <span class="nw">\(f\))</span> y compara.

## Así lo pregunta la PAU {.pau}

Cinco de los 22 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Bloque C, apartado a2)" >}}
Una onda armónica pasa de un medio a otro. La longitud de onda en el segundo medio es la mitad del primero. Obtenga de forma justificada la relación entre: *i)* las velocidades de propagación de la onda en ambos medios; *ii)* la velocidad máxima de oscilación en ambos medios si no cambia la amplitud.
<!-- solucion -->
*i)* La frecuencia la impone el foco y no cambia al pasar de medio. Como <span class="nw">\(v = \lambda f\),</span> si \(\lambda_2 = \lambda_1/2\) entonces <span class="nw">\(v_2 = v_1/2\).</span> *ii)* <span class="nw">\(v_{\max} = A\,\omega = 2\pi f A\):</span> con la misma amplitud y la misma frecuencia, es igual en los dos medios.
{{< /pau >}}

{{< pau n="9" ref="Julio 2022 · Reserva" apartado="Bloque C, ejercicio C2 a)" >}}
Justifique la veracidad o falsedad de las siguientes afirmaciones acerca de las ondas estacionarias: *i)* La amplitud de la oscilación para cada punto del medio no depende de su posición. *ii)* La distancia entre dos nodos consecutivos es igual a la longitud de onda.
<!-- solucion -->
*i)* Falsa: en \(y = 2A\sin(kx)\cos(\omega t)\) cada punto vibra con amplitud <span class="nw">\(2A\,|\sin(kx)|\),</span> que va de 0 en los nodos a \(2A\) en los vientres. *ii)* Falsa: los nodos están donde <span class="nw">\(\sin(kx) = 0\),</span> en <span class="nw">\(x = n\,\lambda/2\);</span> dos consecutivos están separados <span class="nw">\(\lambda/2\).</span>
{{< /pau >}}

{{< pau n="11" ref="Junio 2026 · Titular" apartado="Bloque C, apartado b2)" >}}
La cuerda de una guitarra vibra de acuerdo con la ecuación:
\[y(x,t) = 0{,}01\sin(10\pi x)\cos(200\pi t)\ \text{(S.I.)}\]
*i)* Indique qué tipo de onda es. *ii)* Calcule la amplitud y la velocidad de propagación de las ondas cuya superposición da lugar a dicha onda. *iii)* Determine la velocidad de oscilación de un punto de la cuerda situada en el punto \(x = 10\) cm. Razone su respuesta.
<!-- solucion -->
*i)* Es una onda estacionaria: la amplitud de cada punto, <span class="nw">\(0{,}01\sin(10\pi x)\),</span> depende de su posición. *ii)* \(2A = 0{,}01\) m, así que <span class="nw">\(A = 5\cdot 10^{-3}\)</span> m. Con \(k = 10\pi\) rad/m y <span class="nw">\(\omega = 200\pi\)</span> rad/s, <span class="nw">\(v = \omega/k = 20\)</span> m/s. *iii)* En <span class="nw">\(x = 0{,}1\)</span> m, <span class="nw">\(\sin(10\pi\cdot 0{,}1) = \sin\pi = 0\):</span> es un nodo y su velocidad de oscilación es nula en todo momento.
{{< /pau >}}

{{< pau n="15" ref="Junio 2025 · Titular" apartado="Bloque C, apartado b1)" >}}
Por una cuerda tensa, se propaga en el sentido negativo del eje OX una onda armónica transversal de 0,1 m de amplitud, 5 Hz de frecuencia y una velocidad de propagación de 0,5 m·s⁻¹. Determine razonadamente: *i)* la ecuación de la onda, sabiendo que para \(t = 0\) s y \(x = 0\) m se encuentra en la posición más alta de su oscilación; *ii)* la diferencia de fase entre dos puntos de la cuerda separados 10 cm para un mismo instante; *iii)* la distancia mínima entre dos puntos de la cuerda que se encuentren en oposición de fase en un mismo instante.
<!-- solucion -->
<span class="nw">\(\omega = 2\pi f = 10\pi\)</span> rad/s y \(k = \omega/v = 20\pi\) rad/m <span class="nw">(\(\lambda = 0{,}1\)</span> m). *i)* Hacia <span class="nw">\(-x\),</span> signo <span class="nw">\(+\);</span> en el origen y en \(t = 0\) está arriba, así que \(\sin\varphi_0 = 1\) y <span class="nw">\(\varphi_0 = \pi/2\):</span> <span class="nw">\(y = 0{,}1\sin(10\pi t + 20\pi x + \pi/2)\)</span> m. *ii)* <span class="nw">\(\Delta\varphi = k\,\Delta x = 20\pi\cdot 0{,}1 = 2\pi\)</span> rad: están en fase (los separa una longitud de onda). *iii)* <span class="nw">\(\lambda/2 = 0{,}05\)</span> m.
{{< /pau >}}

{{< pau n="17" ref="Julio 2025 · Suplente 1" apartado="Bloque C, apartado b2)" >}}
Una masa de 2 kg está unida a un muelle sobre una superficie horizontal sin rozamiento. Dicho muelle se alarga 5 cm y se suelta en el instante inicial \(t = 0\) s, oscilando con un período de 2 s. Determine razonadamente: *i)* la constante elástica del muelle; *ii)* la expresión de la posición de la masa en función del tiempo; *iii)* la aceleración máxima de oscilación.
<!-- solucion -->
<span class="nw">\(\omega = 2\pi/T = \pi\)</span> rad/s. *i)* <span class="nw">\(k = m\,\omega^2 = 2\pi^2 = 19{,}7\)</span> N/m. *ii)* Se suelta desde el extremo: <span class="nw">\(x = 0{,}05\cos(\pi t)\)</span> m. *iii)* <span class="nw">\(a_{\max} = A\,\omega^2 = 0{,}05\,\pi^2 = 0{,}49\)</span> m/s².
{{< /pau >}}

Los 22 ejercicios de la PAU, 15 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Movimiento armónico simple**

\(x = A\sin(\omega t + \varphi_0)\)&emsp;\(\omega = 2\pi f = 2\pi/T\)

\(v = A\omega\cos(\ldots)\)&emsp;\(a = -\omega^2 x\)

\(v_{\max} = A\omega\)&emsp;\(a_{\max} = A\omega^2\)

Muelle: <span class="nw">\(\omega = \sqrt{k/m}\);</span> \(T\) no depende de \(A\)

\(E_m = \tfrac12 kA^2 = \tfrac12 m\omega^2 A^2\)

**Ondas**

Transportan energía, no materia

Transversales y longitudinales

<span class="nw">\(v = \lambda f = \omega/k\);</span> \(v\) depende del medio, \(f\) del foco

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Onda armónica</p><p>\(y = A\sin(\omega t \mp kx + \varphi_0)\)</p><p><span class="nw">\(-\):</span> hacia <span class="nw">\(+x\);</span> <span class="nw">\(+\):</span> hacia \(-x\)</p></div>

<span class="nw">\(v_y = \partial y/\partial t\);</span>&emsp;\(v_{y,\max} = A\omega\)
<!-- columna -->
**Fase**

\(\Delta\varphi = k\,\Delta x\)

En fase: <span class="nw">\(\Delta x = n\lambda\);</span> oposición: \((2n+1)\lambda/2\)

**Fenómenos**

Cambio de medio: \(f\) igual, cambian \(v\) y \(\lambda\)

Difracción apreciable si el obstáculo \(\sim\lambda\)

Interferencia: constructiva en fase, destructiva en oposición

**Ondas estacionarias**

\(y = 2A\sin(kx)\cos(\omega t)\)

Nodos: <span class="nw">\(x = n\lambda/2\);</span> vientres: \((2n+1)\lambda/4\)

Nodo a nodo: <span class="nw">\(\lambda/2\);</span> nodo a vientre: \(\lambda/4\)

Cuerda fija: <span class="nw">\(L = n\lambda/2\),</span>&emsp;\(f_n = nv/(2L)\)
{{< /resumen >}}
