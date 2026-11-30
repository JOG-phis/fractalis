---
title: "Tema 4: Inducción electromagnética"
description: "Tema 4 de Física de 2º de Bachillerato: experiencias de Faraday y Henry, flujo magnético, ley de Faraday-Lenz, lado móvil, espiras que entran en un campo, imanes e hilos que se mueven, generador de corriente alterna y cómo lo pregunta la PAU de Andalucía."
summary: "Flujo magnético, ley de Faraday-Lenz, fem de movimiento y generador de corriente alterna, con ejercicios de la PAU."
date: 2026-11-30
weight: 40
tema: 4
materia: ["fisica"]
pdf: "apuntes-induccion.pdf"
paginas: 15
tags: ["inducción electromagnética", "flujo magnético", "ley de Faraday", "ley de Lenz", "corriente alterna"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "Si una corriente crea un campo magnético, ¿puede un campo magnético crear una corriente?"
  texto: "Faraday tardó diez años en encontrar la respuesta: sí, pero solo si el campo cambia. De esa idea salen los generadores de las centrales eléctricas, los transformadores, las placas de inducción y los cargadores sin cables."
  figura: "apertura.svg"
  figura_alt: "Un imán de barra se mueve hacia una bobina conectada a un galvanómetro. Las líneas de campo del imán atraviesan la bobina, la aguja del galvanómetro se desvía y una flecha marca la corriente inducida."
  figura_pie: "Al acercar el imán, la aguja del galvanómetro se mueve. Si el imán se detiene, la aguja vuelve a cero."
  cita:
    texto: "Faraday, con los ojos de la mente, veía líneas de fuerza atravesando todo el espacio donde los matemáticos veían centros de fuerza que se atraían a distancia."
    autor: "James Clerk Maxwell"
    obra: "Tratado de electricidad y magnetismo, 1873"
  pau:
    n: 52
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020. Campos que varían con el tiempo y espiras que giran son los problemas más repetidos."
---

{{< katex >}}

## 4.1 Las experiencias de Faraday y Henry

{{< margen >}}Faraday no sabía apenas matemáticas. Describió la inducción con imágenes, las líneas de fuerza, que Maxwell tradujo después a ecuaciones.{{< /margen >}}

Después de que Oersted mostrara en 1820 que una corriente crea un campo magnético, muchos buscaron el efecto contrario: obtener una corriente a partir de un imán. Lo consiguió Faraday en 1831, y casi a la vez Henry en Estados Unidos. La clave que se les había escapado a los demás era que un imán quieto junto a un circuito no produce nada: la corriente solo aparece mientras algo *cambia*.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 1820, Oersted, una corriente crea un campo magnético; 1831, Faraday, un campo variable crea una corriente; 1832, Henry, autoinducción; 1834, Lenz, sentido de la corriente inducida; 1865, Maxwell, ecuaciones del electromagnetismo; 1882, Edison, primera central eléctrica; 1888, Tesla, motor y red de corriente alterna." pie="De la corriente que crea un campo a la red eléctrica de corriente alterna." >}}

{{< margen nota "Galvanómetro" >}}Amperímetro muy sensible. Su aguja se desvía hacia un lado o hacia el otro según el sentido de la corriente.{{< /margen >}}

**Lo que se observa.**

- Al acercar un imán a una bobina conectada a un galvanómetro, la aguja se desvía. Al alejarlo, se desvía en sentido contrario. Con el imán quieto, no marca nada.
- Ocurre lo mismo si el imán está quieto y se mueve la bobina: lo que importa es el movimiento relativo.
- Cuanto más rápido es el movimiento, mayor es la desviación.
- Con dos bobinas próximas, al conectar o desconectar la corriente en una aparece una corriente breve en la otra. Mientras la corriente de la primera es constante, en la segunda no hay corriente.

{{< clave >}}
Se induce una corriente en un circuito cuando **varía el campo magnético que lo atraviesa**. A este fenómeno se le llama **inducción electromagnética**, y a la corriente, **corriente inducida**.
{{< /clave >}}

## 4.2 El flujo magnético

{{< margen nota "El weber" >}}1 Wb = 1 T·m². El flujo es un escalar y puede ser positivo, negativo o nulo.{{< /margen >}}
{{< margen pau >}}Definición de flujo y cuándo es máximo o nulo: P1, P5 y P6.{{< /margen >}}

Para medir «cuánto campo atraviesa» una espira se define el **flujo magnético**. Para un campo uniforme y una superficie plana de área <span class="nw">\(S\):</span>

{{< formula >}}\Phi = \vec B\cdot\vec S = B\,S\cos\theta{{< /formula >}}

donde \(\vec S\) es un vector perpendicular a la superficie, de módulo <span class="nw">\(S\),</span> y \(\theta\) es el ángulo entre \(\vec B\) y <span class="nw">\(\vec S\),</span> es decir, entre el campo y la *normal* a la espira. Se mide en webers (Wb). Para una bobina de \(N\) espiras iguales, el flujo total es \(N\) veces el de una espira.

{{< figura src="flujo.svg" alt="Tres espiras iguales con su vector normal. En la primera, las líneas de campo son paralelas a la normal y la atraviesan de lleno: flujo máximo. En la segunda forman un ángulo theta con la normal: el flujo es B S cos theta. En la tercera son paralelas al plano de la espira y no la atraviesan: flujo nulo." ancho="450" pie="El flujo depende de la orientación: es máximo cuando el campo es perpendicular a la espira y nulo cuando es paralelo a ella." >}}

{{< margen error >}}Usar el ángulo entre el campo y el *plano* de la espira en lugar del ángulo con la normal. Si el campo forma 60° con el plano, forma 30° con la normal.{{< /margen >}}

- **Máximo**, <span class="nw">\(\Phi = BS\),</span> cuando el campo es perpendicular al plano de la espira <span class="nw">(\(\theta = 0\)).</span>
- **Nulo** cuando el campo es paralelo al plano <span class="nw">(\(\theta = 90^\circ\)):</span> las líneas de campo no atraviesan la espira. Puede haber campo y flujo nulo a la vez.

Por ejemplo, una espira cuadrada de 10 cm de lado en un campo de 0,4 T que forma 30° con su normal tiene un flujo \(\Phi = 0{,}4\cdot 0{,}1^2\cos 30^\circ = 3{,}46\cdot 10^{-3}\) Wb. Sería máximo, \(4\cdot 10^{-3}\) Wb, con el campo perpendicular a la espira, y nulo con el campo paralelo a su plano.

Las líneas del campo magnético son cerradas, así que el flujo a través de una superficie cerrada es siempre cero: entran tantas líneas como salen.

## 4.3 La ley de Faraday-Lenz

### La ley de Faraday

La fuerza electromotriz (fem) inducida en un circuito es igual a la rapidez con que varía el flujo magnético que lo atraviesa, cambiada de signo:

{{< margen error >}}Pensar que un flujo grande produce una fem grande. La fem depende de lo rápido que *cambia* el flujo, no de su valor.{{< /margen >}}
{{< margen pau >}}Fem a partir de un campo que varía con el tiempo: P5, P13, P15, P16, P18, P19, P21 y P22.{{< /margen >}}

{{< formula >}}\varepsilon = -\,\frac{d\Phi}{dt} \qquad \varepsilon_{\text{bobina}} = -\,N\,\frac{d\Phi}{dt}{{< /formula >}}

En un intervalo \(\Delta t\) se usa la fem media, <span class="nw">\(\varepsilon_{\text{media}} = -\,\Delta\Phi/\Delta t\),</span> que coincide con la fem si el flujo cambia de manera uniforme. La fem se mide en voltios. Si el circuito tiene una resistencia <span class="nw">\(R\),</span> la intensidad inducida es \(I = \varepsilon/R\) (ley de Ohm).

**Lo importante es el cambio.** Un flujo grande pero constante no induce nada; un flujo nulo en un instante puede estar cambiando muy deprisa e inducir una fem máxima, como ocurre en una espira que gira.

### La ley de Lenz: el sentido de la corriente

{{< margen >}}El signo menos de la ley de Faraday es la ley de Lenz.{{< /margen >}}

{{< clave >}}
La corriente inducida tiene un sentido tal que el campo magnético que crea **se opone a la variación del flujo** que la produce.
{{< /clave >}}

- Si el flujo **aumenta**, el campo inducido dentro de la espira es **opuesto** al campo exterior.
- Si el flujo **disminuye**, el campo inducido tiene el **mismo sentido** que el exterior, para «reponer» el flujo que se pierde.

{{< margen pau >}}Sentido de la corriente inducida: P3, P4, P7, P8, P9, P14, P17, P18 y P21.{{< /margen >}}

Conocido el sentido del campo inducido, el de la corriente se obtiene con la regla de la mano derecha: con el pulgar en el sentido del campo inducido, los dedos indican el sentido de la corriente. Visto desde un punto, un campo inducido que sale hacia el observador corresponde a una corriente antihoraria.

{{< figura src="lenz.svg" alt="Izquierda: el polo norte de un imán se acerca a una espira; el campo del imán atraviesa la espira hacia la derecha y el campo inducido apunta hacia la izquierda, oponiéndose. Derecha: el imán se aleja y el campo inducido apunta hacia la derecha, reforzando el del imán. La corriente inducida tiene sentidos opuestos en los dos casos." ancho="450" pie="Al acercar el polo norte, el flujo aumenta y la espira crea un campo que se opone: su cara más próxima se comporta como un polo norte y repele al imán. Al alejarlo, ocurre lo contrario." >}}

{{< margen >}}Si la corriente inducida favoreciera el cambio, el imán se aceleraría solo y la energía crecería sin fin.{{< /margen >}}

**Lenz y la conservación de la energía.** Al acercar un imán a una espira, esta lo repele; al alejarlo, lo atrae. Siempre hay que hacer un trabajo contra esas fuerzas, y ese trabajo es la energía eléctrica que aparece en el circuito. La ley de Lenz es una consecuencia de la conservación de la energía.

{{< resuelto "4.2" "Bobina en un campo que varía con el tiempo" >}}
Una bobina de 200 espiras de 5 cm de radio está en un campo perpendicular a sus espiras de módulo \(B(t) = 0{,}2\,t + 0{,}1\,t^2\) (SI). Calcula la fem inducida en <span class="nw">\(t = 3\ \mathrm{s}\).</span>
<!-- resolucion -->
Primero el flujo en función del tiempo; después se deriva, y solo al final se sustituye el instante. Área de una espira: <span class="nw">\(S = \pi\cdot 0{,}05^2 = 7{,}85\cdot 10^{-3}\ \mathrm{m^2}\).</span> El flujo en cada espira es <span class="nw">\(\Phi(t) = B(t)\,S\),</span> y

\[
\begin{aligned}
\varepsilon &= -\,N\,S\,\frac{dB}{dt} = -200\cdot 7{,}85\cdot 10^{-3}\,\frac{dB}{dt}\\
&= -1{,}57\,(0{,}2 + 0{,}2\,t)\\
\varepsilon(3) &= -1{,}57\cdot 0{,}8 = -1{,}26\ \mathrm{V}
\end{aligned}
\]

El signo menos indica, según la ley de Lenz, que la corriente crea un campo opuesto al exterior, que está aumentando.
{{< /resuelto >}}

## 4.4 Formas de variar el flujo

Como <span class="nw">\(\Phi = B\,S\cos\theta\),</span> el flujo cambia si cambia cualquiera de los tres factores:

- **El campo <span class="nw">\(B\):</span>** un campo que varía con el tiempo, o una espira que se mueve en un campo no uniforme (cerca de un imán o de un hilo).
- **La superficie <span class="nw">\(S\):</span>** un lado móvil, una espira que se deforma o una espira que entra o sale de una región con campo.
- **El ángulo <span class="nw">\(\theta\):</span>** una espira que gira. Es el generador de corriente alterna (apartado 4.5).

### Un lado móvil: fem de movimiento

{{< margen >}}También se puede ver con la ley de Lorentz: las cargas de la barra se mueven con ella en el campo y sufren una fuerza a lo largo de la barra.{{< /margen >}}

Una barra de longitud \(L\) se desliza con velocidad \(v\) sobre dos raíles conductores, perpendicular a un campo uniforme. En un tiempo \(dt\) el área del circuito cambia en <span class="nw">\(dS = L\,v\,dt\),</span> así que

{{< margen pau >}}Lado móvil y espira que entra en un campo: P9, P14 y P17.{{< /margen >}}

{{< formula >}}|\varepsilon| = \frac{d\Phi}{dt} = B\,L\,v{{< /formula >}}

{{< figura src="lado-movil.svg" alt="Dos raíles horizontales unidos por la izquierda y una barra vertical que se desliza hacia la derecha con velocidad v. El campo magnético sale del papel, representado con puntos. La corriente inducida baja por la barra. La longitud de la barra es L." ancho="350" pie="La barra se mueve hacia la derecha y el área aumenta. El flujo hacia fuera crece, así que la corriente inducida crea un campo hacia dentro: circula en sentido horario." >}}

{{< resuelto "4.3" "Barra sobre raíles" >}}
Una barra de 20 cm se mueve a 5 m/s sobre unos raíles, en un campo de 0,5 T perpendicular al circuito. La resistencia del circuito es de 2 Ω. Calcula la fem, la intensidad y la fuerza magnética sobre la barra.
<!-- resolucion -->
\[
\begin{aligned}
\varepsilon &= B\,L\,v = 0{,}5\cdot 0{,}2\cdot 5 = 0{,}5\ \mathrm{V}\\
I &= \frac{\varepsilon}{R} = \frac{0{,}5}{2} = 0{,}25\ \mathrm{A}\\
F &= I\,L\,B = 0{,}25\cdot 0{,}2\cdot 0{,}5 = 0{,}025\ \mathrm{N}
\end{aligned}
\]

La fuerza magnética sobre la barra se opone a su movimiento (ley de Lenz): para mantener la velocidad hay que empujarla.
{{< /resuelto >}}

### Espira que entra o sale de un campo

{{< margen error >}}Aplicar \(\varepsilon = BLv\) a una espira que ya está entera dentro del campo. Si el flujo no cambia, no hay fem.{{< /margen >}}

Mientras una espira entra en una región con campo, el área «dentro» crece y aparece una fem <span class="nw">\(BLv\),</span> siendo \(L\) el lado perpendicular a la velocidad. Cuando está completamente dentro, el flujo no cambia y no hay fem. Al salir, la fem vuelve a aparecer con el sentido contrario.

{{< figura src="entra.svg" alt="Una espira cuadrada se mueve hacia una región con campo magnético hacia dentro del papel. A la derecha, dos gráficas frente al tiempo: el flujo sube mientras la espira entra, se mantiene constante mientras está dentro y baja mientras sale; la fem es negativa al entrar, nula dentro y positiva al salir." ancho="500" pie="Una espira cruza una región con campo. La fem solo existe mientras entra o sale, y cambia de signo de una fase a la otra." >}}

Por ejemplo, una espira cuadrada de 10 cm de lado que entra a 2 m/s en un campo de 0,3 T perpendicular a ella tiene una fem \(\varepsilon = B\,L\,v = 0{,}3\cdot 0{,}1\cdot 2 = 0{,}06\) V mientras entra, es decir, durante <span class="nw">\(t = 0{,}1/2 = 0{,}05\) s.</span> Después, mientras se mueve dentro del campo, <span class="nw">\(\varepsilon = 0\).</span>

### Imanes e hilos que se mueven

{{< margen nota "Receta de Lenz" >}}1\) Sentido del campo exterior dentro de la espira. 2) ¿El flujo aumenta o disminuye? 3) Campo inducido: opuesto si aumenta, igual si disminuye. 4) Corriente: mano derecha.{{< /margen >}}
{{< margen pau >}}Imán o hilo y espira: P3, P4 y P7.{{< /margen >}}

