---
title: "Tema 6: La luz y la óptica"
description: "Tema 6 de Física de 2º de Bachillerato: la luz como onda electromagnética, espectro, índice de refracción, reflexión y ley de Snell, reflexión total y fibra óptica, dispersión, espejos y lentes delgadas, y cómo lo pregunta la PAU de Andalucía."
summary: "Ondas electromagnéticas, ley de Snell, reflexión total, dispersión, espejos y lentes delgadas, con ejercicios de la PAU."
date: 2026-11-30
weight: 60
tema: 6
materia: ["fisica"]
pdf: "apuntes-luz-optica.pdf"
paginas: 17
tags: ["luz", "ley de Snell", "reflexión total", "espejos", "lentes delgadas", "óptica geométrica"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque C de la PAU"
  pregunta: "¿Por qué un lápiz parece roto dentro de un vaso de agua, y cómo cabe internet en un hilo de vidrio?"
  texto: "La luz es una onda electromagnética. Al cambiar de medio cambia su velocidad y se desvía: de ahí salen el arcoíris, la fibra óptica y todas las lentes, desde las gafas hasta los telescopios."
  figura: "apertura.svg"
  figura_alt: "Un rayo de luz blanca entra en un prisma de vidrio y sale separado en un abanico de colores, del rojo, el menos desviado, al violeta, el más desviado."
  figura_pie: "Un prisma separa la luz blanca en colores, porque el vidrio desvía más el violeta que el rojo."
  cita:
    texto: "Al principio fue un entretenimiento muy agradable contemplar los colores vivos e intensos que producía."
    autor: "Isaac Newton"
    obra: "Sobre su prisma, carta de 1672"
  pau:
    n: 96
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020, el que más sale. Lentes delgadas y ley de Snell, casi en todos los exámenes."
---

{{< katex >}}

## 6.1 La naturaleza de la luz

{{< margen >}}Newton defendía que la luz está formada por corpúsculos; Huygens, que es una onda. La autoridad de Newton mantuvo la idea corpuscular durante un siglo.{{< /margen >}}

¿Qué es la luz? Durante siglos se discutió si era un chorro de partículas o una onda. Los experimentos de interferencia de Young (1801) dieron la razón a la teoría ondulatoria, y Maxwell (1865) demostró que la luz es una **onda electromagnética**. En 1905 Einstein mostró que, al interaccionar con la materia, la luz se comporta como si llegara en paquetes de energía, los fotones: se verá en el tema 7.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 1621, Snell, ley de la refracción; 1666, Newton, el prisma descompone la luz blanca; 1690, Huygens, la luz es una onda; 1801, Young, la interferencia confirma la onda; 1865, Maxwell, la luz es una onda electromagnética; 1905, Einstein, la luz llega en paquetes, los fotones; 1970, fibra óptica, vidrio con pocas pérdidas." pie="De la ley de la refracción a la fibra óptica." >}}

### Ondas electromagnéticas

{{< margen nota "Velocidad de la luz" >}}En el vacío, <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m/s}\).</span> Es la misma para todas las ondas electromagnéticas.{{< /margen >}}

Una onda electromagnética está formada por un campo eléctrico y uno magnético que oscilan perpendiculares entre sí y a la dirección de propagación: es una **onda transversal**. No necesita medio material y en el vacío viaja a la velocidad <span class="nw">\(c\):</span>

{{< formula >}}c = \lambda\,f \qquad E = E_0\sin(\omega t - kx){{< /formula >}}

{{< figura src="onda-em.svg" alt="Una onda electromagnética que avanza hacia la derecha: el campo eléctrico oscila en un plano vertical y el magnético en un plano horizontal, en fase y perpendiculares entre sí y a la dirección de propagación." ancho="427" pie="En una onda electromagnética, \(\vec E\) y \(\vec B\) vibran en fase, perpendiculares entre sí y a la dirección de propagación." >}}

### El espectro electromagnético

{{< margen >}}El ojo humano solo detecta una franja estrechísima del espectro, entre unos 400 nm (violeta) y 700 nm (rojo).{{< /margen >}}

Todas las ondas electromagnéticas son iguales en su naturaleza; solo se diferencian en su frecuencia (y su longitud de onda). Ordenadas de menor a mayor frecuencia:

{{< figura src="espectro.svg" alt="Banda del espectro electromagnético de menor a mayor frecuencia: radio, microondas, infrarrojo, la estrecha franja visible entre 700 y 400 nanómetros, ultravioleta, rayos X y gamma." ancho="600" pie="El espectro electromagnético. Cuanto mayor es la frecuencia, mayor es la energía que transporta la radiación." >}}

| Radiación | Aplicaciones |
| :--- | :--- |
| Radio | Radio, televisión, comunicaciones |
| Microondas | Horno, telefonía móvil, wifi, radar |
| Infrarrojo | Mandos a distancia, cámaras térmicas, calor |
| Visible | La vista, la fotosíntesis |
| Ultravioleta | Esterilización, broncea la piel; el ozono la filtra |
| Rayos X | Radiografías, estudio de cristales |
| Gamma | Radioterapia, esterilización de alimentos |

### La luz en un medio: índice de refracción

{{< margen error >}}Pensar que la frecuencia cambia al pasar de un medio a otro. Es la longitud de onda la que cambia; la frecuencia la impone la fuente.{{< /margen >}}
{{< margen pau >}}Velocidad, frecuencia y longitud de onda al cambiar de medio: P5, P6, P9, P11, P12, P15, P21 y P23.{{< /margen >}}

En un medio material la luz viaja más despacio que en el vacío. El **índice de refracción** de un medio es

{{< formula >}}n = \frac{c}{v} \geq 1{{< /formula >}}

Al pasar de un medio a otro, la **frecuencia no cambia**; cambian la velocidad y la longitud de onda: <span class="nw">\(\lambda = \lambda_0/n\),</span> siendo \(\lambda_0\) la longitud de onda en el vacío. Un medio con mayor índice se dice *más refringente*.

{{< resuelto "6.1" "La luz en el agua" >}}
Una luz de 600 nm en el vacío entra en el agua <span class="nw">(\(n = 1{,}33\)).</span> Calcula su frecuencia, su velocidad y su longitud de onda en el agua.
<!-- resolucion -->
\[
\begin{aligned}
f &= \frac{c}{\lambda_0} = \frac{3\cdot 10^8}{6\cdot 10^{-7}} = 5\cdot 10^{14}\ \mathrm{Hz}\\
v &= \frac{c}{n} = 2{,}26\cdot 10^{8}\ \mathrm{m/s}\\
\lambda &= \frac{\lambda_0}{n} = 451\ \mathrm{nm}
\end{aligned}
\]

La frecuencia es la misma en el agua y en el aire.
{{< /resuelto >}}

## 6.2 Reflexión y refracción

{{< margen >}}Los ángulos se miden siempre desde la *normal*, la perpendicular a la superficie en el punto de incidencia.{{< /margen >}}

Cuando la luz llega a la superficie que separa dos medios, una parte se refleja y otra se refracta. El rayo incidente, la normal y los rayos reflejado y refractado están en el mismo plano. El ángulo de reflexión es igual al de incidencia, y la refracción cumple la **ley de Snell**:

{{< formula >}}\theta_r = \theta_1 \qquad n_1\sin\theta_1 = n_2\sin\theta_2{{< /formula >}}

{{< figura src="snell.svg" alt="Un rayo incide desde arriba sobre la superficie de separación con un medio sombreado más refringente. El rayo reflejado sale con el mismo ángulo theta 1 respecto a la normal y el refractado se acerca a la normal, con un ángulo theta 2 menor." ancho="254" pie="Reflexión y refracción. Al pasar a un medio más refringente, el rayo se acerca a la normal." >}}

{{< margen error >}}Usar el ángulo con la superficie en lugar del ángulo con la normal. Si el rayo forma 30° con la superficie, forma 60° con la normal.{{< /margen >}}

- Si pasa a un medio **más refringente** <span class="nw">(\(n_2 > n_1\),</span> más lento), el rayo **se acerca a la normal**.
- Si pasa a un medio **menos refringente** <span class="nw">(\(n_2 < n_1\),</span> más rápido), **se aleja de la normal**.

{{< margen pau >}}Ley de Snell: P15, P16, P18 y P23.{{< /margen >}}

**Reflexión especular y difusa.** En una superficie pulida (un espejo) los rayos paralelos se reflejan paralelos y se forman imágenes: reflexión especular o nítida. En una superficie rugosa se reflejan en todas direcciones: reflexión difusa. Gracias a ella vemos los objetos que no emiten luz.

