---
title: "Tema 3: Campo magnético"
description: "Tema 3 de Física de 2º de Bachillerato: imanes y corrientes, ley de Lorentz, cargas que describen circunferencias, selector de velocidades, campo de corrientes rectilíneas, fuerzas sobre y entre corrientes, comparación con el campo eléctrico y cómo lo pregunta la PAU de Andalucía."
summary: "Ley de Lorentz, cargas en campos magnéticos, campo de corrientes y fuerzas entre corrientes, con ejercicios de la PAU."
date: 2026-11-29
weight: 30
tema: 3
materia: ["fisica"]
pdf: "apuntes-campo-magnetico.pdf"
paginas: 17
tags: ["ley de Lorentz", "campo magnético", "selector de velocidades", "corrientes", "fuerza entre corrientes"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "¿Por qué un protón, un electrón y un neutrón que entran igual en un imán salen por caminos tan distintos?"
  texto: "Imanes y corrientes eléctricas son dos caras de lo mismo: el campo magnético lo crean las cargas en movimiento y solo actúa sobre cargas en movimiento. Con él se curvan las trayectorias de las partículas y se atraen o se repelen los cables."
  figura: "apertura.svg"
  figura_alt: "Tres partículas entran con la misma velocidad en una zona con campo magnético hacia dentro del papel: el protón describe media circunferencia grande hacia arriba, el electrón una pequeña hacia abajo y el neutrón sigue en línea recta."
  figura_pie: "Tres partículas con la misma velocidad entran en un campo magnético uniforme dirigido hacia dentro del papel."
  cita:
    texto: "Experimenté un asombro de este tipo siendo un niño de cuatro o cinco años, cuando mi padre me enseñó una brújula."
    autor: "Albert Einstein"
    obra: "Notas autobiográficas, 1949"
  pau:
    n: 48
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020. Las cargas que describen circunferencias y el campo de dos hilos son los más repetidos."
---

{{< katex >}}

## 3.1 Imanes y corrientes

{{< margen >}}*Magnetismo* viene de Magnesia, la región de Asia Menor donde abundaba la magnetita.{{< /margen >}}

La magnetita, un mineral de hierro, atrae trocitos de hierro: eso ya lo sabían los griegos. En la Edad Media se usaba la brújula para navegar y en 1600 Gilbert explicó por qué funciona: la Tierra se comporta como un gran imán. Durante siglos, electricidad y magnetismo parecieron fenómenos independientes, hasta que en 1820 Oersted observó que una corriente eléctrica desvía la aguja de una brújula.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 600 a. C., Tales, la magnetita atrae el hierro; 1088, Shen Kuo describe la brújula; 1600, Gilbert, la Tierra es un gran imán; 1820, Oersted, una corriente desvía la brújula; 1820, Ampère, fuerzas entre corrientes; 1895, Lorentz, fuerza sobre una carga que se mueve; 1897, Thomson mide e/m con campos E y B." pie="Del imán natural a la medida de la carga del electrón con campos eléctricos y magnéticos." >}}

### Polos e imanes

{{< margen nota "Unidad de campo" >}}El campo magnético \(\vec B\) se mide en teslas (T). El campo terrestre es de unos \(5\cdot 10^{-5}\) T; un imán de nevera, unos \(10^{-2}\) T.{{< /margen >}}

- Todo imán tiene dos polos, norte y sur. Polos iguales se repelen y polos distintos se atraen.
- Los polos no se pueden separar: si se parte un imán, cada trozo es un imán completo, con su norte y su sur.
- Las líneas del campo magnético salen del polo norte y entran por el sur; por dentro del imán continúan del sur al norte. Son **líneas cerradas**: no hay «cargas magnéticas» de las que salgan o a las que lleguen.

### Las corrientes crean campos magnéticos

{{< margen >}}Ampère propuso que el magnetismo de los imanes se debe a pequeñísimas corrientes dentro de la materia. Hoy sabemos que son los electrones de los átomos.{{< /margen >}}

Tras el experimento de Oersted, Ampère comprobó que dos corrientes se atraen o se repelen igual que dos imanes. La conclusión es la idea central del tema:

{{< clave >}}
El campo magnético lo crean las **cargas en movimiento** (las corrientes) y solo actúa sobre **cargas en movimiento**. Un imán se comporta como un conjunto de corrientes.
{{< /clave >}}

{{< margen pau >}}Las cuestiones sobre el origen del campo piden justamente esta idea y el paralelismo entre imanes y corrientes.{{< /margen >}}

{{< figura src="imanes.svg" alt="A la izquierda, un imán de barra con sus líneas de campo, que salen del polo norte y entran por el sur; a la derecha, una corriente que sale del papel rodeada de líneas de campo circulares." ancho="460" pie="Las líneas del campo magnético son cerradas, tanto las de un imán como las de una corriente rectilínea." >}}

## 3.2 Fuerza sobre una carga: la ley de Lorentz

Sobre una carga \(q\) que se mueve con velocidad \(\vec v\) en un campo magnético \(\vec B\) actúa la fuerza

{{< formula >}}\vec F = q\,\vec v\times\vec B \qquad F = |q|\,v\,B\,\sin\theta{{< /formula >}}

{{< margen nota "El tesla" >}}De <span class="nw">\(F = qvB\):</span> 1 T = 1 N·s·C⁻¹·m⁻¹ = 1 N·A⁻¹·m⁻¹.{{< /margen >}}
{{< margen pau >}}Enunciar la ley de Lorentz y aplicarla: P1, P4, P10, P11 y P13.{{< /margen >}}

donde \(\theta\) es el ángulo entre \(\vec v\) y <span class="nw">\(\vec B\).</span> Esta expresión es la **ley de Lorentz**; si además hay un campo eléctrico, la fuerza total es <span class="nw">\(\vec F = q\,(\vec E + \vec v\times\vec B)\).</span>

{{< figura src="lorentz.svg" alt="Una carga positiva con velocidad v y un campo B que forman un ángulo theta en un plano; la fuerza F es perpendicular a ese plano." ancho="330" pie="La fuerza magnética es perpendicular a la velocidad y al campo." >}}

{{< margen error >}}Aplicar la regla de la mano derecha a un electrón y olvidar cambiar el sentido: para \(q < 0\), \(\vec F\) es opuesta a \(\vec v\times\vec B\).{{< /margen >}}

**Características de la fuerza magnética.**

- Es **perpendicular** a \(\vec v\) y a <span class="nw">\(\vec B\).</span> Su sentido es el de \(\vec v\times\vec B\) (regla de la mano derecha) si <span class="nw">\(q > 0\),</span> y el contrario si \(q < 0\).
- Es **nula** si la carga está en reposo o se mueve paralela al campo (\(\theta = 0\) o 180°), y máxima si se mueve perpendicular a él.
- Como es perpendicular a la velocidad, **no hace trabajo**: cambia la dirección de la velocidad, pero no su módulo. La energía cinética de la carga no varía.

**Productos vectoriales que hay que saber.** Con los vectores unitarios: \(\vec i\times\vec j = \vec k\), \(\vec j\times\vec k = \vec i\), \(\vec k\times\vec i = \vec j\), y al cambiar el orden cambia el signo (\(\vec j\times\vec i = -\vec k\)). El producto de un vector por sí mismo es cero.

{{< resuelto "3.1" "Fuerza de Lorentz sobre un protón y un electrón" >}}
Un protón se mueve con \(\vec v = 2\cdot 10^5\,\vec i\) m/s en un campo \(\vec B = 0{,}5\,\vec j\) T. Calcula la fuerza magnética. ¿Y si fuera un electrón?
<!-- resolucion -->
\[
\begin{aligned}
\vec F &= q\,\vec v\times\vec B = 1{,}6\cdot 10^{-19}\cdot 2\cdot 10^5\cdot 0{,}5\;(\vec i\times\vec j)\\
&= 1{,}6\cdot 10^{-14}\,\vec k\ \ \mathrm{N}
\end{aligned}
\]

Sobre un electrón la fuerza tiene el mismo módulo y sentido contrario: \(\vec F = -1{,}6\cdot 10^{-14}\,\vec k\) N. Cuando <span class="nw">\(\vec v \perp \vec B\),</span> basta con \(F = |q|vB\) para el módulo y la regla de la mano derecha para el sentido.
{{< /resuelto >}}

## 3.3 Cargas que se mueven en un campo magnético

### Velocidad perpendicular al campo: movimiento circular

{{< margen >}}Si \(\vec v \parallel \vec B\) no hay fuerza y la carga sigue en línea recta con velocidad constante.{{< /margen >}}

Si una carga entra perpendicular a un campo uniforme, la fuerza magnética es constante en módulo y siempre perpendicular a la velocidad: actúa como fuerza centrípeta y la carga describe una **circunferencia** con velocidad de módulo constante:

{{< margen error >}}Decir que la fuerza magnética acelera la partícula «porque cambia su energía». Sí hay aceleración (centrípeta), pero la energía cinética no cambia.{{< /margen >}}
{{< margen pau >}}Radio, periodo y comparación entre partículas: P1, P2, P3, P6, P14, P16, P20 y P21.{{< /margen >}}

\[
|q|\,v\,B = m\,\frac{v^2}{R}
\]

{{< formula >}}R = \frac{m\,v}{|q|\,B} \qquad T = \frac{2\pi R}{v} = \frac{2\pi m}{|q|\,B}{{< /formula >}}

El periodo no depende de la velocidad: las partículas más rápidas describen circunferencias mayores, pero tardan lo mismo en dar una vuelta.

{{< figura src="circular.svg" alt="Campo magnético hacia dentro del papel, representado con aspas. Una carga positiva recorre una circunferencia en sentido antihorario; en dos puntos se dibujan su velocidad, tangente, y la fuerza, hacia el centro." ancho="300" pie="Una carga positiva en un campo hacia dentro gira en sentido antihorario. La fuerza apunta siempre al centro." >}}

**Sentido de giro.** Se averigua con la ley de Lorentz en un punto: la fuerza apunta hacia el centro. Una carga positiva y una negativa giran en sentidos contrarios. En la figura de la apertura, el protón y el electrón se curvan en sentidos opuestos y el electrón, con mucha menos masa, describe una circunferencia mucho menor; el neutrón no se desvía.

{{< margen pau >}}Trayectoria según la orientación de \(\vec v\) y <span class="nw">\(\vec B\):</span> P8 y P9.{{< /margen >}}

**Velocidad oblicua.** Si \(\vec v\) forma un ángulo con <span class="nw">\(\vec B\),</span> la componente paralela al campo no cambia y la perpendicular gira: la trayectoria es una *hélice*.

{{< margen pau >}}Aceleración previa con una diferencia de potencial: P14, P16 y P20.{{< /margen >}}

{{< resuelto "3.2" "Un protón acelerado que entra en un campo" >}}
Un protón parte del reposo, se acelera con una diferencia de potencial de 2000 V y entra perpendicular a un campo de 0,4 T. Calcula el radio y el periodo de su trayectoria. <span class="nw">\(m_p = 1{,}67\cdot 10^{-27}\ \mathrm{kg}\).</span>
<!-- resolucion -->
Primero, conservación de la energía en el campo eléctrico (tema 2); después, la fuerza magnética como fuerza centrípeta. La energía que gana en el campo eléctrico se convierte en energía cinética:

\[
\begin{aligned}
e\,\Delta V &= \tfrac12\,m_p\,v^2\\
v &= \sqrt{\frac{2\cdot 1{,}6\cdot 10^{-19}\cdot 2000}{1{,}67\cdot 10^{-27}}} = 6{,}19\cdot 10^{5}\ \mathrm{m/s}
\end{aligned}
\]

\[
\begin{aligned}
R &= \frac{m_p\,v}{e\,B} = \frac{1{,}67\cdot 10^{-27}\cdot 6{,}19\cdot 10^5}{1{,}6\cdot 10^{-19}\cdot 0{,}4}\\
&= 1{,}62\cdot 10^{-2}\ \mathrm{m}\\
T &= \frac{2\pi\,m_p}{e\,B} = 1{,}64\cdot 10^{-7}\ \mathrm{s}
\end{aligned}
\]
{{< /resuelto >}}

### Campos eléctrico y magnético cruzados: selector de velocidades

Si en una región hay a la vez un campo eléctrico y uno magnético, perpendiculares entre sí y a la velocidad, las dos fuerzas pueden anularse. Entonces la partícula sigue en línea recta:

{{< formula >}}|q|\,E = |q|\,v\,B \;\Longrightarrow\; v = \frac{E}{B}{{< /formula >}}

{{< margen >}}El resultado no depende de la carga ni de la masa: el selector deja pasar sin desviarse cualquier partícula con <span class="nw">\(v = E/B\).</span> Con \(E = 3\cdot 10^4\) N/C y \(B = 0{,}1\) T, pasan las de \(3\cdot 10^5\) m/s.{{< /margen >}}
{{< margen pau >}}Selector de velocidades: P5, P18, P19 y P20.{{< /margen >}}

Las partículas más rápidas sufren una fuerza magnética mayor y se desvían en su sentido; las más lentas, en el sentido de la fuerza eléctrica. Así se seleccionan partículas de una velocidad determinada.

{{< figura src="selector.svg" alt="Una carga positiva entre dos placas, la de arriba positiva y la de abajo negativa, con un campo magnético hacia dentro del papel. La fuerza eléctrica apunta hacia abajo y la magnética hacia arriba, con el mismo módulo." ancho="400" pie="Selector de velocidades: la fuerza eléctrica y la magnética son iguales y opuestas." >}}

{{< ampliacion "El espectrómetro de masas y el ciclotrón" >}}
Tras un selector, todos los iones tienen la misma velocidad. Si entran después en un campo magnético, el radio \(R = mv/(qB)\) depende solo de <span class="nw">\(m/q\):</span> los isótopos de un elemento caen en puntos distintos y se pueden separar. Es el *espectrómetro de masas*. En el *ciclotrón*, las partículas giran en un campo magnético y reciben un pequeño empujón eléctrico en cada media vuelta. Como el periodo no depende de la velocidad, los empujones se pueden dar a ritmo fijo mientras el radio crece.
{{< /ampliacion >}}

## 3.4 Campo magnético creado por corrientes

### Corriente rectilínea indefinida

{{< margen nota "Permeabilidad del vacío" >}}<span class="nw">\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\).</span>{{< /margen >}}

