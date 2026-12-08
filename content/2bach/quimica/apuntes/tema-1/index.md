---
title: "Tema 1: Estructura atómica"
description: "Tema 1 de Química de 2º de Bachillerato: partículas del átomo e isótopos, espectros atómicos, modelo de Bohr, modelo mecanocuántico, números cuánticos y orbitales, configuración electrónica y cómo lo pregunta la PAU de Andalucía."
summary: "Del átomo de Dalton a los orbitales: espectros, Bohr, números cuánticos y configuraciones electrónicas, con cuestiones de la PAU."
date: 2026-12-01
weight: 10
tema: 1
materia: ["quimica"]
pdf: "apuntes-estructura-atomica.pdf"
paginas: 18
tags: ["modelos atómicos", "espectros atómicos", "números cuánticos", "orbitales", "configuración electrónica"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque A de la PAU"
  pregunta: "¿Por qué el hidrógeno caliente brilla solo en cuatro colores, y no en todos los del arcoíris?"
  texto: "Esas cuatro rayas fueron la primera pista de que la energía de los electrones en el átomo no puede tomar cualquier valor. De ahí salió la mecánica cuántica, y con ella los orbitales y las configuraciones electrónicas que explican toda la química."
  figura: "apertura.svg"
  figura_alt: "Átomo de Bohr con el núcleo y las órbitas n = 1 a 4; un electrón salta de la órbita 3 a la 2 y emite un fotón de energía h f. A la derecha, el espectro de emisión del hidrógeno: cuatro rayas de colores, a 410, 434, 486 y 656 nm, sobre fondo oscuro."
  cita:
    texto: "Fue el acontecimiento más increíble que me ha ocurrido en la vida. Era casi tan increíble como si disparases un proyectil de quince pulgadas contra una hoja de papel de seda y volviera y te golpease."
    autor: "Ernest Rutherford"
    obra: "sobre el experimento de la lámina de oro; conferencia de 1936"
  pau:
    n: 40
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen una cuestión de este tema: la primera pregunta (1A o 1B; antes, B1)."
---

{{< katex >}}

## 1.1 El átomo y sus partículas

La idea de que la materia está hecha de átomos es de la Grecia clásica, pero el primer modelo científico es el de Dalton, de 1803: átomos indivisibles, iguales para cada elemento. En poco más de un siglo se descubrió que el átomo tiene partes (electrones, núcleo, protones, neutrones) y que sus electrones no se comportan como pequeñas bolas.

{{< figura src="tiempo.svg" alt="Línea del tiempo de 1803 a 1932: Dalton, átomos indivisibles (1803); Thomson, el electrón (1897); Planck, cuantos de energía (1900); Rutherford, el núcleo (1911); Bohr, órbitas cuantizadas (1913); De Broglie, ondas de materia (1924); Schrödinger, orbitales (1926); Heisenberg, incertidumbre (1927); Chadwick, el neutrón (1932)." clase="ancha" pie="De Dalton a Chadwick: los descubrimientos que llevaron al modelo actual del átomo." >}}

### Los modelos de Thomson y Rutherford

{{< margen nota "Por qué falló Rutherford" >}}Según el electromagnetismo clásico, una carga que gira radia energía. El electrón perdería energía y caería al núcleo en una fracción de segundo.{{< /margen >}}

En 1897, J. J. Thomson descubrió el **electrón** y propuso que el átomo era una esfera de carga positiva con los electrones incrustados. En 1911, Rutherford bombardeó una lámina de oro con partículas alfa: casi todas la atravesaban, pero unas pocas rebotaban. Concluyó que el átomo es casi vacío y que su carga positiva y casi toda su masa están concentradas en un **núcleo** diminuto, con los electrones girando a su alrededor.

El modelo de Rutherford explicaba la dispersión, pero tenía dos problemas: no explicaba por qué el átomo es estable ni por qué los átomos emiten luz solo de algunas frecuencias. Los resolvió, en parte, el modelo de Bohr (apartado 1.3).

### Número atómico, número másico e isótopos

{{< margen pau >}}Partículas, isótopos e iones: P1 a P5.{{< /margen >}}

El núcleo contiene **protones** (carga <span class="nw">\(+e\))</span> y **neutrones** (sin carga), con una masa de aproximadamente 1 u cada uno. Los **electrones** (carga <span class="nw">\(-e\))</span> tienen una masa unas 1840 veces menor.

| Magnitud | Qué indica | En \({}^{35}_{17}\mathrm{Cl}\) |
| :--- | :--- | :--- |
| **Número atómico, \(Z\)** | Número de protones. Identifica al elemento | 17 protones |
| **Número másico, \(A\)** | Protones más neutrones: \(A = Z + N\) | 18 neutrones |
| **Electrones** | En un átomo neutro, <span class="nw">\(Z\);</span> en un ion, \(Z\) menos la carga | 17 (y 18 en <span class="nw">\(\ce{Cl-}\))</span> |

{{< margen error >}}Decir que los isótopos tienen distinto número de electrones o distinto <span class="nw">\(Z\).</span> Tienen el mismo \(Z\) (son el mismo elemento) y distinto número de neutrones.{{< /margen >}}

Los **isótopos** son átomos de un mismo elemento (mismo <span class="nw">\(Z\))</span> con distinto número de neutrones y, por tanto, distinto <span class="nw">\(A\):</span> \({}^{35}_{17}\mathrm{Cl}\) y <span class="nw">\({}^{37}_{17}\mathrm{Cl}\).</span> Tienen las mismas propiedades químicas porque tienen los mismos electrones. Dos especies son **isoelectrónicas** si tienen el mismo número de electrones, aunque sean de elementos distintos: <span class="nw">\(\ce{Na+}\),</span> \(\ce{Ne}\) y \(\ce{F-}\) tienen 10.

{{< margen >}}La masa atómica del cloro, 35,45, no es entera porque es un promedio de \({}^{35}\mathrm{Cl}\) (75,8 %) y \({}^{37}\mathrm{Cl}\) (24,2 %).{{< /margen >}}
{{< margen nota "Ejemplo 1.1" >}}\({}^{56}_{26}\mathrm{Fe^{3+}}\) tiene 26 protones, \(56 - 26 = 30\) neutrones y, como ha perdido tres electrones, \(26 - 3 = 23\) electrones.{{< /margen >}}

La **masa atómica** de un elemento es la media de las masas de sus isótopos, ponderada con su abundancia en la naturaleza.

## 1.2 La luz y los espectros atómicos

### La radiación electromagnética

La luz es una onda electromagnética. Se caracteriza por su **longitud de onda** \(\lambda\) y su **frecuencia** \(f\) (también <span class="nw">\(\nu\)),</span> relacionadas con la velocidad de la luz en el vacío, <span class="nw">\(c = 3{,}00\cdot 10^{8}\ \mathrm{m\,s^{-1}}\):</span>

{{< formula >}}c = \lambda\,f{{< /formula >}}

{{< margen >}}El espectro visible va, aproximadamente, de 400 nm (violeta) a 700 nm (rojo). Por debajo está el ultravioleta y por encima el infrarrojo.{{< /margen >}}

El conjunto de todas las radiaciones, ordenadas por su longitud de onda, es el **espectro electromagnético**: rayos gamma, rayos X, ultravioleta, visible, infrarrojo, microondas y ondas de radio.

### La hipótesis de Planck

{{< margen pau >}}Solo cualitativo: desde 2020 no se ha pedido calcular la energía de un fotón. Los cálculos de este apartado y del siguiente son para entender el modelo.{{< /margen >}}
{{< margen nota "En Física" >}}El efecto fotoeléctrico, que Einstein explicó en 1905 con esta misma idea, se estudia en el tema 7 de Física.{{< /margen >}}

En 1900, Planck explicó la radiación que emiten los cuerpos calientes suponiendo que la energía no se emite de forma continua, sino en paquetes, los **cuantos**. Cada cuanto de una radiación de frecuencia \(f\) lleva una energía

{{< formula >}}E = h\,f = \frac{h\,c}{\lambda}{{< /formula >}}

donde \(h = 6{,}626\cdot 10^{-34}\ \mathrm{J\,s}\) es la **constante de Planck**. Einstein dio un paso más: la propia luz está formada por cuantos, los **fotones**.

{{< margen error >}}Pensar que una luz más intensa tiene fotones más energéticos. La energía de cada fotón solo depende de su frecuencia; la intensidad indica cuántos fotones hay.{{< /margen >}}

Cuanto mayor es la frecuencia (y menor la longitud de onda), más energía lleva cada fotón: un fotón ultravioleta tiene más energía que uno rojo. Por ejemplo (ejemplo 1.2 del PDF), un fotón verde de 500 nm lleva <span class="nw">\(E = hc/\lambda = 3{,}98\cdot 10^{-19}\ \mathrm{J}\);</span> un mol de esos fotones, <span class="nw">\(239\ \mathrm{kJ\,mol^{-1}}\),</span> del orden de una energía de enlace.

### Espectros atómicos

Si se calienta un gas o se hace pasar por él una descarga eléctrica, emite luz. Al separarla con un prisma no se obtiene un arcoíris continuo, sino unas pocas **rayas** de colores sobre fondo negro: es el **espectro de emisión**. Si se ilumina el gas frío con luz blanca, absorbe exactamente esas mismas longitudes de onda y aparecen rayas negras: el **espectro de absorción**.

{{< figura src="espectro.svg" alt="Franja oscura con cuatro rayas de colores a 410, 434, 486 y 656 nanómetros: el espectro visible del hidrógeno." ancho="370" pie="Las cuatro rayas visibles del espectro del hidrógeno (serie de Balmer), en nanómetros." >}}

Cada elemento tiene su propio espectro, como una huella dactilar. Las rayas del hidrógeno se agrupan en series (Lyman en el ultravioleta, Balmer en el visible, Paschen en el infrarrojo…), y sus longitudes de onda cumplen una fórmula sencilla, la de Rydberg:

\[
\frac{1}{\lambda} = R_H\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right) \qquad n_2 > n_1
\]