{{< resuelto "6.2" "Ley de Snell" >}}
Un rayo pasa del aire al vidrio <span class="nw">(\(n = 1{,}5\))</span> con un ángulo de incidencia de 40°. ¿Qué ángulo forma el rayo refractado con la normal?
<!-- resolucion -->
\[
\begin{aligned}
\sin\theta_2 &= \frac{n_1\sin\theta_1}{n_2} = \frac{\sin 40^\circ}{1{,}5} = 0{,}429\\
\theta_2 &= 25{,}4^\circ
\end{aligned}
\]

Se acerca a la normal, porque el vidrio es más refringente que el aire.
{{< /resuelto >}}

### Lámina de caras paralelas

{{< margen >}}El rayo emergente está desplazado lateralmente respecto al incidente: tanto más cuanto más gruesa es la lámina.{{< /margen >}}
{{< margen pau >}}Lámina de caras paralelas: P12 y P18.{{< /margen >}}

Al atravesar una lámina de caras paralelas, el rayo se refracta dos veces. Como \(n_{\text{aire}}\sin\theta_1 = n\sin\theta_2\) en las dos caras, el rayo **sale paralelo al incidente**, solo desplazado. El camino dentro de la lámina de espesor \(d\) es \(L = d/\cos\theta_2\) y el tiempo que tarda en recorrerlo, <span class="nw">\(t = L/v\).</span>

{{< figura src="lamina.svg" alt="Un rayo atraviesa una lámina sombreada de caras paralelas: se acerca a la normal al entrar y se aleja al salir, de modo que emerge con el mismo ángulo theta 1, paralelo al incidente pero desplazado." ancho="320" pie="Un rayo atraviesa una lámina de caras paralelas y sale con la misma dirección con la que entró." >}}

Por ejemplo, un rayo que incide con 30° sobre una lámina de vidrio <span class="nw">(\(n = 1{,}5\))</span> de 5 cm de espesor se refracta con <span class="nw">\(\sin\theta_2 = \sin 30^\circ/1{,}5\),</span> es decir, <span class="nw">\(\theta_2 = 19{,}5^\circ\).</span> Sale con 30°, paralelo al incidente, y dentro del vidrio recorre <span class="nw">\(L = 0{,}05/\cos 19{,}5^\circ = 5{,}30\)</span> cm.

## 6.3 Reflexión total y fibra óptica

{{< margen error >}}Decir que hay reflexión total al pasar del aire al agua. Solo es posible al pasar a un medio *menos* refringente.{{< /margen >}}
{{< margen pau >}}Reflexión total y ángulo límite: P5, P6, P8, P9 y P21.{{< /margen >}}

Cuando la luz pasa a un medio **menos refringente** <span class="nw">(\(n_1 > n_2\)),</span> se aleja de la normal. Al aumentar el ángulo de incidencia llega un momento en que el rayo refractado sale rasante <span class="nw">(\(\theta_2 = 90^\circ\)):</span> es el **ángulo límite**. Para ángulos mayores no hay refracción: toda la luz se refleja. Es la **reflexión total**.

{{< formula >}}\begin{aligned}
n_1\sin\theta_L &= n_2\sin 90^\circ\\
\sin\theta_L &= \frac{n_2}{n_1}
\end{aligned}{{< /formula >}}

{{< clave >}}
Para que haya reflexión total, la luz tiene que ir de un medio más refringente a uno menos refringente <span class="nw">(\(n_1 > n_2\)),</span> y el ángulo de incidencia tiene que ser mayor que el ángulo límite.
{{< /clave >}}

{{< figura src="total.svg" alt="Tres rayos salen de un foco bajo el agua. El primero, con poca inclinación, sale al aire alejándose de la normal; el segundo llega con el ángulo límite y sale rasante a la superficie; el tercero, más inclinado, se refleja totalmente y vuelve al agua." ancho="365" pie="Rayos que salen de un foco bajo el agua. A partir del ángulo límite, la luz no sale: se refleja totalmente." >}}

Por ejemplo, para la luz que va del agua <span class="nw">(\(n = 1{,}33\))</span> al aire, \(\sin\theta_L = 1/1{,}33 = 0{,}752\) y <span class="nw">\(\theta_L = 48{,}8^\circ\).</span> Un buceador que mira hacia arriba ve el exterior dentro de un cono de unos 49°; fuera de él ve el reflejo del fondo.

{{< margen >}}Por la fibra viajan pulsos de luz infrarroja que codifican la información. Las fibras submarinas unen los continentes.{{< /margen >}}