Las medidas muestran que el campo de un hilo recto y muy largo es proporcional a la intensidad e inversamente proporcional a la distancia al hilo:

{{< formula >}}B = \frac{\mu_0\,I}{2\pi\,d}{{< /formula >}}

{{< margen >}}A 5 cm de un hilo por el que circulan 10 A, \(B = 4\cdot 10^{-5}\) T: del orden del campo terrestre. Por eso Oersted vio moverse la brújula.{{< /margen >}}
{{< margen error >}}Dibujar \(\vec B\) hacia el hilo o alejándose de él, como si fuera un campo eléctrico. El campo de un hilo es siempre tangente a una circunferencia centrada en el hilo.{{< /margen >}}

Las líneas de campo son circunferencias centradas en el hilo, en planos perpendiculares a él. El sentido lo da la **regla de la mano derecha**: con el pulgar en el sentido de la corriente, los dedos se cierran en el sentido de <span class="nw">\(\vec B\).</span> Visto desde arriba, una corriente que sale del papel <span class="nw">(\(\odot\))</span> crea un campo antihorario y una que entra <span class="nw">(\(\otimes\)),</span> un campo horario.

{{< figura src="hilo.svg" alt="Dos hilos vistos de frente con sus líneas de campo circulares: el de la izquierda, con la corriente saliendo del papel, crea un campo antihorario; el de la derecha, con la corriente entrando, un campo horario. En un punto P a una distancia d se dibuja el vector campo, tangente a la circunferencia." ancho="380" pie="Campo de una corriente rectilínea en un punto P a una distancia \(d\) del hilo." >}}