con <span class="nw">\(R_H = 1{,}097\cdot 10^{7}\ \mathrm{m^{-1}}\).</span> Que solo aparezcan algunas frecuencias quiere decir que el átomo solo puede emitir o absorber algunas energías.

{{< ampliacion "El helio se descubrió en el Sol" >}}
Durante el eclipse de 1868, los astrónomos que estudiaban el espectro de la corona solar encontraron una raya amarilla que no coincidía con la de ningún elemento conocido. Lockyer la atribuyó a un elemento nuevo y lo llamó *helio*, del griego *helios*, el Sol. En la Tierra no se aisló hasta 1895. La espectroscopia sigue siendo la forma de saber de qué están hechas las estrellas.
{{< /ampliacion >}}

## 1.3 El modelo atómico de Bohr

En 1913, Bohr aplicó la idea de Planck al átomo de hidrógeno. Mantuvo el núcleo de Rutherford, pero añadió tres postulados:

1. El electrón gira alrededor del núcleo en órbitas circulares sin emitir energía (*órbitas estacionarias*).
2. Solo están permitidas algunas órbitas, cada una con una energía fija. Se numeran con el **número cuántico principal** \(n = 1, 2, 3\ldots\)
3. El electrón solo emite o absorbe energía al saltar de una órbita a otra, en forma de un fotón cuya energía es la diferencia entre las dos:

{{< formula >}}\Delta E = E_{\text{final}} - E_{\text{inicial}} = \pm\,h\,f{{< /formula >}}

### Los niveles de energía del hidrógeno

{{< margen pau >}}Solo cualitativo: ¿se absorbe o se emite energía en un salto? Es la cuestión P6 a). Los cálculos con \(E_n\) no han salido desde 2020.{{< /margen >}}

La energía del electrón en la órbita \(n\) es

{{< formula >}}E_n = -\frac{2{,}18\cdot 10^{-18}\ \mathrm{J}}{n^2}{{< /formula >}}

{{< margen >}}La energía es negativa porque el electrón está ligado al núcleo. \(E = 0\) corresponde al electrón libre, separado del átomo <span class="nw">\((n = \infty)\).</span>{{< /margen >}}

El nivel más bajo, <span class="nw">\(n = 1\),</span> es el **estado fundamental**; los demás son **estados excitados**. Al subir de nivel (hacia \(n\) mayor), la energía aumenta y el electrón *absorbe* un fotón; al bajar, la energía disminuye y *emite* un fotón. La energía necesaria para arrancar el electrón desde \(n = 1\) es la **energía de ionización**: <span class="nw">\(2{,}18\cdot 10^{-18}\ \mathrm{J}\),</span> o 1312 kJ/mol.

{{< figura src="niveles.svg" alt="Diagrama de niveles de energía del hidrógeno, de n = 1 a n = 5 y n = infinito (E = 0). Flechas hacia n = 1 (serie de Lyman, ultravioleta), hacia n = 2 (Balmer, visible, en rojo, verde azulado y azul) y hacia n = 3 (Paschen, infrarrojo)." ancho="440" pie="Niveles de energía del hidrógeno. Los saltos que terminan en \(n = 1\) forman la serie de Lyman; en \(n = 2\), la de Balmer; en \(n = 3\), la de Paschen." >}}

{{< margen >}}Es la raya roja de 656 nm del espectro: el modelo de Bohr reproduce las rayas del hidrógeno.{{< /margen >}}

{{< resuelto "1.3" "La raya roja del hidrógeno" >}}
Calcula la energía y la longitud de onda del fotón que emite el electrón del hidrógeno al pasar de \(n = 3\) a <span class="nw">\(n = 2\).</span>
<!-- resolucion -->
\[
\begin{aligned}
\Delta E = E_2 - E_3 &= -2{,}18\cdot 10^{-18}\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\\
&= -3{,}03\cdot 10^{-19}\ \mathrm{J}
\end{aligned}
\]

El signo negativo indica que el átomo pierde energía: emite un fotón de <span class="nw">\(3{,}03\cdot 10^{-19}\ \mathrm{J}\).</span>

\[
\begin{aligned}
\lambda = \frac{h\,c}{|\Delta E|} &= \frac{6{,}626\cdot 10^{-34}\cdot 3{,}00\cdot 10^{8}}{3{,}03\cdot 10^{-19}}\\
&= 6{,}56\cdot 10^{-7}\ \mathrm{m} = 656\ \mathrm{nm}
\end{aligned}
\]
{{< /resuelto >}}

### Limitaciones del modelo de Bohr

El modelo explicaba muy bien el hidrógeno, pero fallaba con los átomos de más de un electrón y no explicaba por qué algunas rayas se desdoblan en varias muy próximas. Además, mezclaba ideas clásicas (órbitas) con una cuantización impuesta sin justificarla. La explicación llegó con la mecánica cuántica.

## 1.4 El modelo mecanocuántico

### La dualidad onda-corpúsculo

{{< margen pau >}}Solo cualitativo: qué dicen De Broglie y Heisenberg y por qué no hay órbitas. Los cálculos con \(\lambda = h/m\,v\) y \(\Delta x\,\Delta p\) no han salido desde 2020.{{< /margen >}}
{{< margen nota "Comprobación" >}}En 1927, Davisson y Germer observaron difracción de electrones en un cristal de níquel, como si fueran ondas: De Broglie tenía razón.{{< /margen >}}

En 1924, De Broglie propuso que, si la luz se comporta a veces como partícula, las partículas también se comportan como ondas. Una partícula de masa \(m\) y velocidad \(v\) tiene asociada una onda de longitud

{{< formula >}}\lambda = \frac{h}{m\,v}{{< /formula >}}