Estas cuestiones solo piden el sentido de la corriente. El campo de un imán o de un hilo es más intenso cerca de él, así que al acercar la espira el flujo aumenta y al alejarla disminuye. Si la espira se mueve paralela al hilo, a distancia constante, el flujo no cambia y no hay corriente. Si cambia la intensidad del hilo, cambia el campo y, con él, el flujo.

{{< figura src="hilo-espira.svg" alt="Un hilo vertical con corriente hacia arriba. A su derecha, el campo entra en el papel (aspas) y una espira circular se aleja del hilo con velocidad v. La corriente inducida en la espira circula en sentido horario." ancho="370" pie="El hilo crea un campo hacia dentro del papel a su derecha. Si la espira se aleja, el flujo disminuye y la corriente inducida refuerza el campo: sentido horario." >}}

{{< ampliacion "Corrientes de Foucault y autoinducción" >}}
Un campo variable induce corrientes también en un bloque de metal: son las *corrientes de Foucault*. Calientan el metal (así funcionan las placas de inducción) y frenan a los conductores que se mueven en un campo (frenos magnéticos de trenes y atracciones). Además, una bobina por la que pasa una corriente variable induce una fem sobre sí misma, que se opone al cambio de corriente: es la *autoinducción*, que Henry estudió en 1832.
{{< /ampliacion >}}