### Dos corrientes paralelas

{{< margen nota "El esquema puntúa" >}}Dibuja los hilos de frente <span class="nw">(\(\odot\)</span> o <span class="nw">\(\otimes\))</span> y en cada punto el vector campo de cada uno, tangente a su circunferencia.{{< /margen >}}
{{< margen pau >}}Campo de dos hilos: P11, P12, P13, P15 y P18. Campo nulo: P7 y P15.{{< /margen >}}

El campo total es la suma vectorial de los campos de cada hilo. En la recta que une dos hilos paralelos, los dos campos tienen la misma dirección:

- **Corrientes del mismo sentido:** entre los hilos los campos son opuestos. Se anulan en un punto entre ellos, más cerca del hilo de menor intensidad.
- **Corrientes de sentidos opuestos:** entre los hilos los campos se suman. Solo se anulan fuera, del lado del hilo de menor intensidad (si las intensidades son distintas).

{{< figura src="dos-hilos.svg" alt="Izquierda: dos corrientes que salen del papel; en el punto medio sus campos son opuestos. Derecha: una corriente sale y otra entra; en el punto medio sus campos apuntan en el mismo sentido." ancho="430" pie="Ejemplo 3.5. Campo en el punto medio de dos corrientes paralelas." >}}

{{< resuelto "3.5" "Campo de dos hilos y punto de campo nulo" >}}
Dos hilos paralelos al eje Z pasan por \(x = 0\) y \(x = 0{,}1\) m y llevan corrientes de 4 A y 6 A, las dos en el sentido <span class="nw">\(+\vec k\).</span> Calcula el campo en el punto medio y el punto del eje X en el que se anula.
<!-- resolucion -->
En el punto medio, a 0,05 m de cada hilo:

\[
\begin{aligned}
B_1 &= \frac{4\pi\cdot 10^{-7}\cdot 4}{2\pi\cdot 0{,}05} = 1{,}6\cdot 10^{-5}\ \mathrm{T}\\
B_2 &= \frac{4\pi\cdot 10^{-7}\cdot 6}{2\pi\cdot 0{,}05} = 2{,}4\cdot 10^{-5}\ \mathrm{T}
\end{aligned}
\]

Las dos corrientes salen del papel. El punto medio está a la derecha del hilo 1 (campo hacia arriba) y a la izquierda del hilo 2 (campo hacia abajo): \(\vec B_1\) apunta en \(+\vec j\) y \(\vec B_2\) en <span class="nw">\(-\vec j\),</span> así que \(\vec B = -8\cdot 10^{-6}\,\vec j\) T. El campo se anula entre los hilos, a una distancia \(x\) del primero:

\[
\begin{aligned}
\frac{\mu_0\cdot 4}{2\pi\,x} &= \frac{\mu_0\cdot 6}{2\pi\,(0{,}1 - x)}\\
4\,(0{,}1 - x) &= 6\,x \;\Longrightarrow\; x = 0{,}04\ \mathrm{m}
\end{aligned}
\]
{{< /resuelto >}}

### Espiras y solenoides