{{< margen nota "Ejemplo 1.4" >}}Un electrón a \(2{,}0\cdot 10^{6}\ \mathrm{m\,s^{-1}}\) tiene <span class="nw">\(\lambda = 3{,}6\cdot 10^{-10}\ \mathrm{m}\),</span> como el tamaño de un átomo; una pelota de 150 g a 30 m/s, <span class="nw">\(1{,}5\cdot 10^{-34}\ \mathrm{m}\):</span> su carácter ondulatorio no se manifiesta.{{< /margen >}}

Para un electrón, \(\lambda\) es del orden del tamaño de un átomo y los efectos ondulatorios son importantes; para un objeto cotidiano, \(\lambda\) es tan pequeña que no se puede observar.

### El principio de incertidumbre

{{< margen error >}}Atribuir la incertidumbre a que los aparatos de medida son imperfectos. Es una propiedad de la naturaleza: no existe una posición y una velocidad exactas a la vez.{{< /margen >}}

En 1927, Heisenberg demostró que no se pueden conocer a la vez, con precisión ilimitada, la posición y el momento lineal \((p = m\,v)\) de una partícula:

{{< formula >}}\Delta x\cdot\Delta p \geq \frac{h}{4\pi}{{< /formula >}}

Para el electrón de un átomo, la consecuencia es enorme: si se conoce su posición con la precisión del tamaño del átomo, su velocidad queda muy indeterminada. No tiene sentido hablar de una *órbita*, una trayectoria definida como la de Bohr.

### Orbitales

{{< margen pau >}}La diferencia entre órbita y orbital, y entre el modelo de Bohr y el actual, es teoría que suele aparecer dentro de las cuestiones de verdadero o falso.{{< /margen >}}

En 1926, Schrödinger describió el electrón con una ecuación de ondas. Sus soluciones, las **funciones de onda**, no dan la trayectoria del electrón, sino la probabilidad de encontrarlo en cada punto.

{{< clave >}}
Una **órbita** (Bohr) es una trayectoria definida. Un **orbital** (mecánica cuántica) es la región del espacio en la que la probabilidad de encontrar al electrón es alta (normalmente, el 90 %). Cada orbital tiene una energía, una forma y una orientación, y en él caben como máximo dos electrones.
{{< /clave >}}

## 1.5 Números cuánticos y orbitales

### Los cuatro números cuánticos

{{< margen pau >}}Combinaciones posibles e imposibles, y cuántos electrones caben: P7 a P14. Es lo más preguntado del tema.{{< /margen >}}

Cada orbital queda definido por tres números cuánticos, que salen de la ecuación de Schrödinger. El electrón tiene además un cuarto número, el de espín:

| Número cuántico | Valores | Qué determina |
| :--- | :--- | :--- |
| **Principal, \(n\)** | \(1, 2, 3, \ldots\) | El nivel: tamaño y, sobre todo, energía del orbital |
| **Secundario o azimutal, \(l\)** | \(0, 1, \ldots, n - 1\) | El subnivel y la forma: \(l = 0\) (s), 1 (p), 2 (d), 3 (f) |
| **Magnético, \(m_l\)** | \(-l, \ldots, 0, \ldots, +l\) | La orientación del orbital en el espacio |
| **De espín, \(m_s\)** | \(+\tfrac12\) o \(-\tfrac12\) | El giro del electrón sobre sí mismo (solo del electrón, no del orbital) |

{{< margen error >}}Escribir \(l = n\) o <span class="nw">\(|m_l| > l\).</span> Las combinaciones \((2, 2, 0)\) y \((2, 0, 3)\) son imposibles.{{< /margen >}}

Un orbital se describe con tres números, <span class="nw">\((n, l, m_l)\),</span> y un electrón con cuatro, <span class="nw">\((n, l, m_l, m_s)\).</span> Las reglas que limitan los valores sirven para decidir si una combinación es posible: \(l\) va de 0 a \(n - 1\) y \(m_l\) va de \(-l\) a <span class="nw">\(+l\).</span>

### Cuántos orbitales y cuántos electrones

Para cada valor de \(l\) hay \(2l + 1\) valores de <span class="nw">\(m_l\),</span> es decir, \(2l + 1\) orbitales: un orbital s, tres p, cinco d y siete f. Como en cada orbital caben dos electrones (con espines opuestos), un subnivel admite \(2(2l + 1)\) electrones y un nivel, <span class="nw">\(2n^2\):</span>

| \(n\) | \(l\) | Subniveles | Orbitales | Electrones |
| :---: | :---: | :--- | :---: | :---: |
| 1 | 0 | 1s | 1 | 2 |
| 2 | 0, 1 | 2s, 2p | \(1 + 3 = 4\) | 8 |
| 3 | 0, 1, 2 | 3s, 3p, 3d | \(1 + 3 + 5 = 9\) | 18 |
| 4 | 0, 1, 2, 3 | 4s, 4p, 4d, 4f | \(1 + 3 + 5 + 7 = 16\) | 32 |

{{< figura src="orbitales.svg" alt="Formas de los orbitales: el s, una esfera; los tres p, dos lóbulos a lo largo de cada eje; un d, cuatro lóbulos en forma de trébol." ancho="420" pie="Formas de los orbitales: el s es esférico; los tres p tienen dos lóbulos orientados según los ejes; los d, en su mayoría, cuatro lóbulos." >}}