**La fibra óptica.** Una fibra óptica es un hilo de vidrio muy fino, rodeado de un material de menor índice de refracción. La luz que entra por un extremo choca con las paredes con un ángulo mayor que el límite y se refleja totalmente una y otra vez, sin salir, aunque la fibra se curve. Se usa en telecomunicaciones (internet) y en medicina (endoscopios).

{{< figura src="fibra.svg" alt="Un rayo de luz avanza en zigzag por el interior de una fibra, reflejándose en sus paredes superior e inferior." ancho="420" pie="La luz avanza por la fibra reflejándose totalmente en sus paredes." >}}

## 6.4 Dispersión de la luz

{{< margen >}}En el vacío todas las frecuencias viajan a la misma velocidad <span class="nw">\(c\):</span> el vacío no dispersa la luz.{{< /margen >}}

El índice de refracción de un medio depende ligeramente de la frecuencia de la luz: en el vidrio y en el agua es mayor para el violeta que para el rojo. Por eso, al refractarse, cada color se desvía un ángulo distinto y la luz blanca se separa en colores. Es la **dispersión**.

- En un **prisma**, la luz se refracta dos veces en caras no paralelas y los colores se separan mucho (figura de la apertura).
- El **arcoíris** se forma cuando la luz del Sol se refracta al entrar en las gotas de lluvia, se refleja dentro y se refracta al salir.

{{< margen pau >}}Dispersión: P23.{{< /margen >}}

{{< figura src="dispersion.svg" alt="Un rayo de luz blanca entra en un vidrio y se separa en dos: el azul se acerca más a la normal que el rojo." ancho="306" pie="El vidrio tiene mayor índice para el azul que para el rojo: el azul se desvía más." >}}

{{< ampliacion "Polarización e interferencia de Young" >}}
Como la luz es una onda transversal, se puede *polarizar*: un filtro polarizador solo deja pasar la luz cuyo campo eléctrico vibra en una dirección. Así funcionan las gafas de sol polarizadas y las pantallas de cristal líquido. Por otra parte, la luz que atraviesa dos rendijas muy próximas forma en una pantalla franjas brillantes y oscuras alternas: es la interferencia que observó Young en 1801 y que demostró que la luz es una onda.
{{< /ampliacion >}}

## 6.5 Óptica geométrica: espejos

### Conceptos básicos y criterio de signos

{{< margen pau >}}Hay que indicar siempre el criterio de signos que se usa. Basta con una frase: «criterio DIN: la luz va de izquierda a derecha y las distancias se miden desde la lente o el espejo».{{< /margen >}}

La óptica geométrica estudia la luz como **rayos** que se propagan en línea recta. Un **sistema óptico** (un espejo, una lente) forma una **imagen** de un objeto:

- **Real**, si los rayos se cortan realmente tras el sistema: se puede recoger en una pantalla.
- **Virtual**, si solo se cortan sus prolongaciones: se ve, pero no se puede proyectar. La imagen en un espejo plano y la que se ve con una lupa son virtuales.

Se usa el **criterio de signos DIN**: la luz va de izquierda a derecha; las distancias se miden desde el espejo o la lente; son positivas a la derecha y hacia arriba, y negativas a la izquierda y hacia abajo. Un objeto real delante del sistema tiene <span class="nw">\(s < 0\).</span>

{{< figura src="signos.svg" alt="Eje óptico con el origen O en el sistema. La luz llega desde la izquierda. Un objeto a la izquierda de O tiene distancia s negativa; una imagen a la derecha tiene s prima positiva. Las distancias hacia arriba son positivas." ancho="425" pie="Criterio de signos DIN. La distancia del objeto, a la izquierda, es negativa." >}}

### El espejo plano

