---
title: "Tema 7: Física relativista y cuántica"
description: "Tema 7 de Física de 2º de Bachillerato: la crisis de la física clásica, el cuerpo negro, la relatividad especial, la hipótesis de Planck y el fotón, el efecto fotoeléctrico, la dualidad onda-corpúsculo de De Broglie, el principio de incertidumbre y cómo lo pregunta la PAU de Andalucía."
summary: "Relatividad especial, fotones, efecto fotoeléctrico, longitud de onda de De Broglie e incertidumbre, con ejercicios de la PAU."
date: 2026-11-30
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-cuantica.pdf"
paginas: 14
tags: ["física cuántica", "relatividad especial", "efecto fotoeléctrico", "De Broglie", "principio de incertidumbre"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque D de la PAU"
  pregunta: "¿Por qué la luz roja no arranca electrones de un metal, por intensa que sea, y un poco de luz ultravioleta sí?"
  texto: "A principios del siglo XX, unos pocos experimentos que la física clásica no sabía explicar obligaron a cambiar las ideas sobre el espacio, el tiempo, la luz y la materia. De ahí nacieron la relatividad y la física cuántica."
  figura: "apertura.png"
  figura_alt: "A la izquierda, fotones de luz ultravioleta, de onda corta, llegan a un metal y cada uno arranca un electrón. A la derecha, muchos fotones de luz roja, de onda larga, llegan al metal y no sale ningún electrón."
  figura_pie: "Efecto fotoeléctrico: cada fotón ultravioleta arranca un electrón; la luz roja no lo consigue por intensa que sea."
  cita:
    texto: "La teoría da mucho, pero apenas nos acerca al secreto del Viejo. Estoy convencido de que Él no juega a los dados."
    autor: "Albert Einstein"
    obra: "Carta a Max Born, 1926"
  pau:
    n: 77
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020: todos de efecto fotoeléctrico o de longitud de onda de De Broglie."
---

{{< katex >}}

## 7.1 La crisis de la física clásica

{{< margen >}}En 1900, lord Kelvin habló de «dos nubes» en el horizonte de la física. De esas nubes salieron la relatividad y la cuántica.{{< /margen >}}

A finales del siglo XIX la física parecía casi completa: la mecánica de Newton, el electromagnetismo de Maxwell y la termodinámica lo explicaban casi todo. Pero algunos experimentos no encajaban:

- La velocidad de la luz resultaba ser la misma para todos los observadores, se movieran como se movieran (experimento de Michelson y Morley, 1887).
- La **radiación del cuerpo negro**: la teoría clásica predecía que un cuerpo caliente debía emitir una cantidad infinita de energía en el ultravioleta.
- El **efecto fotoeléctrico**: la luz arranca electrones de un metal de una forma que la teoría ondulatoria no podía explicar.
- Los **espectros atómicos**: los gases calientes emiten solo ciertas frecuencias, como si la energía de los átomos no pudiera tomar cualquier valor.

El primer problema llevó a la relatividad; los demás, a la física cuántica.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 1887, Hertz, la luz ultravioleta arranca cargas de un metal; 1900, Planck, la energía se emite en cuantos; 1905, Einstein, fotones y relatividad especial; 1913, Bohr, órbitas cuantizadas en el átomo; 1924, De Broglie, las partículas tienen onda asociada; 1926, Schrödinger, ecuación de onda cuántica; 1927, Heisenberg, principio de incertidumbre." pie="Del efecto fotoeléctrico al principio de incertidumbre: la física cuántica se construyó en cuarenta años." >}}

{{< margen >}}Un cuerpo negro absorbe toda la radiación que le llega. Una buena aproximación es un horno con un pequeño agujero.{{< /margen >}}

**El cuerpo negro.** Todo cuerpo caliente emite radiación electromagnética. Al calentarlo, emite más energía y el máximo de emisión se desplaza hacia longitudes de onda menores: un hierro al rojo pasa a amarillo y luego a blanco. La teoría clásica explicaba bien las longitudes de onda largas, pero en las cortas predecía una emisión que crecía sin límite: la llamada *catástrofe ultravioleta*.

{{< figura src="cuerpo-negro.svg" alt="Intensidad emitida frente a la longitud de onda a 5500, 4500 y 3500 kelvin: cada curva tiene un máximo, más alto y a menor longitud de onda cuanto mayor es la temperatura. La predicción clásica, a trazos, crece sin límite hacia las longitudes de onda cortas." ancho="365" pie="Intensidad emitida por un cuerpo negro a tres temperaturas. La predicción clásica (discontinua) diverge en longitudes de onda cortas." >}}

## 7.2 Relatividad especial

{{< margen >}}No ha salido ningún ejercicio de relatividad en la PAU de Andalucía desde 2020, pero forma parte del currículo.{{< /margen >}}

En 1905 Einstein resolvió la contradicción entre la mecánica y el electromagnetismo con dos postulados:

1. Las leyes de la física son las mismas en todos los sistemas de referencia inerciales.
2. La velocidad de la luz en el vacío es la misma para todos los observadores inerciales, independientemente del movimiento de la fuente.

{{< margen nota "Factor de Lorentz" >}}<span class="nw">\(\gamma = 1/\sqrt{1 - v^2/c^2} \geq 1\).</span> A velocidades cotidianas, \(\gamma \approx 1\) y se recupera la física de Newton.{{< /margen >}}

De ellos se deduce que el tiempo y el espacio no son absolutos: dependen del observador.

{{< formula >}}\Delta t = \gamma\,\Delta t_0 \qquad L = \frac{L_0}{\gamma} \qquad E = m\,c^2{{< /formula >}}

- **Dilatación del tiempo:** un reloj en movimiento marcha más despacio. \(\Delta t_0\) es el tiempo propio, medido por un reloj que está en reposo respecto al suceso.
- **Contracción de la longitud:** un objeto en movimiento es más corto en la dirección del movimiento. \(L_0\) es la longitud propia, medida en reposo.
- **Equivalencia masa-energía:** toda masa \(m\) tiene una energía en reposo <span class="nw">\(E_0 = mc^2\).</span> Es la base de la energía nuclear (tema 8).
- Ningún cuerpo con masa puede alcanzar la velocidad de la luz.

{{< figura src="reloj.svg" alt="Un reloj de luz: un pulso viaja entre dos espejos separados una distancia L. En reposo, sube y baja en vertical. Visto desde fuera, cuando el reloj se mueve con velocidad v, el pulso sigue un camino en diagonal, más largo." ancho="420" pie="Un «reloj de luz». Visto desde fuera, cuando el reloj se mueve, la luz recorre un camino más largo a la misma velocidad \(c\): el tic-tac dura más." >}}

{{< resuelto "7.1" "Los muones de los rayos cósmicos" >}}
Los muones se crean en la alta atmósfera y viven, en reposo, unos 2,2 µs. A <span class="nw">\(v = 0{,}995\,c\),</span> sin relatividad recorrerían solo unos 660 m. ¿Cómo llegan al suelo, a muchos kilómetros?
<!-- resolucion -->
\[
\begin{aligned}
\gamma &= \frac{1}{\sqrt{1 - 0{,}995^2}} = 10{,}0\\
\Delta t &= \gamma\,\Delta t_0 = 22\ \mathrm{\mu s}\\
d &= v\,\Delta t = 6{,}6\ \mathrm{km}
\end{aligned}
\]

Visto desde la Tierra, su tiempo de vida se dilata diez veces. Es una de las pruebas experimentales de la relatividad.
{{< /resuelto >}}

{{< ampliacion "La relatividad en el GPS" >}}
Los relojes de los satélites GPS se mueven a unos 14 000 km/h y están más lejos del centro de la Tierra. Por la relatividad especial atrasan unos 7 µs al día y por la relatividad general (el campo gravitatorio es más débil allí arriba) adelantan unos 45 µs. Sin corregir esos 38 µs diarios, el error de posición crecería unos 10 km cada día.
{{< /ampliacion >}}

## 7.3 La hipótesis de Planck y el fotón

{{< margen nota "Constante de Planck" >}}<span class="nw">\(h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}\).</span> Es tan pequeña que los cuantos no se notan en la vida cotidiana.{{< /margen >}}