{{< margen >}}Para contar electrones con algunos números fijados, cuenta los orbitales compatibles y multiplica por 2 (o por 1 si también se fija <span class="nw">\(m_s\)).</span>{{< /margen >}}

{{< resuelto "1.5" "Combinaciones posibles e imposibles" >}}
Razona si son posibles estas combinaciones de números cuánticos e indica, en su caso, el orbital: <span class="nw">\((3, 2, -2, +\tfrac12)\);</span> <span class="nw">\((2, 2, 0, -\tfrac12)\);</span> <span class="nw">\((4, 1, 2, +\tfrac12)\).</span> ¿Cuántos electrones pueden tener \(n = 3\) y \(m_l = 0\)?
<!-- resolucion -->
<span class="nw">\((3, 2, -2, +\tfrac12)\):</span> posible; \(l = 2\) es d y \(m_l = -2\) está entre \(-2\) y <span class="nw">\(+2\):</span> un electrón 3d. <span class="nw">\((2, 2, 0, -\tfrac12)\):</span> imposible, porque con <span class="nw">\(n = 2\),</span> \(l\) solo puede valer 0 o 1. <span class="nw">\((4, 1, 2, +\tfrac12)\):</span> imposible, porque con <span class="nw">\(l = 1\),</span> \(m_l\) solo puede valer <span class="nw">\(-1\),</span> 0 o <span class="nw">\(+1\).</span>

Con <span class="nw">\(n = 3\),</span> \(m_l = 0\) aparece en <span class="nw">\(l = 0\),</span> 1 y 2: tres orbitales (3s, uno de los 3p y uno de los 3d), con 6 electrones como máximo.
{{< /resuelto >}}

## 1.6 La configuración electrónica

La **configuración electrónica** indica cómo se reparten los electrones de un átomo en sus orbitales. En el **estado fundamental** (el de menor energía) se cumplen tres reglas.

### El orden de llenado

{{< margen nota "Regla de n + l" >}}Se llena antes el subnivel con menor <span class="nw">\(n + l\);</span> si empatan, el de menor <span class="nw">\(n\).</span> 4s \((n + l = 4)\) va antes que 3d <span class="nw">\((n + l = 5)\).</span>{{< /margen >}}

**Principio de mínima energía (Aufbau).** Los electrones ocupan primero los orbitales de menor energía. En los átomos con varios electrones, la energía depende de \(n\) y de <span class="nw">\(l\),</span> y el orden que resulta es el del **diagrama de Moeller**:

{{< figura src="moeller.svg" alt="Diagrama de Moeller: los subniveles 1s; 2s 2p; 3s 3p 3d; 4s 4p 4d 4f; 5s 5p 5d 5f; 6s 6p 6d; 7s 7p en filas, cruzados por flechas diagonales que dan el orden de llenado." ancho="170" pie="Diagrama de Moeller: se sigue cada diagonal de arriba abajo, empezando por la de 1s. Orden: 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s…" >}}

### Pauli y Hund

{{< margen pau >}}Electrones desapareados: P7 b), P10 d), P11 c), P15 d), P17 a) y P19 b).{{< /margen >}}

**Principio de exclusión de Pauli.** En un átomo no puede haber dos electrones con los cuatro números cuánticos iguales. Por eso en un orbital caben como máximo dos electrones, y con espines opuestos.

{{< margen error >}}Emparejar electrones antes de tiempo: el nitrógeno no tiene un orbital 2p lleno y otro con uno, sino tres orbitales 2p con un electrón cada uno.{{< /margen >}}

**Regla de máxima multiplicidad de Hund.** Cuando hay varios orbitales de la misma energía (los tres p, los cinco d), los electrones se reparten entre ellos con el mismo espín antes de emparejarse. Así quedan **electrones desapareados**:

{{< figura src="cajas.svg" alt="Diagrama de cajas: el nitrógeno, Z = 7, tiene 1s y 2s llenos y un electrón en cada uno de los tres orbitales 2p; el oxígeno, Z = 8, tiene 1s y 2s llenos, un 2p con dos electrones y dos 2p con uno." ancho="200" >}}

El nitrógeno tiene tres electrones desapareados y el oxígeno, dos. Un subnivel d con 6 electrones tiene 4 desapareados: cinco con el mismo espín y el sexto ya emparejado.

### Cómo se escribe

{{< margen >}}Abreviada: se escribe entre corchetes el gas noble anterior. Hierro: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^6}\).</span>{{< /margen >}}

Se escriben los subniveles en orden de llenado, con el número de electrones como superíndice: el hierro \((Z = 26)\) es <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^6}\).</span> La **capa de valencia** es la del último nivel <span class="nw">(\(n\)</span> mayor): en el hierro, <span class="nw">\(\mathrm{4s^2}\).</span>

El **electrón diferenciador** es el último que entra, el que distingue a un átomo del anterior en la tabla. Sus números cuánticos se piden mucho: en el hierro está en un orbital 3d, así que <span class="nw">\(n = 3\),</span> <span class="nw">\(l = 2\),</span> cualquier \(m_l\) entre \(-2\) y \(+2\) y <span class="nw">\(m_s = \pm\tfrac12\);</span> por ejemplo, <span class="nw">\((3, 2, -2, -\tfrac12)\).</span>

### Iones y estados excitados