## 4.5 El generador de corriente alterna

{{< margen >}}En los alternadores reales gira el imán (un electroimán) y la bobina está fija, pero el resultado es el mismo.{{< /margen >}}

Una espira de área \(S\) gira con velocidad angular constante \(\omega\) en un campo uniforme \(B\) perpendicular al eje de giro. El ángulo entre el campo y la normal es \(\theta = \omega t\) (si en \(t = 0\) el flujo es máximo). Derivando, con <span class="nw">\(\varepsilon = -\,d\Phi/dt\):</span>

{{< margen error >}}Escribir <span class="nw">\(\varepsilon_{\max} = B\,S\),</span> olvidando <span class="nw">\(\omega\).</span> Si la espira gira el doble de rápido, la fem máxima se duplica.{{< /margen >}}
{{< margen pau >}}Espira o bobina que gira: P2, P10, P11, P12 y P20.{{< /margen >}}

{{< formula >}}\Phi(t) = B\,S\cos(\omega t) \qquad \varepsilon(t) = B\,S\,\omega\,\sin(\omega t){{< /formula >}}

Para una bobina de \(N\) espiras, <span class="nw">\(\varepsilon_{\max} = N\,B\,S\,\omega\),</span> con <span class="nw">\(\omega = 2\pi f\).</span> La fem cambia de signo dos veces en cada vuelta: es una **fem alterna** y la corriente que produce es **alterna**.