En 1900 Planck consiguió explicar la radiación del cuerpo negro con una hipótesis audaz: la energía no se emite de forma continua, sino en paquetes o **cuantos**, cuya energía es proporcional a la frecuencia. En 1905 Einstein fue más allá: la propia luz está formada por esos cuantos, los **fotones**.

{{< margen error >}}Confundir intensidad y energía del fotón. Una luz más intensa tiene *más* fotones, pero cada uno tiene la misma energía si la frecuencia no cambia.{{< /margen >}}
{{< margen pau >}}Energía del fotón: P19.{{< /margen >}}

{{< formula >}}E = h\,f = \frac{h\,c}{\lambda}{{< /formula >}}

La energía de cada fotón depende solo de su frecuencia. La **intensidad** de la luz depende del número de fotones que llegan por segundo.

**El electronvoltio.** En física atómica se usa como unidad de energía: <span class="nw">\(1\ \mathrm{eV} = 1{,}6\cdot 10^{-19}\ \mathrm{J}\).</span> Por ejemplo, un fotón de luz verde de 500 nm tiene una energía <span class="nw">\(E = hc/\lambda\)</span> <span class="nw">\(= 6{,}63\cdot 10^{-34}\cdot 3\cdot 10^8/(5\cdot 10^{-7})\)</span> <span class="nw">\(= 3{,}98\cdot 10^{-19}\)</span> J, es decir, 2,49 eV.