{{< margen error >}}Quitar los electrones del último subnivel escrito. Los metales de transición pierden primero los 4s: \(\ce{Fe^{2+}}\) es <span class="nw">\(\mathrm{[Ar]\,3d^6}\),</span> no <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^4}\).</span>{{< /margen >}}

Un **anión** tiene más electrones: se añaden siguiendo el orden de llenado <span class="nw">(\(\ce{S^{2-}}\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^6}\)).</span> Un **catión** tiene menos: se quitan primero los del nivel más externo, el de \(n\) mayor.

Una configuración es **excitada** si cumple Pauli pero algún electrón ocupa un orbital de más energía que otro que queda libre <span class="nw">(\(\mathrm{1s^2\,2s^1\,2p^1}\)</span> es berilio excitado). Es **imposible** si incumple Pauli: \(\mathrm{1s^3}\) o <span class="nw">\(\mathrm{2p^7}\).</span> Un átomo excitado sigue siendo el mismo elemento, porque tiene el mismo <span class="nw">\(Z\).</span>

{{< margen >}}<span class="nw">\(\ce{Fe^{3+}}\),</span> con el subnivel 3d semilleno, es especialmente estable; por eso el hierro forma con facilidad compuestos de hierro(III).{{< /margen >}}

{{< resuelto "1.6" "El hierro y sus iones" >}}
Escribe la configuración del hierro \((Z = 26)\) y de los iones \(\ce{Fe^{2+}}\) y <span class="nw">\(\ce{Fe^{3+}}\),</span> y di cuántos electrones desapareados tiene cada uno.
<!-- resolucion -->
<span class="nw">\(\ce{Fe}\):</span> <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^6}\).</span> Los cinco orbitales 3d tienen 6 electrones: cuatro desapareados.

<span class="nw">\(\ce{Fe^{2+}}\):</span> pierde los dos 4s, <span class="nw">\(\mathrm{[Ar]\,3d^6}\):</span> cuatro desapareados.

<span class="nw">\(\ce{Fe^{3+}}\):</span> pierde además un 3d, <span class="nw">\(\mathrm{[Ar]\,3d^5}\):</span> cinco desapareados.
{{< /resuelto >}}

{{< ampliacion "Cromo y cobre: dos excepciones" >}}
El diagrama de Moeller predice \(\mathrm{[Ar]\,4s^2\,3d^4}\) para el cromo y \(\mathrm{[Ar]\,4s^2\,3d^9}\) para el cobre. Las configuraciones reales son \(\mathrm{[Ar]\,4s^1\,3d^5}\) y <span class="nw">\(\mathrm{[Ar]\,4s^1\,3d^{10}}\):</span> un electrón 4s pasa al 3d para dejar el subnivel d semilleno o lleno, que es más estable. A la plata y al oro les pasa lo mismo que al cobre.
{{< /ampliacion >}}

## 1.7 La configuración y la tabla periódica

{{< margen nota "En el tema 2" >}}Aquí solo se sitúa un elemento en la tabla a partir de su configuración. Cómo varían el radio, la energía de ionización o la electronegatividad se estudia en el tema 2.{{< /margen >}}

La tabla periódica ordena los elementos por su número atómico, y su forma es la del orden de llenado: cada fila empieza al abrir un nivel nuevo y cada bloque corresponde a un tipo de subnivel.

### Periodo y grupo

{{< margen pau >}}Situar un elemento en la tabla desde su configuración: P1 c), P13 b), P14 a), P17 b) y P22 b).{{< /margen >}}

- El **periodo** es el número cuántico principal más alto de la configuración: \(\mathrm{[Ar]\,4s^2\,3d^6}\) está en el periodo 4.
- El **grupo** sale de los electrones del último nivel y, en los metales de transición, del subnivel d que se está llenando:

| Termina en | Grupo | Ejemplo |
| :--- | :--- | :--- |
| <span class="nw">\(n\mathrm{s^1}\),</span> \(n\mathrm{s^2}\) | 1, 2 (bloque s) | Na: <span class="nw">\(\mathrm{[Ne]\,3s^1}\),</span> grupo 1 |
| \(n\mathrm{s^2}\,(n-1)\mathrm{d}^x\) | <span class="nw">\(2 + x\):</span> del 3 al 12 (bloque d) | Mn: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\),</span> grupo 7 |
| \(n\mathrm{s^2}\,n\mathrm{p}^x\) | <span class="nw">\(12 + x\):</span> del 13 al 18 (bloque p) | Br: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}\,4p^5}\),</span> grupo 17 |

{{< margen error >}}Contar los electrones d de la capa anterior en los grupos 13 a 18. El bromo tiene 7 electrones de valencia <span class="nw">\((\mathrm{4s^2\,4p^5})\),</span> no 17.{{< /margen >}}

Los elementos de un mismo grupo tienen la misma configuración en su capa de valencia y, por eso, propiedades químicas parecidas. El helio, <span class="nw">\(\mathrm{1s^2}\),</span> es la excepción: está en el grupo 18 porque tiene su capa completa, como los demás gases nobles.

### El ion más estable

{{< margen pau >}}Ion más estable: P5 c), P12 a), P21 c) y P22.{{< /margen >}}

Los átomos de los grupos principales tienden a ganar o perder electrones hasta conseguir la configuración del gas noble más próximo, con la capa de valencia llena <span class="nw">\((n\mathrm{s^2}\,n\mathrm{p^6})\):</span> el **octeto**.