{{< figura src="generador.svg" alt="Una espira gira alrededor de un eje vertical entre el polo norte y el polo sur de un imán, con el campo horizontal. A la derecha, el flujo, a trazos, es una función coseno del tiempo y la fem, una función seno: cuando una es máxima, la otra es nula." ancho="500" pie="Una espira gira entre los polos de un imán. Cuando el flujo es máximo, la fem es nula, y cuando el flujo es nulo, la fem es máxima." >}}

**Si el eje de giro es paralelo al campo,** la espira contiene siempre a \(\vec B\) y el flujo es nulo en todo momento: no se induce nada. Por eso el campo tiene que ser perpendicular al eje.

**Si en \(t = 0\) el flujo es nulo,** es decir, si la espira empieza paralela al campo, se escribe \(\Phi(t) = B\,S\sin(\omega t)\) y entonces <span class="nw">\(\varepsilon(t) = -\,B\,S\,\omega\cos(\omega t)\).</span> Lo importante es leer la condición inicial del enunciado.

{{< resuelto "4.5" "Un alternador" >}}
Una bobina de 100 espiras rectangulares de 20 × 10 cm gira a 50 Hz en un campo de 0,2 T. Escribe la fem en función del tiempo, si en \(t = 0\) el flujo es máximo.
<!-- resolucion -->
\(\omega = 2\pi f = 100\pi\) rad/s y <span class="nw">\(S = 0{,}2\cdot 0{,}1 = 0{,}02\ \mathrm{m^2}\):</span>