{{< margen >}}Las orientaciones de la PAU no exigen las expresiones del campo de una espira ni de un solenoide.{{< /margen >}}

Una espira (un hilo cerrado en forma de circunferencia) crea un campo como el de un imán pequeño: tiene una cara norte y una cara sur. Un **solenoide** o bobina es un hilo enrollado en muchas espiras; dentro, el campo es casi uniforme y paralelo al eje, y fuera se parece al de un imán de barra. Con un núcleo de hierro se obtiene un *electroimán*.

{{< figura src="solenoide.svg" alt="Corte de un solenoide: arriba las corrientes salen del papel y abajo entran; dentro, las líneas de campo son rectas y paralelas, y fuera se cierran como las de un imán de barra, con el norte a la derecha." ancho="340" pie="En un solenoide las líneas de campo son como las de un imán de barra." >}}

{{< ampliacion "Campo de una espira y de un solenoide" >}}
En el centro de una espira de radio <span class="nw">\(R\),</span> <span class="nw">\(B = \mu_0 I/(2R)\).</span> Dentro de un solenoide de \(N\) espiras y longitud <span class="nw">\(L\),</span> <span class="nw">\(B = \mu_0 N I/L\).</span> Ambas expresiones se obtienen con la ley de Biot y Savart o con el teorema de Ampère, que relaciona la circulación del campo magnético a lo largo de una línea cerrada con la corriente que la atraviesa.
{{< /ampliacion >}}

## 3.5 Fuerzas sobre corrientes y entre corrientes

### Fuerza sobre un hilo en un campo magnético

Una corriente son cargas en movimiento, así que un hilo recto de longitud \(L\) por el que circula una intensidad \(I\) en un campo uniforme sufre una fuerza

{{< margen >}}Es la base del motor eléctrico: una espira con corriente en un campo magnético sufre un par de fuerzas que la hace girar.{{< /margen >}}
{{< margen pau >}}Hilo en equilibrio entre la fuerza magnética y el peso: P22.{{< /margen >}}

{{< formula >}}\vec F = I\,\vec L\times\vec B \qquad F = I\,L\,B\,\sin\theta{{< /formula >}}

donde \(\vec L\) tiene la dirección y el sentido de la corriente. Como en la ley de Lorentz, la fuerza es perpendicular al hilo y al campo, y es nula si el hilo es paralelo al campo. Por ejemplo, un hilo de 50 cm con 3 A, perpendicular a un campo de 0,2 T, sufre una fuerza de 0,3 N.

{{< figura src="fuerza-hilo.svg" alt="Un hilo horizontal con corriente hacia la derecha en un campo magnético hacia dentro del papel; la fuerza sobre el hilo apunta hacia arriba." ancho="380" pie="Un hilo con corriente hacia la derecha en un campo hacia dentro sufre una fuerza hacia arriba." >}}

### Fuerza entre dos corrientes paralelas

Cada hilo está en el campo del otro y sufre una fuerza. Para dos hilos paralelos separados una distancia <span class="nw">\(d\),</span> la fuerza por unidad de longitud es

{{< margen error >}}Pensar que corrientes del mismo sentido se repelen, por analogía con las cargas del mismo signo. Es al revés.{{< /margen >}}
{{< margen pau >}}Fuerza entre corrientes: P12 y P17.{{< /margen >}}