## 7.4 El efecto fotoeléctrico

### Lo que se observa

{{< margen >}}Hertz lo descubrió en 1887 por casualidad, mientras producía ondas electromagnéticas: las chispas saltaban mejor si se iluminaban con luz ultravioleta.{{< /margen >}}

Al iluminar un metal con luz de frecuencia suficientemente alta, el metal emite electrones (*fotoelectrones*). Con una célula fotoeléctrica se mide la corriente que producen y su energía.

- Solo hay emisión si la frecuencia supera una **frecuencia umbral** <span class="nw">\(f_0\),</span> propia de cada metal. Por debajo, no hay emisión aunque la luz sea muy intensa.
- La emisión es **instantánea**, incluso con luz muy débil.
- La **energía cinética máxima** de los electrones depende de la frecuencia, no de la intensidad.
- El **número** de electrones emitidos (la corriente) es proporcional a la intensidad.

{{< margen pau >}}Fenomenología del efecto fotoeléctrico: P1, P3, P6 y P9.{{< /margen >}}

{{< figura src="celula.svg" alt="Célula fotoeléctrica: dos placas dentro de una ampolla, cátodo y ánodo, unidas por un circuito con un amperímetro. La luz llega al cátodo y los electrones arrancados viajan hacia el ánodo." ancho="360" pie="Célula fotoeléctrica. La luz arranca electrones del cátodo; con una tensión de frenado \(V_f\) se detienen hasta los más rápidos." >}}

**Por qué falla la física clásica.** Si la luz fuera solo una onda, su energía dependería de la intensidad: una luz intensa de cualquier color acabaría arrancando electrones, y una luz débil tardaría un tiempo en acumular la energía necesaria. No es lo que se observa.

### La explicación de Einstein

{{< margen error >}}Escribir que el electrón sale con toda la energía del fotón. Una parte, <span class="nw">\(W_0\),</span> se gasta en arrancarlo del metal.{{< /margen >}}
{{< margen pau >}}Cálculos con la ecuación de Einstein: P5, P12, P13, P17, P18 y P19.{{< /margen >}}

Cada fotón cede toda su energía a un solo electrón. Una parte, el **trabajo de extracción** <span class="nw">\(W_0\),</span> se emplea en arrancarlo del metal; el resto es la energía cinética con la que sale:

{{< formula >}}\begin{gathered}
h\,f = W_0 + E_{c,\max}\\
W_0 = h\,f_0 = \frac{h\,c}{\lambda_0} \qquad E_{c,\max} = e\,V_f
\end{gathered}{{< /formula >}}

El **potencial de frenado** \(V_f\) es la tensión que hay que aplicar para detener a los electrones más rápidos. La frecuencia umbral corresponde a una **longitud de onda umbral** máxima <span class="nw">\(\lambda_0\):</span> solo hay efecto si <span class="nw">\(\lambda < \lambda_0\).</span>

{{< clave >}}
Más **frecuencia** ⇒ fotones más energéticos ⇒ electrones más rápidos.

Más **intensidad** ⇒ más fotones ⇒ más electrones, con la misma energía.
{{< /clave >}}

{{< margen pau >}}Gráfica y obtención de <span class="nw">\(h\):</span> P10 y P18.{{< /margen >}}