\[
\begin{aligned}
\varepsilon_{\max} &= N\,B\,S\,\omega = 100\cdot 0{,}2\cdot 0{,}02\cdot 100\pi = 126\ \mathrm{V}\\
\varepsilon(t) &= 126\,\sin(100\pi\,t)\ \ \mathrm{V}
\end{aligned}
\]
{{< /resuelto >}}

{{< ampliacion "El transformador" >}}
Dos bobinas enrolladas sobre un mismo núcleo de hierro comparten el flujo. Una corriente alterna en la primera (primario) crea un flujo variable que induce una fem en la segunda (secundario). Como la fem por espira es la misma, <span class="nw">\(\varepsilon_2/\varepsilon_1 = N_2/N_1\).</span> Así se eleva la tensión para transportar la energía con pocas pérdidas y se reduce después para usarla en casa. Con corriente continua el flujo no varía y el transformador no funciona: por eso la red eléctrica es de corriente alterna.
{{< /ampliacion >}}

{{< ampliacion "La síntesis de Maxwell" >}}
Faraday mostró que un campo magnético variable crea un campo eléctrico. Maxwell propuso en 1865 lo simétrico: un campo eléctrico variable crea un campo magnético. Uniendo las dos ideas, un campo puede mantener al otro y propagarse sin cargas ni corrientes: es una *onda electromagnética*. Al calcular su velocidad, Maxwell obtuvo la de la luz. La luz es una onda electromagnética, como se verá en los temas 5 y 6.
{{< /ampliacion >}}