La imagen de un espejo plano es **virtual, derecha, del mismo tamaño** que el objeto y simétrica respecto al espejo: <span class="nw">\(s' = -\,s\).</span> Está «detrás» del espejo, a la misma distancia que el objeto delante, e invierte izquierda y derecha.

### Espejos esféricos

{{< margen error >}}Usar la ecuación de las lentes para un espejo. En el espejo los dos términos se *suman*: <span class="nw">\(1/s' + 1/s = 1/f\).</span>{{< /margen >}}
{{< margen pau >}}Espejos esféricos: P2, P3, P7, P14, P19 y P25.{{< /margen >}}

Un espejo **cóncavo** tiene la superficie reflectante hacia el objeto (como el interior de una cuchara); uno **convexo**, hacia fuera. El **foco** \(F\) está a la mitad del radio de curvatura, entre el espejo y el centro <span class="nw">\(C\):</span>

{{< formula >}}\begin{gathered}
\frac{1}{s'} + \frac{1}{s} = \frac{1}{f} \qquad f = \frac{R}{2}\\
A = \frac{y'}{y} = -\,\frac{s'}{s}
\end{gathered}{{< /formula >}}

Con el criterio DIN, en un espejo cóncavo \(R\) y \(f\) son negativos; en uno convexo, positivos. Si \(A > 0\) la imagen es derecha; si <span class="nw">\(A < 0\),</span> invertida.

**Trazado de rayos.** Basta con dos de estos rayos desde el extremo del objeto:

- Un rayo paralelo al eje se refleja pasando por el foco (o como si viniera de él, en el convexo).
- Un rayo que pasa por el foco (o que se dirige a él, en el convexo) se refleja paralelo al eje.
- Un rayo que pasa por el centro de curvatura se refleja sobre sí mismo.

{{< figura src="espejo-a.svg|espejo-b.svg|espejo-c.svg" alt="Espejo cóncavo con el objeto más allá del centro: la imagen es real, invertida y menor, entre C y F.|Espejo cóncavo con el objeto entre el foco y el espejo: las prolongaciones de los rayos reflejados forman detrás del espejo una imagen virtual, derecha y mayor.|Espejo convexo: las prolongaciones de los rayos forman detrás del espejo una imagen virtual, derecha y menor." ancho="189|202|210" pie="Imágenes en espejos esféricos. Cóncavo con el objeto lejos: real, invertida y menor. Cóncavo con el objeto entre el foco y el espejo: virtual, derecha y mayor (espejo de aumento). Convexo: siempre virtual, derecha y menor." >}}

{{< resuelto "6.5" "Un espejo cóncavo" >}}
Un objeto de 2 cm está a 60 cm de un espejo cóncavo de 40 cm de radio. Calcula la posición y el tamaño de la imagen.
<!-- resolucion -->
Criterio DIN: <span class="nw">\(s = -60\)</span> cm; cóncavo, \(R = -40\) cm y <span class="nw">\(f = -20\)</span> cm.

\[
\begin{aligned}
\frac{1}{s'} &= \frac{1}{f} - \frac{1}{s} = \frac{1}{-20} - \frac{1}{-60} = -\frac{1}{30}\\
s' &= -30\ \mathrm{cm}\\
A &= -\,\frac{s'}{s} = -\,0{,}5 \qquad y' = -1\ \mathrm{cm}
\end{aligned}
\]

La imagen está delante del espejo (real), invertida y de la mitad de tamaño.
{{< /resuelto >}}

## 6.6 Lentes delgadas

{{< margen >}}Las orientaciones de la PAU no piden calcular la distancia focal a partir de los radios y del índice de la lente.{{< /margen >}}

Una lente es un material transparente limitado por dos superficies curvas. Si es tan fina que su grosor no importa, es una **lente delgada**.

- **Convergente** (más gruesa en el centro): los rayos paralelos al eje convergen en el **foco imagen** <span class="nw">\(F'\),</span> a la derecha. <span class="nw">\(f' > 0\).</span>
- **Divergente** (más fina en el centro): los rayos paralelos divergen como si salieran del foco imagen <span class="nw">\(F'\),</span> a la izquierda. <span class="nw">\(f' < 0\).</span>

El foco objeto \(F\) está a la misma distancia, al otro lado de la lente.

{{< margen error >}}Calcular la potencia con \(f'\) en centímetros. La dioptría (D) es m⁻¹: \(f' = 25\) cm da <span class="nw">\(P = 1/0{,}25 = 4\)</span> D.{{< /margen >}}
{{< margen pau >}}Lentes: trazado y características, P1, P2, P4 y P10; cálculo, P13, P17, P20, P22 y P24.{{< /margen >}}

{{< formula >}}\begin{gathered}
\frac{1}{s'} - \frac{1}{s} = \frac{1}{f'} \qquad A = \frac{y'}{y} = \frac{s'}{s}\\
P = \frac{1}{f'}
\end{gathered}{{< /formula >}}

La **potencia** se mide en dioptrías (1 D = 1 m⁻¹): positiva en las convergentes y negativa en las divergentes. Si \(s' > 0\) la imagen es real (a la derecha de la lente); si <span class="nw">\(s' < 0\),</span> virtual (a la izquierda, en el lado del objeto).

**Trazado de rayos.**

- Un rayo paralelo al eje sale pasando por \(F'\) (convergente) o como si viniera de \(F'\) (divergente).
- Un rayo que pasa por el centro de la lente no se desvía.
- Un rayo que pasa por \(F\) (o se dirige a él, en la divergente) sale paralelo al eje.

{{< figura src="lente-a.svg|lente-b.svg" alt="Lente convergente con el objeto más allá de 2F: la imagen, a la derecha de la lente, es real, invertida y menor.|Lente convergente con el objeto entre F y 2F: la imagen es real, invertida y mayor." ancho="284|305" pie="Lente convergente con el objeto más allá de \(F\): imagen real e invertida. La flecha naranja es la imagen." >}}

{{< figura src="lente-c.svg|lente-d.svg" alt="Lente convergente con el objeto entre F y la lente: las prolongaciones de los rayos forman a la izquierda una imagen virtual, derecha y mayor, como en una lupa.|Lente divergente: las prolongaciones de los rayos forman a la izquierda de la lente una imagen virtual, derecha y menor." ancho="242|231" pie="Lente convergente con el objeto entre \(F\) y la lente, y lente divergente: imágenes virtuales (discontinuas), derechas." >}}

**Resumen de casos.**

| Objeto | Imagen |
| :--- | :--- |
| Convergente, más allá de \(2F\) | Real, invertida, menor (cámara de fotos, ojo) |
| Convergente, en \(2F\) | Real, invertida, igual |
| Convergente, entre \(2F\) y \(F\) | Real, invertida, mayor (proyector) |
| Convergente, en \(F\) | No se forma (rayos paralelos) |
| Convergente, entre \(F\) y la lente | Virtual, derecha, mayor (lupa) |
| Divergente, en cualquier posición | Virtual, derecha, menor |

{{< resuelto "6.6" "Lente convergente: imagen real" >}}
Un objeto de 2 cm está a 30 cm de una lente convergente de 10 cm de distancia focal. Calcula la posición y el tamaño de la imagen, y la potencia de la lente.
<!-- resolucion -->
\[
\begin{aligned}
\frac{1}{s'} &= \frac{1}{f'} + \frac{1}{s} = \frac{1}{10} + \frac{1}{-30} = \frac{1}{15}\\
s' &= 15\ \mathrm{cm}\\
A &= \frac{s'}{s} = -\,0{,}5 \qquad y' = -1\ \mathrm{cm}
\end{aligned}
\]

Real, invertida y menor. <span class="nw">\(P = 1/0{,}1 = 10\)</span> D.
{{< /resuelto >}}

Si el mismo objeto se coloca a 5 cm de la lente, <span class="nw">\(1/s' = 1/10 + 1/(-5)\),</span> así que \(s' = -10\) cm y <span class="nw">\(A = (-10)/(-5) = 2\):</span> la imagen es virtual, derecha y el doble de grande. La lente funciona como una lupa. Con una lente divergente de \(f' = -10\) cm y el objeto a 20 cm, <span class="nw">\(1/s' = 1/(-10) + 1/(-20)\),</span> \(s' = -6{,}7\) cm y <span class="nw">\(A = 0{,}33\):</span> virtual, derecha y menor, como siempre en una lente divergente.

{{< ampliacion "El ojo y los instrumentos ópticos" >}}
El ojo es un sistema convergente que forma en la retina una imagen real e invertida; el cerebro la «endereza». En la *miopía* la imagen de los objetos lejanos se forma delante de la retina y se corrige con lentes divergentes; en la *hipermetropía* se forma detrás y se corrige con lentes convergentes. La cámara de fotos y el proyector usan una lente convergente que forma imágenes reales; la lupa, una imagen virtual y mayor. El microscopio y el telescopio combinan dos sistemas convergentes.
{{< /ampliacion >}}

## 6.7 Cómo resolver un problema de óptica

**Refracción.**

- Esquema con la superficie, la normal y los ángulos medidos desde la normal.
- <span class="nw">\(n = c/v\);</span> \(f\) no cambia; <span class="nw">\(\lambda = \lambda_0/n\).</span> Snell: <span class="nw">\(n_1\sin\theta_1 = n_2\sin\theta_2\).</span>
- Reflexión total: solo si <span class="nw">\(n_1 > n_2\);</span> <span class="nw">\(\sin\theta_L = n_2/n_1\).</span>
- Varias capas (lámina, aceite sobre agua): aplica Snell en cada superficie; el ángulo refractado en una es el incidente en la siguiente.

{{< margen error >}}Olvidar el signo de <span class="nw">\(s\).</span> Un objeto real delante del sistema tiene \(s\) negativa: si está a 20 cm, \(s = -20\) cm.{{< /margen >}}

**Espejos y lentes.**

- Escribe el criterio de signos (DIN) y los datos con su signo.
- Lente: \(1/s' - 1/s = 1/f'\) y <span class="nw">\(A = s'/s\).</span> Espejo: <span class="nw">\(1/s' + 1/s = 1/f\),</span> \(f = R/2\) y <span class="nw">\(A = -s'/s\).</span>
- Interpreta: \(s'\) (real o virtual), signo de \(A\) (derecha o invertida) y \(|A|\) (mayor o menor).
- Haz siempre el trazado de rayos con dos rayos y comprueba que coincide con el cálculo.
- Si te dan el aumento, despeja \(s'\) en función de \(s\) y sustituye en la ecuación.

## Así lo pregunta la PAU {.pau}

Cinco de los 25 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\)</span> y <span class="nw">\(n_{\text{aire}} = 1\).</span> Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Bloque C, apartado a1)" >}}
Se sitúa un objeto luminoso delante de una lente divergente. Dibuje el trazado de rayos e indique razonadamente las características de la imagen obtenida.
<!-- solucion -->
El rayo paralelo al eje sale como si viniera de <span class="nw">\(F'\),</span> que en la divergente está a la izquierda; el que pasa por el centro no se desvía. Los rayos salen divergentes y solo se cortan sus prolongaciones, entre \(F'\) y la lente: la imagen es **virtual, derecha y menor** que el objeto, esté donde esté el objeto (como en la lente divergente de la figura).
{{< /pau >}}

{{< pau n="5" ref="Julio 2025 · Suplente 2" apartado="Bloque C, apartado a)" >}}
Un haz de luz monocromática triplica su longitud de onda al pasar del medio 1 al medio 2. Determine razonadamente: *i)* la relación entre las velocidades y entre los índices de refracción en ambos medios; *ii)* si puede darse el fenómeno de reflexión total.
<!-- solucion -->
*i)* La frecuencia no cambia, así que <span class="nw">\(v = \lambda f\)</span> se triplica: <span class="nw">\(v_2 = 3\,v_1\).</span> Como <span class="nw">\(n = c/v\),</span> <span class="nw">\(n_1 = 3\,n_2\).</span> *ii)* Sí: la luz pasa a un medio menos refringente. Hay reflexión total si el ángulo de incidencia supera el límite, <span class="nw">\(\sin\theta_L = n_2/n_1 = 1/3\),</span> <span class="nw">\(\theta_L = 19{,}5^\circ\).</span>
{{< /pau >}}

{{< pau n="13" ref="Junio 2026 · Titular" apartado="Bloque C, apartado b1)" >}}
Se quiere proyectar un objeto de 0,2 mm de altura con una lente convergente en una pantalla. Se coloca la pantalla a 28 cm a la derecha del objeto. Entre el objeto y la pantalla, a 3,8 cm del objeto, se coloca la lente convergente. Realice un esquema y determine razonadamente, indicando el criterio de signos utilizado: *i)* la distancia focal de la lente necesaria para que la imagen del objeto se enfoque sobre la pantalla; *ii)* el tamaño de la imagen formada sobre la pantalla.
<!-- solucion -->
Criterio DIN: \(s = -3{,}8\) cm y la pantalla está a la derecha de la lente, en <span class="nw">\(s' = 28 - 3{,}8 = 24{,}2\)</span> cm. *i)* <span class="nw">\(1/f' = 1/s' - 1/s = 1/24{,}2 + 1/3{,}8\),</span> así que <span class="nw">\(f' = 3{,}28\)</span> cm. *ii)* <span class="nw">\(A = s'/s = -6{,}37\):</span> \(y' = -6{,}37\cdot 0{,}2 = -1{,}27\) mm. La imagen es real e invertida.
{{< /pau >}}

{{< pau n="14" ref="Junio 2026 · Suplente 2" apartado="Bloque C, apartado b1)" >}}
Se sitúa un objeto a 3 m de un espejo esférico convexo. El tamaño de la imagen que se forma es 1/5 del tamaño del objeto. Realice el trazado de rayos y calcule, indicando el criterio de signos utilizado, la posición donde se forma la imagen y el radio de curvatura del espejo.
<!-- solucion -->
Criterio DIN: \(s = -3\) m. Un espejo convexo da una imagen virtual y derecha, así que <span class="nw">\(A = +1/5\).</span> De <span class="nw">\(A = -s'/s\):</span> <span class="nw">\(s' = -A\,s = 0{,}6\)</span> m, detrás del espejo (virtual). Entonces <span class="nw">\(1/f = 1/s' + 1/s = 1/0{,}6 - 1/3\),</span> <span class="nw">\(f = 0{,}75\)</span> m y <span class="nw">\(R = 2f = 1{,}5\)</span> m (positivo, convexo).
{{< /pau >}}

{{< pau n="16" ref="Junio 2025 · Titular" apartado="Bloque C, apartado b2)" datos="n_{\text{agua}} = 1{,}33;\quad n_{\text{aceite}} = 1{,}47" >}}
Un recipiente contiene agua sobre la que se ha colocado una capa de aceite. Desde el aire se hace incidir sobre la capa de aceite un haz de luz monocromático que forma un ángulo de 50° con la normal. *i)* Realice un esquema de la trayectoria que sigue el rayo cuando se refracta en los diferentes medios (aire, aceite y agua). *ii)* Calcule los valores de los ángulos que forman con la normal el rayo refractado en el aceite y en el agua. *iii)* Calcule la velocidad de la luz en el agua.
<!-- solucion -->
*i)* Al entrar en el aceite el rayo se acerca a la normal; al pasar al agua, menos refringente que el aceite, se aleja algo de ella. *ii)* Aire-aceite: <span class="nw">\(\sin\theta_{\text{ac}} = \sin 50^\circ/1{,}47\),</span> <span class="nw">\(\theta_{\text{ac}} = 31{,}4^\circ\).</span> Aceite-agua: <span class="nw">\(1{,}47\sin\theta_{\text{ac}} = 1{,}33\sin\theta_{\text{ag}}\),</span> <span class="nw">\(\theta_{\text{ag}} = 35{,}2^\circ\)</span> (el mismo resultado que si el rayo pasara directamente del aire al agua). *iii)* <span class="nw">\(v = c/n = 2{,}26\cdot 10^8\)</span> m/s.
{{< /pau >}}