- Grupos 1, 2 y 13: pierden sus 1, 2 o 3 electrones de valencia: <span class="nw">\(\ce{Na+}\),</span> <span class="nw">\(\ce{Ca^{2+}}\),</span> <span class="nw">\(\ce{Al^{3+}}\).</span>
- Grupos 15, 16 y 17: ganan 3, 2 o 1 electrones: <span class="nw">\(\ce{N^{3-}}\),</span> <span class="nw">\(\ce{S^{2-}}\),</span> <span class="nw">\(\ce{Cl-}\).</span>
- Grupo 12: pierde los dos \(n\)s y queda con el subnivel d lleno: <span class="nw">\(\ce{Zn^{2+}}\),</span> <span class="nw">\(\ce{Cd^{2+}}\).</span>

### Cómo responder las cuestiones del tema

{{< margen nota "Criterios de la PAU" >}}En las cuestiones se valora «la claridad y la coherencia de las explicaciones». Una respuesta sin justificar no puntúa, aunque sea correcta.{{< /margen >}}

Las cuestiones de este tema son casi siempre de verdadero o falso o piden escribir y razonar configuraciones. Para que la respuesta puntúe entera:

1. **Escribe la configuración** de cada elemento o ion que aparezca, aunque no la pidan: casi todo se deduce de ella.
2. **Nombra la regla** que decide cada apartado: Pauli, Hund, los valores permitidos de \(l\) y <span class="nw">\(m_l\),</span> la definición de isótopo…
3. **Concluye explícitamente**: «la afirmación es falsa», «la combinación no es posible».

{{< margen >}}Cualquier \(m_l\) <span class="nw">(\(-1\),</span> 0, <span class="nw">\(+1\))</span> y cualquier \(m_s\) son válidos para el electrón diferenciador si se justifican: la PAU pide «una posible combinación».{{< /margen >}}

{{< resuelto "1.7" "Una cuestión completa" >}}
Para el elemento de número atómico 35: *a)* escribe su configuración y sitúalo en la tabla; *b)* da una combinación de números cuánticos para su electrón diferenciador; *c)* razona cuál es su ion más estable.
<!-- resolucion -->
*a)* <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^{10}\,4p^5}\).</span> El nivel más alto es <span class="nw">\(n = 4\):</span> periodo 4. Termina en <span class="nw">\(n\mathrm{s^2}\,n\mathrm{p^5}\):</span> grupo <span class="nw">\(12 + 5 = 17\),</span> los halógenos. Es el bromo.

*b)* El último electrón entra en un orbital 4p: <span class="nw">\(n = 4\),</span> <span class="nw">\(l = 1\);</span> por ejemplo, <span class="nw">\((4, 1, 0, -\tfrac12)\).</span>

*c)* Le falta un electrón para completar <span class="nw">\(\mathrm{4s^2\,4p^6}\),</span> la configuración del criptón. Su ion más estable es <span class="nw">\(\ce{Br-}\).</span>
{{< /resuelto >}}

## Así lo pregunta la PAU {.pau}

Cinco de las 22 cuestiones de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Cuando una cuestión mezcla este tema con el siguiente, solo se copian los apartados de este. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="2" ref="Julio 2024 · Reserva" apartado="Pregunta B2" >}}
El elemento He precede al Li en la tabla periódica. Razone si las siguientes afirmaciones son verdaderas o falsas: *a)* El número atómico del ion \(\ce{Li+}\) es igual al del átomo de He. *b)* El ion \(\ce{Li+}\) y el átomo de He son isótopos. *c)* El número de electrones del ion \(\ce{Li+}\) es igual al del átomo de He.
<!-- solucion -->
*a)* Falso: \(Z = 3\) para el litio (y su ion) y \(Z = 2\) para el helio. *b)* Falso: los isótopos tienen el mismo <span class="nw">\(Z\),</span> y estos no. *c)* Verdadero: el \(\ce{Li+}\) ha perdido un electrón y tiene 2, como el helio <span class="nw">(\(\mathrm{1s^2}\)):</span> son isoelectrónicos.
{{< /pau >}}

{{< pau n="6" ref="Junio 2022 · Reserva" apartado="Pregunta B1" >}}
*a)* De acuerdo con los postulados del modelo atómico de Bohr, razone si cuando se produce una transición de un electrón de una órbita \(n\) a otra \(n+1\) se absorbe o se emite energía. *b)* Justifique a qué grupo pertenece el elemento X si la especie \(\ce{X^{2-}}\) tiene 8 electrones externos. *c)* En el átomo con <span class="nw">\(Z = 25\),</span> ¿es posible que exista un electrón definido como \((3, 1, 0, -1/2)\)? Justifique la respuesta.
<!-- solucion -->
*a)* Se absorbe: <span class="nw">\(E_{n+1} > E_n\),</span> así que <span class="nw">\(\Delta E = h\,f > 0\).</span> *b)* Si \(\ce{X^{2-}}\) tiene 8 electrones externos, X tiene 6: <span class="nw">\(n\mathrm{s^2}\,n\mathrm{p^4}\),</span> grupo 16. *c)* Sí: el manganeso es <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\),</span> con el 3p lleno, y la combinación es válida (un orbital 3p).
{{< /pau >}}