## 4.6 Cómo resolver un problema de inducción

{{< margen error >}}Sustituir el instante antes de derivar. Si <span class="nw">\(B = 3t^2\),</span> en \(t = 2\) s no hay que derivar «12», sino <span class="nw">\(3t^2\).</span>{{< /margen >}}

**Problemas numéricos.**

- Esquema con la espira, su normal y el campo. Identifica el ángulo entre \(\vec B\) y la normal.
- Escribe el flujo en función del tiempo: <span class="nw">\(\Phi(t) = N\,B(t)\,S(t)\cos\theta(t)\).</span> Solo cambia lo que cambia.
- Deriva: <span class="nw">\(\varepsilon = -\,d\Phi/dt\).</span> Si el cambio es uniforme, basta con <span class="nw">\(\varepsilon = -\,\Delta\Phi/\Delta t\).</span>
- Intensidad: <span class="nw">\(I = \varepsilon/R\).</span> Fem máxima de un generador: <span class="nw">\(N B S \omega\).</span>

**Cuestiones de sentido.** Usa la receta de Lenz del apartado 4.4 y dibuja siempre el campo exterior, el campo inducido y la corriente. Termina con una frase: «el flujo aumenta, el campo inducido se opone, la corriente circula en sentido…».

**Verdadero o falso.** Casi siempre se trata de distinguir entre el flujo y su variación: flujo nulo no implica campo nulo, y fem nula no implica flujo nulo.

## Así lo pregunta la PAU {.pau}