**La gráfica \(E_{c,\max}\) frente a <span class="nw">\(f\).</span>** Es una recta de pendiente <span class="nw">\(h\),</span> la misma para todos los metales, que corta al eje de frecuencias en \(f_0\) y al de energías (prolongada) en <span class="nw">\(-W_0\).</span> Por eso, con dos medidas se pueden obtener \(h\) y <span class="nw">\(W_0\).</span>

{{< figura src="ec-f.svg" alt="Energía cinética máxima frente a la frecuencia para dos metales: dos rectas paralelas, de pendiente h, que cortan el eje de frecuencias en la frecuencia umbral de cada metal; prolongadas, cortan el eje de energías en menos el trabajo de extracción." ancho="390" pie="Energía cinética máxima frente a frecuencia para dos metales. Las rectas son paralelas (pendiente \(h\)) y cortan el eje en la frecuencia umbral de cada metal." >}}

{{< resuelto "7.3" "Efecto fotoeléctrico en el sodio" >}}
El trabajo de extracción del sodio es 2,3 eV. Se ilumina con luz de 400 nm. Calcula la frecuencia y la longitud de onda umbrales, la energía cinética máxima de los electrones y el potencial de frenado.
<!-- resolucion -->
Se puede trabajar en eV o en J, pero sin mezclar: <span class="nw">\(1\ \mathrm{eV} = 1{,}6\cdot 10^{-19}\ \mathrm{J}\).</span>

\[
\begin{aligned}
f_0 &= \frac{W_0}{h} = \frac{2{,}3\cdot 1{,}6\cdot 10^{-19}}{6{,}63\cdot 10^{-34}} = 5{,}55\cdot 10^{14}\ \mathrm{Hz}\\
\lambda_0 &= \frac{c}{f_0} = 540\ \mathrm{nm}
\end{aligned}
\]

Energía del fotón: <span class="nw">\(hc/\lambda = 3{,}11\)</span> eV. Entonces <span class="nw">\(E_{c,\max} = 3{,}11 - 2{,}3 = 0{,}81\ \mathrm{eV} = 1{,}29\cdot 10^{-19}\ \mathrm{J}\)</span> y <span class="nw">\(V_f = 0{,}81\)</span> V.
{{< /resuelto >}}

{{< ampliacion "Espectros atómicos y modelo de Bohr" >}}
Cada elemento emite y absorbe solo ciertas frecuencias: su espectro de líneas es como una huella dactilar. En 1913 Bohr lo explicó suponiendo que el electrón del átomo solo puede estar en ciertas órbitas, con energías fijas. Al saltar de una a otra emite o absorbe un fotón cuya energía es la diferencia entre los dos niveles: <span class="nw">\(hf = E_2 - E_1\).</span> Así funcionan también los láseres y los tubos fluorescentes.
{{< /ampliacion >}}

## 7.5 Dualidad onda-corpúsculo: De Broglie

{{< margen >}}De Broglie lo propuso en su tesis doctoral, en 1924. En 1927 Davisson y Germer observaron la difracción de electrones en un cristal de níquel.{{< /margen >}}

La luz se comporta como onda (interferencia, difracción) y como partícula (efecto fotoeléctrico). De Broglie propuso que lo mismo ocurre con la materia: toda partícula con momento lineal \(p = mv\) tiene asociada una onda de longitud

{{< margen error >}}Usar \(\lambda = c/f\) para un electrón. Esa relación es solo para la luz; para las partículas, <span class="nw">\(\lambda = h/(mv)\).</span>{{< /margen >}}
{{< margen pau >}}Enunciado e interpretación: P2, P4, P7, P8 y P20.{{< /margen >}}

{{< formula >}}\lambda = \frac{h}{p} = \frac{h}{m\,v}{{< /formula >}}

Esta es la **hipótesis de De Broglie**. La naturaleza ondulatoria solo se manifiesta cuando la longitud de onda es comparable al tamaño de los obstáculos: para un electrón <span class="nw">(\(\lambda \sim 10^{-10}\) m,</span> como la distancia entre átomos) se observa; para una pelota, no.

{{< margen pau >}}Cálculos con De Broglie: P11, P14, P15, P16 y P20.{{< /margen >}}

**En función de la energía cinética.** Como <span class="nw">\(E_c = p^2/(2m)\),</span> y si la partícula se acelera desde el reposo con una diferencia de potencial <span class="nw">\(\Delta V\),</span> <span class="nw">\(E_c = |q|\,\Delta V\):</span>