Los 25 ejercicios de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**La luz**

Onda electromagnética transversal; <span class="nw">\(c = \lambda f = 3\cdot 10^8\)</span> m/s

Espectro (en <span class="nw">\(f\)):</span> radio < microondas < IR < visible < UV < X < \(\gamma\)

<span class="nw"><span class="nw">\(n = c/v\);</span></span> al cambiar de medio, \(f\) igual; \(\lambda = \lambda_0/n\)

**Reflexión y refracción**

\(\theta_r = \theta_1\)&emsp;\(n_1\sin\theta_1 = n_2\sin\theta_2\)

A más refringente, se acerca a la normal

Lámina: sale paralelo al incidente

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Reflexión total</p><p>Solo si \(n_1 > n_2\) y \(\theta > \theta_L\)</p><p>\(\sin\theta_L = n_2/n_1\)</p></div>

Dispersión: \(n\) depende del color (el violeta se desvía más)
<!-- columna -->
**Criterio DIN**

Luz de izquierda a derecha; objeto real: \(s < 0\)

**Espejos**

\(\dfrac{1}{s'} + \dfrac{1}{s} = \dfrac{1}{f}\)&emsp;\(f = \dfrac{R}{2}\)&emsp;\(A = -\dfrac{s'}{s}\)

Cóncavo \(f < 0\); convexo \(f > 0\): imagen siempre virtual, derecha, menor

Plano: virtual, derecha, igual

**Lentes delgadas**

\(\dfrac{1}{s'} - \dfrac{1}{s} = \dfrac{1}{f'}\)&emsp;\(A = \dfrac{s'}{s}\)&emsp;\(P = \dfrac{1}{f'}\) (D)

Convergente: real e invertida si el objeto está más allá de <span class="nw">\(F\);</span> virtual, derecha y mayor si está entre \(F\) y la lente

Divergente: siempre virtual, derecha y menor

<span class="nw">\(s' > 0\):</span> real; <span class="nw">\(A < 0\):</span> invertida
{{< /resumen >}}