Cinco de los 22 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Titular" apartado="Bloque B, apartado a1)" >}}
Indique, razonando sus respuestas, si los siguientes enunciados son ciertos: *i)* si el flujo magnético a través de una superficie es cero entonces necesariamente el campo magnético es nulo; *ii)* la fuerza electromotriz inducida será no nula si el flujo es no nulo.
<!-- solucion -->
*i)* Falso: el flujo también es nulo si el campo es paralelo a la superficie <span class="nw">(\(\cos\theta = 0\)),</span> aunque el campo no sea nulo. *ii)* Falso: la fem depende de cómo varía el flujo, no de su valor. Un flujo constante, por grande que sea, no induce nada.
{{< /pau >}}

{{< pau n="4" ref="Junio 2025 · Suplente 2" apartado="Bloque B, apartado a)" >}}
Por un conductor rectilíneo muy largo, situado sobre el eje OY, circula una corriente \(I\) en sentido positivo del eje. A la derecha de este conductor, y en el plano XY, se sitúa una espira circular. Con ayuda de un esquema, en el que se incluyan el campo inducido dentro de la espira y la corriente inducida, razone en qué sentido circula la corriente inducida en la espira en los siguientes casos: *i)* se aumenta la corriente en el conductor; *ii)* se mantiene constante la corriente en el conductor y la espira se aleja de éste en el plano XY.
<!-- solucion -->
A la derecha del hilo, su campo apunta a \(-\vec k\) (regla de la mano derecha) y es más intenso cerca de él. *i)* Al aumentar <span class="nw">\(I\),</span> el flujo según \(-\vec k\) aumenta: el campo inducido apunta a \(+\vec k\) y la corriente es antihoraria vista desde <span class="nw">\(+\vec k\).</span> *ii)* Al alejarse, la espira está en un campo más débil y el flujo disminuye: el campo inducido apunta a \(-\vec k\) y la corriente es horaria.
{{< /pau >}}

{{< pau n="11" ref="Junio 2026 · Titular" apartado="Bloque B, apartado b1)" >}}
En un parque eólico del estrecho de Gibraltar, un aerogenerador posee una espira circular de área 40 cm² que gira a 1500 rpm alrededor de un eje que pasa por su diámetro y es perpendicular a un campo magnético uniforme de módulo 0,25 T. La espira tiene una resistencia de 10 Ω. Considere que en \(t = 0\) s el flujo es máximo. *i)* Determine el flujo magnético en función del tiempo. *ii)* Calcule la fuerza electromotriz y la intensidad de corriente inducida en la espira en función del tiempo. ¿La corriente en la espira es continua o alterna?
<!-- solucion -->
Con \(\omega = 1500\) rpm \(= 50\pi\) rad/s y <span class="nw">\(S = 4\cdot 10^{-3}\ \mathrm{m^2}\):</span> *i)* <span class="nw">\(\Phi = B\,S\cos(\omega t) = 10^{-3}\cos(50\pi\,t)\)</span> Wb. *ii)* <span class="nw">\(\varepsilon = -\,d\Phi/dt = 0{,}157\sin(50\pi\,t)\)</span> V e <span class="nw">\(I = \varepsilon/R = 1{,}57\cdot 10^{-2}\sin(50\pi\,t)\)</span> A. Es alterna: cambia de sentido cada media vuelta.
{{< /pau >}}

{{< figura src="pau-lado-movil.svg" alt="Esquema del ejercicio P14: un circuito rectangular cerrado por la derecha con un lado móvil vertical, de longitud a, que se desplaza hacia la derecha con velocidad v; el campo B sale del papel." ancho="210" pie="P14. Esquema del enunciado." >}}