{{< pau n="7" ref="Julio 2026 · Titular" apartado="Pregunta 1A" >}}
Razone si son verdaderas o falsas las siguientes afirmaciones: *a)* En un orbital 2p solo puede haber 2 electrones. *b)* Si en los orbitales 3d se colocan 6 electrones no hay ninguno desapareado. *c)* El número máximo de electrones con la combinación de números cuánticos \(n = 4\) y \(m = -2\) es 6. *d)* Una posible combinación de números cuánticos para un orbital 2p sería <span class="nw">\((2,1,0)\).</span>
<!-- solucion -->
*a)* Verdadero, por el principio de Pauli. *b)* Falso: por la regla de Hund, cinco con el mismo espín y el sexto emparejado; quedan 4 desapareados. *c)* Falso: \(m = -2\) solo existe con \(l = 2\) y <span class="nw">\(l = 3\):</span> dos orbitales, 4 electrones. *d)* Verdadero: \(l = 1\) es p y \(m_l = 0\) es válido.
{{< /pau >}}

{{< pau n="14" ref="Junio 2024 · Reserva" apartado="Pregunta B1 a), b)" >}}
Dados los elementos A \((Z = 19)\) y B <span class="nw">\((Z = 36)\):</span> *a)* Escriba las configuraciones electrónicas de los átomos en estado fundamental indicando el grupo y período al que pertenecen en el sistema periódico. *b)* Justifique si los siguientes números cuánticos podrían corresponder al electrón diferenciador de alguno de ellos, indicando a cuál: <span class="nw">\((5, 1, -1, +1/2)\);</span> \((4, 0, 0, -1/2)\) y <span class="nw">\((4, 1, 3, +1/2)\).</span>
<!-- solucion -->
*a)* A: <span class="nw">\(\mathrm{[Ar]\,4s^1}\),</span> periodo 4, grupo 1 (potasio); B: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}\,4p^6}\),</span> periodo 4, grupo 18 (criptón). *b)* <span class="nw">\((5, 1, -1, +\tfrac12)\):</span> posible, pero es un 5p, de ninguno; <span class="nw">\((4, 0, 0, -\tfrac12)\):</span> el de A (4s); <span class="nw">\((4, 1, 3, +\tfrac12)\):</span> imposible, porque <span class="nw">\(|m_l| > l\).</span>
{{< /pau >}}

{{< pau n="17" ref="Julio 2021 · Titular" apartado="Pregunta B1" >}}
Dados los elementos de números atómicos 19, 25, 30 y 48. Indique razonadamente: *a)* ¿Cuál o cuáles presentan algún electrón desapareado? *b)* ¿Cuáles pertenecen al mismo grupo? *c)* ¿Cuál podría dar un ion estable de carga \(+1\)?
<!-- solucion -->
Configuraciones: 19, <span class="nw">\(\mathrm{[Ar]\,4s^1}\);</span> 25, <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\);</span> 30, <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}}\);</span> 48, <span class="nw">\(\mathrm{[Kr]\,5s^2\,4d^{10}}\).</span> *a)* El 19 (uno) y el 25 (cinco). *b)* El 30 y el 48, en el grupo 12: <span class="nw">\((n-1)\mathrm{d^{10}}\,n\mathrm{s^2}\).</span> *c)* El 19: al perder el 4s queda como el argón, <span class="nw">\(\ce{K+}\).</span>
{{< /pau >}}

Las 22 cuestiones de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**El átomo**

\(Z\) = protones · \(A = Z + N\) · electrones = \(Z\) − carga

Isótopos: mismo <span class="nw">\(Z\),</span> distinto <span class="nw">\(A\).</span> Isoelectrónicos: mismo número de electrones.

**Luz y Bohr**

\(c = \lambda f\)&emsp;\(E = hf = hc/\lambda\)&emsp;\(E_n = -2{,}18\cdot 10^{-18}/n^2\) J

Subir de nivel: absorbe; bajar: emite. Lyman (UV, a <span class="nw">\(n = 1\))</span> · Balmer (visible, a <span class="nw">\(n = 2\))</span> · Paschen (IR, a <span class="nw">\(n = 3\))</span>

**Mecánica cuántica**

\(\lambda = h/mv\)&emsp;\(\Delta x\,\Delta p \geq h/4\pi\)

Órbita (trayectoria, Bohr) ≠ orbital (región de probabilidad)
<!-- columna -->
**Números cuánticos**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Valores permitidos</p><p>\(n \geq 1\)&emsp;\(0 \leq l \leq n - 1\)&emsp;\(-l \leq m_l \leq +l\)&emsp;\(m_s = \pm\tfrac12\)</p></div>

Orbitales por subnivel: \(2l + 1\) · electrones por nivel: \(2n^2\)

**Configuración**

Moeller <span class="nw">(\(n + l\))</span> · Pauli: máximo 2 por orbital · Hund: desapareados antes de emparejar

Cationes de transición: pierden primero los \(n\)s.

Periodo = \(n\) mayor. Grupo: s (1-2), d <span class="nw">(\(2 + x\)),</span> p <span class="nw">(\(12 + x\)).</span>

**Ideas que suelen preguntar**

- Un orbital se define con tres números cuánticos; el electrón, con cuatro.
- 4s antes que 3d; 5d más energético que 4s.
- Isótopos: distinto número de neutrones, no de electrones.
- Escribe siempre la configuración y concluye.
{{< /resumen >}}