{{< formula >}}\frac{F}{L} = \frac{\mu_0\,I_1\,I_2}{2\pi\,d}{{< /formula >}}

Las **corrientes del mismo sentido se atraen** y las de sentidos opuestos se repelen. Las dos fuerzas son iguales y opuestas (tercera ley de Newton), aunque las intensidades sean distintas.

{{< figura src="fuerza-corrientes.svg" alt="Izquierda: dos hilos con corrientes del mismo sentido se atraen. Derecha: dos hilos con corrientes de sentidos opuestos se repelen." ancho="380" pie="Fuerza entre dos corrientes paralelas." >}}

**Definición del amperio.** Hasta 2019, el amperio se definía con esta fuerza: es la corriente que, circulando por dos hilos paralelos separados 1 m, produce entre ellos una fuerza de \(2\cdot 10^{-7}\) N por metro de longitud.

{{< resuelto "3.7" "Fuerza entre dos hilos" >}}
Dos hilos paralelos separados 10 cm llevan corrientes de 10 A y 20 A en el mismo sentido. Calcula la fuerza por unidad de longitud.
<!-- resolucion -->
\[
\frac{F}{L} = \frac{4\pi\cdot 10^{-7}\cdot 10\cdot 20}{2\pi\cdot 0{,}1} = 4\cdot 10^{-4}\ \mathrm{N/m}
\]

Es atractiva, porque las corrientes tienen el mismo sentido.
{{< /resuelto >}}

{{< ampliacion "Las auroras polares" >}}
Las partículas cargadas del viento solar que llegan a la Tierra con velocidad oblicua al campo magnético terrestre describen hélices alrededor de las líneas de campo. Estas las guían hacia los polos, donde chocan con los átomos de la alta atmósfera y los hacen emitir luz: son las auroras boreales y australes.
{{< /ampliacion >}}

## 3.6 Campo magnético y campo eléctrico

{{< margen >}}Las líneas de \(\vec B\) son cerradas; las de \(\vec E\) empiezan y terminan en cargas.{{< /margen >}}

**Un campo no conservativo.** La fuerza magnética no hace trabajo y depende de la velocidad, no solo de la posición. Por eso al campo magnético no se le puede asociar una energía potencial, y tampoco un potencial: **no es conservativo**.

**Un solo campo electromagnético.** Que una fuerza sea eléctrica o magnética depende del observador. Para un observador que se mueve junto a una carga, esta está en reposo y no sufre fuerza magnética; lo que otro observador interpreta como fuerza magnética, este lo ve como fuerza eléctrica. Electricidad y magnetismo son dos aspectos de una misma interacción, la **electromagnética**.

|  | Eléctrico | Magnético |
| :--- | :--- | :--- |
| **Lo crean** | Cargas (en reposo o en movimiento) | Cargas en movimiento (corrientes, imanes) |
| **Actúa sobre** | Cualquier carga | Solo cargas en movimiento |
| **Fuerza** | <span class="nw">\(\vec F = q\,\vec E\),</span> en la dirección del campo | <span class="nw">\(\vec F = q\,\vec v\times\vec B\),</span> perpendicular al campo |
| **Trabajo** | Puede hacer trabajo | No hace trabajo |
| **Líneas de campo** | Abiertas: salen de \(+\) y entran en \(-\) | Cerradas |
| **Fuentes** | Cargas aisladas | No hay polos aislados |
| **Carácter** | Conservativo: \(E_p\) y \(V\) | No conservativo |

## 3.7 Cómo resolver un problema de campo magnético

{{< margen error >}}Escribir \(\vec v\times\vec B\) en el orden contrario. El orden importa: <span class="nw">\(\vec B\times\vec v = -\,\vec v\times\vec B\).</span>{{< /margen >}}

**Cargas en campos.**

- Esquema con ejes, \(\vec v\) y <span class="nw">\(\vec B\).</span> La fuerza con <span class="nw">\(\vec F = q\,\vec v\times\vec B\),</span> con el signo de la carga.
- Si <span class="nw">\(\vec v \perp \vec B\):</span> circunferencia con \(R = mv/(|q|B)\) y <span class="nw">\(T = 2\pi m/(|q|B)\).</span> El centro está hacia donde apunta la fuerza.
- Si antes se acelera: <span class="nw">\(|q|\,\Delta V = \tfrac12 m v^2\).</span>
- Para que no se desvíe: la fuerza eléctrica debe ser opuesta a la magnética, <span class="nw">\(v = E/B\).</span> Halla primero \(\vec F_m\) y luego <span class="nw">\(\vec E = -\vec F_m/q\).</span>
- Para comparar dos partículas, escribe \(R\) o \(T\) de cada una y divide.