\[
\lambda = \frac{h}{\sqrt{2\,m\,E_c}} = \frac{h}{\sqrt{2\,m\,|q|\,\Delta V}}
\]

- Con la misma velocidad, la partícula de menor masa tiene mayor <span class="nw">\(\lambda\).</span>
- Con la misma energía cinética, \(\lambda\) es inversamente proporcional a <span class="nw">\(\sqrt{m}\).</span>
- Si \(\lambda\) se reduce a la mitad, \(p\) se duplica y \(E_c\) se multiplica por cuatro.

{{< resuelto "7.4" "Un electrón y una pelota" >}}
Calcula la longitud de onda de un electrón acelerado desde el reposo con 100 V y la de una pelota de 100 g a 20 m/s.
<!-- resolucion -->
\[
\begin{aligned}
\lambda_e &= \frac{h}{\sqrt{2\,m_e\,e\,\Delta V}}\\
&= \frac{6{,}63\cdot 10^{-34}}{\sqrt{2\cdot 9{,}1\cdot 10^{-31}\cdot 1{,}6\cdot 10^{-19}\cdot 100}}\\
&= 1{,}23\cdot 10^{-10}\ \mathrm{m}\\
\lambda_{\text{pelota}} &= \frac{h}{m\,v} = \frac{6{,}63\cdot 10^{-34}}{0{,}1\cdot 20} = 3{,}3\cdot 10^{-34}\ \mathrm{m}
\end{aligned}
\]

La del electrón es como el tamaño de un átomo y produce difracción en los cristales. La de la pelota es inobservable: la física clásica es una excelente aproximación para los objetos macroscópicos.
{{< /resuelto >}}

{{< ampliacion "El microscopio electrónico" >}}
El detalle más pequeño que se puede ver con un microscopio es del orden de la longitud de onda que se usa. Con luz visible, unos 200 nm. Los electrones acelerados con miles de voltios tienen longitudes de onda de centésimas de nanómetro, y por eso el microscopio electrónico puede ver virus, proteínas e incluso átomos.
{{< /ampliacion >}}

## 7.6 El principio de incertidumbre

{{< margen >}}No es un problema de los aparatos de medida: es una propiedad de la naturaleza.{{< /margen >}}

Heisenberg demostró en 1927 que no se pueden conocer a la vez, con precisión arbitraria, la posición y el momento lineal de una partícula:

{{< formula >}}\Delta x\,\Delta p \geq \frac{h}{4\pi} \qquad \Delta E\,\Delta t \geq \frac{h}{4\pi}{{< /formula >}}

Cuanto mejor se conoce la posición, peor se conoce la velocidad, y al revés. Por ejemplo, para un electrón localizado en un átomo <span class="nw">(\(\Delta x = 10^{-10}\) m),</span> <span class="nw">\(\Delta v \geq h/(4\pi\,m_e\,\Delta x) = 5{,}8\cdot 10^5\)</span> m/s, tan grande como la propia velocidad del electrón: no tiene sentido hablar de su trayectoria. Para una pelota de 100 g localizada con <span class="nw">\(\Delta x = 1\ \mathrm{\mu m}\),</span> <span class="nw">\(\Delta v \geq 5{,}3\cdot 10^{-28}\)</span> m/s, completamente despreciable.

**Determinismo y probabilidad.** En la física clásica, conocidas la posición y la velocidad de un cuerpo, su futuro está determinado. En la física cuántica eso no es posible: solo se puede calcular la **probabilidad** de encontrar una partícula en un lugar. El electrón no tiene una órbita definida, sino una nube de probabilidad, el *orbital*.

**Dominio de validez de la física clásica.** La física clásica no es falsa: es el límite de la relatividad cuando \(v \ll c\) y de la cuántica cuando \(h\) es despreciable frente a las magnitudes del problema, como ocurre con los objetos macroscópicos.

## 7.7 Cómo resolver un problema de física cuántica

{{< margen error >}}Olvidar pasar los eV a julios antes de usar \(h\) en J·s, o el voltaje a energía con <span class="nw">\(E = eV\).</span>{{< /margen >}}

**Efecto fotoeléctrico.**