{{< pau n="14" ref="Junio 2025 · Titular" apartado="Bloque B, apartado b1)" >}}
El lado móvil de la espira rectangular de la figura, de longitud \(a = 0{,}15\) m, se mueve con una velocidad constante de 0,2 m·s⁻¹ dentro de un campo magnético uniforme de módulo igual a 2 T (saliente del papel, según el esquema). La resistencia eléctrica de la espira es igual a 50 Ω. Determine de forma razonada: *i)* la fuerza electromotriz en valor absoluto; *ii)* el valor de la intensidad de corriente; *iii)* el sentido de la corriente inducida en la situación del esquema. Dibuje el campo inducido dentro de la espira.
<!-- solucion -->
*i)* <span class="nw">\(|\varepsilon| = B\,a\,v = 2\cdot 0{,}15\cdot 0{,}2 = 0{,}06\)</span> V. *ii)* <span class="nw">\(I = |\varepsilon|/R = 1{,}2\cdot 10^{-3}\)</span> A. *iii)* Al avanzar el lado móvil, el área del circuito (entre el lado móvil y el lado fijo de la derecha) disminuye, y con ella el flujo hacia fuera: el campo inducido apunta hacia fuera del papel y la corriente es antihoraria.
{{< /pau >}}

{{< pau n="18" ref="Julio 2024 · Titular" apartado="Bloque B, ejercicio B1 b)" >}}
Una espira circular de 20 cm de radio está situada en el plano XY en una región en la que hay un campo magnético variable en el tiempo \(B(t) = 3\,t^2 - 2\,t\) (SI) en sentido negativo del eje OZ. *i)* Obtenga la expresión del flujo magnético en función del tiempo. *ii)* Calcule la fuerza electromotriz inducida para <span class="nw">\(t = 2\) s.</span> *iii)* Razone el sentido de la corriente inducida en la espira.
<!-- solucion -->
<span class="nw">\(S = \pi\cdot 0{,}2^2 = 0{,}126\ \mathrm{m^2}\).</span> *i)* Con la normal según \(-\vec k\) (el sentido del campo): <span class="nw">\(\Phi(t) = 0{,}126\,(3t^2 - 2t)\)</span> Wb. *ii)* <span class="nw">\(\varepsilon = -\,d\Phi/dt = -0{,}126\,(6t - 2)\);</span> en <span class="nw">\(t = 2\) s,</span> <span class="nw">\(\varepsilon = -1{,}26\)</span> V. *iii)* En \(t = 2\) s el campo según \(-\vec k\) está aumentando: el campo inducido apunta a \(+\vec k\) y la corriente es antihoraria vista desde <span class="nw">\(+\vec k\).</span>
{{< /pau >}}

Los 22 ejercicios de la PAU, 15 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Flujo magnético**

\(\Phi = \vec B\cdot\vec S = B\,S\cos\theta\)&emsp;(Wb = T·m²)

<span class="nw">\(\theta\):</span> ángulo entre \(\vec B\) y la *normal*

Máximo: \(\vec B \perp\) espira; nulo: \(\vec B \parallel\) espira

Bobina: \(N\) veces el de una espira

**Ley de Faraday-Lenz**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Fem inducida</p><p>\(\varepsilon = -\,N\,\dfrac{d\Phi}{dt}\)&emsp;\(I = \dfrac{\varepsilon}{R}\)</p></div>

Lenz: la corriente inducida se opone a la variación del flujo

Flujo que aumenta: \(\vec B_{\text{ind}}\) opuesto; que disminuye: del mismo sentido
<!-- columna -->
**Formas de variar el flujo**

<span class="nw">\(B(t)\):</span> derivar el flujo y sustituir al final

Lado móvil o espira que entra: <span class="nw">\(|\varepsilon| = B\,L\,v\)</span>

Espira dentro del campo y quieta respecto a él: <span class="nw">\(\varepsilon = 0\)</span>

**Generador**

\(\Phi = N B S\cos(\omega t)\)&emsp;\(\varepsilon = N B S\omega\sin(\omega t)\)

<span class="nw">\(\varepsilon_{\max} = N B S\omega\),</span>&emsp;\(\omega = 2\pi f\)

Flujo máximo \(\leftrightarrow\) fem nula, y al revés

**Ideas que suelen preguntar**

- Flujo nulo no implica campo nulo.
- Fem nula no implica flujo nulo.
- <span class="nw">\(B = at + b\):</span> fem constante.
- Espira paralela a un hilo: no hay corriente.
{{< /resumen >}}