**Corrientes rectilíneas.**

- Dibuja los hilos de frente. Cada campo, tangente a su circunferencia y con el sentido de la mano derecha; módulo <span class="nw">\(\mu_0 I/(2\pi d)\).</span>
- Suma vectorial por componentes. Para el campo nulo, busca la zona en la que los dos campos son opuestos e iguala módulos.
- Fuerza sobre una carga en el campo del hilo: Lorentz. Fuerza entre hilos: <span class="nw">\(F/L = \mu_0 I_1 I_2/(2\pi d)\);</span> atractiva si las corrientes tienen el mismo sentido.

## Así lo pregunta la PAU {.pau}

Cinco de los 22 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, <span class="nw">\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\),</span> \(e = 1{,}6\cdot 10^{-19}\) C, \(m_p = 1{,}7\cdot 10^{-27}\) kg y \(m_e = 9{,}1\cdot 10^{-31}\) kg. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Suplente 2" apartado="Bloque B, apartado a2)" >}}
Un electrón y un protón entran con la misma velocidad en una región con un campo magnético constante y uniforme en dirección perpendicular a dicha velocidad. *i)* Explique razonadamente, apoyándose en un esquema, sobre cuál de las partículas actúa una fuerza mayor. *ii)* Explique cuál de ellas describirá una trayectoria con mayor radio.
<!-- solucion -->
*i)* Sobre las dos actúa una fuerza del mismo módulo, <span class="nw">\(F = e\,v\,B\),</span> porque tienen la misma carga en valor absoluto; los sentidos son opuestos. *ii)* Como <span class="nw">\(R = m\,v/(e\,B)\),</span> el protón, con mucha más masa, describe la circunferencia de mayor radio (unas 1800 veces mayor).
{{< /pau >}}

{{< pau n="7" ref="Junio 2023 · Titular" apartado="Bloque B, ejercicio B2 a)" >}}
Por dos hilos conductores rectilíneos paralelos, separados una cierta distancia, circulan corrientes de igual intensidad. Explique razonadamente, apoyándose en un esquema, si puede ser cero el campo magnético en algún punto entre los dos hilos, suponiendo que las corrientes circulan en sentidos: *i)* iguales; *ii)* opuestos.
<!-- solucion -->
*i)* Sí: entre los hilos los dos campos son opuestos y, como las intensidades son iguales, tienen el mismo módulo en el punto medio, donde el campo se anula. *ii)* No: entre los hilos los dos campos tienen el mismo sentido y se suman.
{{< /pau >}}

{{< pau n="11" ref="Junio 2026 · Suplente 2" apartado="Bloque B, apartado b2)" >}}
Dos hilos conductores rectilíneos, muy largos y paralelos al eje OZ, pasan por el origen de coordenadas A(0, 0) cm y por el punto B(20, 0) cm. Por ambos hilos circulan corrientes de intensidades \(I_1 = 10\) A e \(I_2 = 5\) A, respectivamente, dirigidas hacia la parte positiva del eje OZ. Un electrón se encuentra en el punto P(5, 0) cm. Calcule, ayudándose de un esquema: *i)* el vector campo magnético total en el punto P; *ii)* el vector fuerza magnética que actúa sobre un electrón en el instante en que penetra en el punto P con una velocidad \(v = 10^{5}\) m·s⁻¹ de la misma dirección y sentido que las intensidades.
<!-- solucion -->
*i)* P está a 5 cm del hilo 1, a su derecha <span class="nw">(\(B_1 = 4\cdot 10^{-5}\)</span> T, en <span class="nw">\(+\vec j\)),</span> y a 15 cm del hilo 2, a su izquierda <span class="nw">(\(B_2 = 6{,}67\cdot 10^{-6}\)</span> T, en <span class="nw">\(-\vec j\)):</span> \(\vec B = 3{,}33\cdot 10^{-5}\,\vec j\) T. *ii)* \(\vec F = q\,\vec v\times\vec B\) con \(q = -e\) y <span class="nw">\(\vec k\times\vec j = -\vec i\):</span> \(\vec F = 5{,}33\cdot 10^{-19}\,\vec i\) N.
{{< /pau >}}