- Energía del fotón: <span class="nw">\(E = hf = hc/\lambda\).</span> Hay efecto si \(E > W_0\) (o <span class="nw">\(f > f_0\),</span> o <span class="nw">\(\lambda < \lambda_0\)).</span>
- Balance: <span class="nw">\(hf = W_0 + E_{c,\max}\);</span> <span class="nw">\(E_{c,\max} = eV_f = \tfrac12 m v_{\max}^2\).</span>
- Con dos medidas (dos frecuencias y dos potenciales de frenado): resta las ecuaciones y despeja <span class="nw">\(h\);</span> después <span class="nw">\(W_0\).</span>
- Cuestiones: separa siempre «frecuencia» (energía de cada fotón) de «intensidad» (número de fotones).

**De Broglie.**

- <span class="nw">\(\lambda = h/(mv) = h/\sqrt{2mE_c}\).</span> Si se acelera desde el reposo: <span class="nw">\(E_c = |q|\,\Delta V\).</span>
- Para comparar partículas, escribe \(\lambda\) de cada una y divide; decide qué se mantiene igual <span class="nw">(\(v\),</span> \(p\) o <span class="nw">\(E_c\)).</span>
- Para frenar una carga: <span class="nw">\(|q|\,\Delta V = E_c\).</span> Las positivas se frenan yendo hacia potenciales mayores; las negativas, hacia menores.

## Así lo pregunta la PAU {.pau}

Cinco de los 20 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, <span class="nw">\(h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}\),</span> <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\),</span> \(e = 1{,}6\cdot 10^{-19}\) C y <span class="nw">\(m_e = 9{,}1\cdot 10^{-31}\)</span> kg. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Bloque D, apartado a1)" >}}
Se produce emisión de fotoelectrones en una superficie metálica cuando la frecuencia mínima de la radiación monocromática incidente corresponde a luz amarilla. Razone: *i)* ¿qué sucede si se irradia el metal con luz roja? *ii)* ¿Y si se aumenta la intensidad de la radiación monocromática amarilla?
<!-- solucion -->
*i)* La luz roja tiene menor frecuencia que la amarilla, que es la umbral: sus fotones no tienen energía suficiente y no hay emisión, por intensa que sea. *ii)* Llegan más fotones por segundo: se emiten más electrones, pero con la misma energía cinética máxima, que solo depende de la frecuencia.
{{< /pau >}}

{{< pau n="4" ref="Julio 2026 · Titular" apartado="Bloque D, apartado a2)" >}}
Discuta razonadamente si al reducir a la mitad la longitud de onda asociada de un electrón se duplica el valor de su energía cinética.
<!-- solucion -->
No. De <span class="nw">\(\lambda = h/p\)</span> y <span class="nw">\(E_c = p^2/(2m)\),</span> <span class="nw">\(E_c = h^2/(2m\lambda^2)\).</span> Si \(\lambda\) se reduce a la mitad, \(p\) se duplica y \(E_c\) se multiplica por cuatro.
{{< /pau >}}

{{< pau n="12" ref="Junio 2026 · Titular" apartado="Bloque D, apartado b1)" >}}
El cátodo de una célula fotoeléctrica de cobre se ilumina simultáneamente con dos radiaciones monocromáticas de frecuencias \(f_1 = 9{,}6\cdot 10^{14}\) Hz y <span class="nw">\(f_2 = 5{,}5\cdot 10^{15}\)</span> Hz. Si el trabajo de extracción del cobre es 4,7 eV: *i)* ¿cuál de las dos radiaciones produce efecto fotoeléctrico?; *ii)* calcule la velocidad máxima de los fotoelectrones emitidos por la radiación que produce dicho efecto. Razone sus respuestas.
<!-- solucion -->
*i)* <span class="nw">\(h f_1 = 6{,}36\cdot 10^{-19}\ \mathrm{J} = 3{,}98\)</span> eV, menos que 4,7 eV: no produce efecto. <span class="nw">\(h f_2 = 3{,}65\cdot 10^{-18}\ \mathrm{J} = 22{,}8\)</span> eV: solo la segunda produce efecto. *ii)* <span class="nw">\(E_{c,\max} = h f_2 - W_0\)</span> <span class="nw">\(= 3{,}65\cdot 10^{-18} - 7{,}52\cdot 10^{-19}\)</span> <span class="nw">\(= 2{,}89\cdot 10^{-18}\)</span> J, y <span class="nw">\(v = \sqrt{2E_c/m_e} = 2{,}52\cdot 10^{6}\)</span> m/s.
{{< /pau >}}