{{< pau n="20" ref="Julio 2022 · Reserva" apartado="Bloque B, ejercicio B1 b)" >}}
Un protón que parte del reposo es acelerado, en sentido positivo del eje OX, mediante una diferencia de potencial de 850 V antes de entrar en un campo magnético uniforme, perpendicular a la velocidad, donde describe una trayectoria circular en sentido antihorario en el plano XY de 0,02 m de radio. Apoyándose en esquemas, calcule: *i)* el módulo del campo magnético y *ii)* el campo eléctrico (vector) que debería aplicarse para que la trayectoria del protón sea rectilínea.
<!-- solucion -->
Tras la aceleración, \(v = \sqrt{2\,e\,\Delta V/m_p} = 4\cdot 10^{5}\) m/s. *i)* \(B = m_p\,v/(e\,R) = 0{,}21\) T; para girar en sentido antihorario partiendo hacia <span class="nw">\(+\vec i\),</span> la fuerza inicial apunta a <span class="nw">\(+\vec j\),</span> y eso exige \(\vec B\) en <span class="nw">\(-\vec k\).</span> *ii)* La fuerza eléctrica debe anular a la magnética: \(\vec E = -8{,}5\cdot 10^{4}\,\vec j\) N/C <span class="nw">(\(E = v\,B\)).</span>
{{< /pau >}}

{{< pau n="22" ref="Junio 2021 · Reserva" apartado="Bloque B, ejercicio B1 b)" datos="g = 9{,}8\ \mathrm{m\,s^{-2}}" >}}
Un hilo conductor recto de longitud 0,2 m y masa \(8\cdot 10^{-3}\) kg está situado a lo largo del eje OX en presencia de un campo magnético uniforme \(\vec B = 0{,}5\,\vec k\) T y del campo gravitatorio terrestre, dirigido en el sentido negativo del eje OY, no existiendo otras fuerzas aplicadas sobre el hilo. Justifique, ayudándose de un esquema, el sentido de la corriente que debe circular por el hilo para que esté en equilibrio, y calcule razonadamente el valor de la intensidad.
<!-- solucion -->
La fuerza magnética tiene que apuntar a \(+\vec j\) para compensar el peso. Con \(\vec F = I\,\vec L\times\vec B\) y \(\vec B\) en <span class="nw">\(+\vec k\),</span> eso ocurre si \(\vec L\) apunta a \(-\vec i\) <span class="nw">(\(-\vec i\times\vec k = \vec j\)):</span> la corriente va en sentido negativo del eje OX. De <span class="nw">\(I\,L\,B = m\,g\):</span> \(I = 0{,}78\) A.
{{< /pau >}}

Los 22 ejercicios de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Origen del campo magnético**

Lo crean las cargas en movimiento y solo actúa sobre cargas en movimiento

Líneas cerradas; no hay polos aislados

No conservativo: sin \(E_p\) ni potencial

**Ley de Lorentz**

\(\vec F = q\,\vec v\times\vec B\)&emsp;\(F = |q|\,v\,B\sin\theta\)

\(\vec F \perp \vec v\) y <span class="nw">\(\vec F \perp \vec B\):</span> no hace trabajo, \(E_c\) constante

\(q < 0\): sentido opuesto a \(\vec v\times\vec B\)

**Carga con \(\vec v \perp \vec B\)**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Movimiento circular uniforme</p><p>\(R = \dfrac{m\,v}{|q|\,B}\)&emsp;\(T = \dfrac{2\pi\,m}{|q|\,B}\)</p></div>

Acelerada antes: \(|q|\,\Delta V = \tfrac12 m v^2\)

<span class="nw">\(\vec v \parallel \vec B\):</span> recta; oblicua: hélice

Selector: \(v = E/B\)
<!-- columna -->
**Corrientes**

Hilo recto: <span class="nw">\(B = \dfrac{\mu_0\,I}{2\pi\,d}\),</span> circunferencias; mano derecha

\(\mu_0 = 4\pi\cdot 10^{-7}\ \mathrm{T\,m\,A^{-1}}\)

Hilo en un campo: \(\vec F = I\,\vec L\times\vec B\)

Entre hilos: \(\dfrac{F}{L} = \dfrac{\mu_0\,I_1\,I_2}{2\pi\,d}\)

**Ideas que suelen preguntar**

- Corrientes del mismo sentido se atraen; opuestas se repelen.
- Mismo sentido: \(B = 0\) entre los hilos, junto al de menor <span class="nw">\(I\).</span> Opuestos: fuera.
- Protón y electrón con igual <span class="nw">\(v\):</span> igual fuerza, giros opuestos; el protón, radio mayor.
- El periodo no depende de la velocidad.
- La fuerza magnética no cambia la energía cinética.
{{< /resumen >}}