{{< pau n="15" ref="Junio 2025 · Titular" apartado="Bloque D, apartado b2)" datos="m_p = 1{,}7\cdot 10^{-27}\ \mathrm{kg}" >}}
Un protón y un electrón tienen la misma energía cinética de \(7{,}2\cdot 10^{-16}\) J. Calcule razonadamente: *i)* la longitud de onda de De Broglie de cada una de ellas; *ii)* la diferencia de potencial necesaria para detener cada una de ellas, justificando si el potencial debe aumentar o disminuir en cada caso.
<!-- solucion -->
*i)* <span class="nw">\(\lambda = h/\sqrt{2mE_c}\):</span> <span class="nw">\(\lambda_p = 4{,}24\cdot 10^{-13}\)</span> m y <span class="nw">\(\lambda_e = 1{,}83\cdot 10^{-11}\)</span> m. *ii)* <span class="nw">\(|q|\,\Delta V = E_c\):</span> <span class="nw">\(\Delta V = 7{,}2\cdot 10^{-16}/1{,}6\cdot 10^{-19} = 4500\)</span> V para las dos. El protón, positivo, se frena yendo hacia potenciales mayores; el electrón, hacia potenciales menores.
{{< /pau >}}

{{< pau n="18" ref="Julio 2024 · Titular" apartado="Bloque D, ejercicio D1 b)" >}}
Al iluminar un metal con luz de frecuencia \(2{,}5\cdot 10^{15}\) Hz se emiten electrones cuyo potencial de frenado es de 7,20 V. A continuación, se ilumina con otra luz de longitud de onda \(1{,}8\cdot 10^{-7}\) m y el potencial disminuye a 3,75 V. Determine razonadamente: *i)* el valor de la constante de Planck; *ii)* el trabajo de extracción del metal.
<!-- solucion -->
La segunda luz tiene <span class="nw">\(f_2 = c/\lambda = 1{,}67\cdot 10^{15}\)</span> Hz. *i)* Restando <span class="nw">\(hf_1 = W_0 + eV_1\)</span> y <span class="nw">\(hf_2 = W_0 + eV_2\):</span> <span class="nw">\(h = e\,(V_1 - V_2)/(f_1 - f_2) = 6{,}62\cdot 10^{-34}\)</span> J·s. *ii)* <span class="nw">\(W_0 = hf_1 - eV_1 = 5{,}04\cdot 10^{-19}\)</span> J.
{{< /pau >}}

Los 20 ejercicios de la PAU, 15 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Relatividad especial**

\(c\) igual para todos los observadores

\(\gamma = 1/\sqrt{1 - v^2/c^2}\)

\(\Delta t = \gamma\,\Delta t_0\)&emsp;\(L = L_0/\gamma\)&emsp;\(E = mc^2\)

**Fotón**

\(E = hf = hc/\lambda\)&emsp;\(h = 6{,}63\cdot 10^{-34}\ \mathrm{J\,s}\)

\(1\ \mathrm{eV} = 1{,}6\cdot 10^{-19}\ \mathrm{J}\)

Intensidad: número de fotones

**Efecto fotoeléctrico**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Ecuación de Einstein</p><p>\(hf = W_0 + E_{c,\max}\)</p><p>\(W_0 = hf_0 = hc/\lambda_0\)&emsp;\(E_{c,\max} = eV_f\)</p></div>

Solo si \(f > f_0\) <span class="nw">(\(\lambda < \lambda_0\))</span>

Más <span class="nw">\(f\):</span> electrones más rápidos; más intensidad: más electrones

\(E_{c,\max}\) frente a <span class="nw">\(f\):</span> recta de pendiente \(h\)
<!-- columna -->
**De Broglie**

\(\lambda = \dfrac{h}{mv} = \dfrac{h}{\sqrt{2mE_c}} = \dfrac{h}{\sqrt{2m|q|\Delta V}}\)

Igual <span class="nw">\(v\):</span> más masa, menor \(\lambda\)

Igual <span class="nw">\(E_c\):</span> \(\lambda \propto 1/\sqrt m\)

<span class="nw">\(\lambda/2 \Rightarrow E_c \times 4\)</span>

**Incertidumbre**

\(\Delta x\,\Delta p \geq h/4\pi\)

La cuántica es probabilística; la clásica, determinista

**Validez de la física clásica**

Si \(v \ll c\) y si \(\lambda\) y \(h\) son despreciables (objetos macroscópicos)
{{< /resumen >}}
