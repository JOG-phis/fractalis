---
title: "Tema 7: Electricidad y magnetismo"
description: "Resumen del tema: carga eléctrica, ley de Coulomb, corriente y circuitos eléctricos, ley de Ohm, resistencias en serie y en paralelo, energía eléctrica, imanes y electromagnetismo."
summary: "Carga eléctrica, ley de Coulomb, circuitos, ley de Ohm, consumo eléctrico, imanes y electromagnetismo."
date: 2026-12-16
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-electricidad-magnetismo.pdf"
tags: ["carga eléctrica", "ley de Coulomb", "circuitos eléctricos", "ley de Ohm", "electromagnetismo"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. La carga eléctrica

{{< caja idea "Carga eléctrica:" >}}
propiedad de los protones (**+**) y los electrones (**−**) que hace que se atraigan o se repelan. Se mide en **culombios** (C).
{{< /caja >}}

{{< figura src="cargas.svg" alt="Una carga positiva y una negativa se atraen; dos positivas se repelen; dos negativas se repelen" ancho="520" >}}

- Un cuerpo que **gana** electrones queda **negativo**; si los **pierde**, queda **positivo**.
- La carga **se conserva**: solo pasa de unos cuerpos a otros.
- La carga del electrón es muy pequeña: \(e = 1{,}6 \cdot 10^{-19}\,\text{C}\). Se usan mucho el microculombio \((1\,\mu\text{C} = 10^{-6}\,\text{C})\) y el nanoculombio \((1\,\text{nC} = 10^{-9}\,\text{C})\).

{{< caja cuidado >}}
un cuerpo se carga positivamente porque **pierde electrones**, no porque gane protones: los protones no salen del núcleo.
{{< /caja >}}

### Cómo se electriza un cuerpo

{{< figura src="elec-frotamiento.svg|elec-contacto.svg|elec-induccion.svg" alt="Una varilla de plástico frotada con lana gana electrones|Una esfera cargada toca a otra neutra y le pasa parte de su carga|Una varilla cargada se acerca a una esfera neutra, sin tocarla, y separa sus cargas" ancho="200|170|180" rotulos="**Frotamiento**<br>pasan electrones de un cuerpo a otro|**Contacto**<br>quedan con el mismo signo|**Inducción**<br>las cargas se separan sin tocarse" >}}

**Conductores:** dejan que las cargas se muevan por ellos (metales, agua con sales, cuerpo humano). **Aislantes:** no las dejan moverse (plástico, vidrio, madera seca, aire seco).

{{< figtexto lado="derecha" src="electroscopio.svg" alt="Electroscopio descargado, con las láminas juntas, y cargado, con las láminas separadas" ancho="300" >}}
El **electroscopio** detecta si un cuerpo está cargado. La carga llega a las dos láminas y, como es del mismo signo, se repelen y **se separan**.
{{< /figtexto >}}

## 2. La ley de Coulomb

{{< formula >}}F = k \cdot \frac{q_1 \cdot q_2}{d^{\,2}}{{< /formula >}}

con \(k = 9 \cdot 10^{9}\ \text{N·m}^2/\text{C}^2\), las cargas en culombios y la distancia en metros.

{{< figura src="coulomb.svg" alt="Dos cargas del mismo signo, separadas una distancia d, se repelen con una fuerza F; dos de distinto signo se atraen" ancho="540" >}}

- Cuanta **más carga**, más fuerza. Al **doble de distancia**, la fuerza es **cuatro veces menor**.
- Se parece a la gravitación, pero puede **atraer o repeler** y es muchísimo más intensa.

{{< caja cuidado >}}
sustituye las cargas **sin su signo**. El signo solo sirve para saber si se atraen (distintos) o se repelen (iguales).
{{< /caja >}}

## 3. La corriente eléctrica

{{< caja idea "Corriente eléctrica:" >}}
movimiento **ordenado** de cargas a través de un conductor. En los cables, las cargas que se mueven son los **electrones**.
{{< /caja >}}

{{< figura src="corriente.svg" alt="En un cable, los electrones van del polo negativo al positivo, y el sentido convencional de la corriente es el contrario" pie="Por convenio, la corriente va del polo positivo al negativo, al revés que los electrones." ancho="540" >}}

| Magnitud | Qué indica | Unidad | Se mide con |
| :--- | :--- | :--- | :--- |
| **Intensidad** \((I)\) | la carga que pasa cada segundo: \(I = q/t\) | amperio (A) | amperímetro |
| **Tensión** o voltaje \((V)\) | la energía que el generador da a cada culombio | voltio (V) | voltímetro |
| **Resistencia** \((R)\) | la dificultad que pone un material al paso de la corriente | ohmio (Ω) | óhmetro |

- **Corriente continua:** las cargas van siempre en el mismo sentido. Es la de las pilas y las baterías.
- **Corriente alterna:** cambia de sentido continuamente. Es la de los enchufes.

## 4. El circuito eléctrico *(electric circuit)*

Un circuito tiene un **generador**, **cables**, **receptores** (bombillas, motores…) y elementos de **control**, como los interruptores. Solo hay corriente si está **cerrado**.

{{< figura src="abierto-cerrado.svg" alt="Con el interruptor abierto, la bombilla no luce; con el interruptor cerrado, pasa corriente y la bombilla luce" ancho="520" >}}

Para dibujarlo se usan **símbolos**:

{{< figura src="s-pila.svg|s-abierto.svg|s-cerrado.svg|s-bombilla.svg|s-resistencia.svg|s-led.svg|s-motor.svg|s-fusible.svg|s-amperimetro.svg|s-voltimetro.svg" alt="Dos líneas paralelas, una larga y otra corta|Un contacto levantado|Un contacto bajado|Un círculo con una equis|Un rectángulo|Un triángulo con una barra y dos flechas|Un círculo con una M|Un rectángulo atravesado por una línea|Un círculo con una A|Un círculo con una V" ancho="100|100|100|100|100|100|100|100|100|100" rotulos="**Pila**<br>*cell*|**Interruptor abierto**<br>*open switch*|**Interruptor cerrado**<br>*closed switch*|**Bombilla**<br>*lamp*|**Resistencia**<br>*resistor*|**LED**<br>*LED*|**Motor**<br>*motor*|**Fusible**<br>*fuse*|**Amperímetro**<br>*ammeter*|**Voltímetro**<br>*voltmeter*" >}}

{{< figtexto lado="derecha" src="medir.svg" alt="Circuito con un amperímetro en serie con la pila y un voltímetro en paralelo con la bombilla" ancho="320" >}}
- El **amperímetro** se conecta **en serie**: la corriente pasa por dentro de él.
- El **voltímetro** se conecta **en paralelo**: un cable a cada lado del componente.
{{< /figtexto >}}

{{< caja cuidado "¡Cuidado con los cortocircuitos!" >}}
si los dos polos se unen con un cable, sin ningún receptor en medio, la intensidad se dispara y los cables pueden quemarse. Los **fusibles** y los **interruptores automáticos** cortan la corriente para evitarlo.
{{< /caja >}}

## 5. La ley de Ohm

{{< formula >}}V = I \cdot R{{< /formula >}}

{{< figtexto src="triangulo-ohm.svg" alt="Triángulo de la ley de Ohm: V arriba; I y R abajo" ancho="150" >}}
**Triángulo de la ley de Ohm:** tapa la magnitud que buscas y mira cómo quedan las otras dos.

\(I = \dfrac{V}{R} \qquad R = \dfrac{V}{I}\)
{{< /figtexto >}}

Si representamos la tensión frente a la intensidad, sale una **recta que pasa por el origen**. Cuanto mayor es la resistencia, más inclinada es.

{{< figura src="grafica-ohm.svg" alt="Gráfica de la tensión frente a la intensidad: dos rectas que pasan por el origen; la de 20 ohmios es más inclinada que la de 10 ohmios" ancho="400" >}}

### Resistencias en serie y en paralelo

{{< figura src="serie.svg|paralelo.svg" alt="Una pila de 12 V con dos resistencias de 4 y 8 ohmios, una detrás de otra|Una pila de 6 V con dos resistencias de 6 y 3 ohmios en ramas distintas" ancho="290|280" rotulos="**En serie**<br>un solo camino|**En paralelo**<br>varias ramas" >}}

| | En serie | En paralelo |
| :--- | :--- | :--- |
| **Intensidad** | la misma en todas | se reparte: \({I = I_1 + I_2}\) |
| **Tensión** | se reparte: \({V = V_1 + V_2}\) | la misma en todas |
| **Resistencia equivalente** | \({R_\text{eq} = R_1 + R_2}\) | \({\tfrac{1}{R_\text{eq}} = \tfrac{1}{R_1} + \tfrac{1}{R_2}}\) |
| **Si una se funde…** | se apagan todas | las demás siguen funcionando |

{{< caja ejemplo "el circuito en serie de la figura" >}}
\(R_\text{eq} = 4 + 8 = 12\ \Omega\). La intensidad es la misma en las dos resistencias:

{{< formula >}}I = \frac{V}{R_\text{eq}} = \frac{12}{12} = 1\ \text{A}{{< /formula >}}

La tensión se reparte: \(V_1 = 1 \cdot 4 = 4\ \text{V}\) y \(V_2 = 1 \cdot 8 = 8\ \text{V}\). En total, 12 V.
{{< /caja >}}

## 6. La energía eléctrica

{{< formula >}}P = V \cdot I{{< /formula >}}

{{< formula >}}E = P \cdot t{{< /formula >}}

La **potencia** se mide en **vatios** (W). En la factura de la luz, la energía se mide en **kilovatios hora** (kWh): la potencia va en kW y el tiempo, en horas. <span class="nw">\(1\ \text{kWh} = 3\,600\,000\ \text{J}\).</span>

Para saber lo que cuesta usar un aparato, se multiplica la energía, en kWh, por el precio del kWh.

**Efecto Joule:** al pasar la corriente, parte de la energía eléctrica se transforma en **calor**. Es útil en una estufa o una tostadora; en los demás aparatos, es energía que se pierde.

## 7. El magnetismo

Los **imanes** atraen el hierro, el níquel y el cobalto. Tienen dos **polos**, norte (N) y sur (S), que no se pueden separar: si partimos un imán, salen dos imanes.

{{< figura src="imanes.svg" alt="Dos imanes con polos distintos enfrentados se atraen; con polos iguales enfrentados se repelen" ancho="500" >}}

{{< figtexto lado="derecha" src="lineas-campo.svg" alt="Líneas de campo de un imán: salen del polo norte y entran por el polo sur" ancho="330" >}}
**Campo magnético:** zona que rodea a un imán y en la que se notan sus efectos. Se dibuja con **líneas de campo**, que por fuera del imán van del polo norte al polo sur.

La **brújula** es una aguja imantada: señala al norte y sirve para detectar campos magnéticos.
{{< /figtexto >}}

## 8. El electromagnetismo

### Oersted (1820): la electricidad crea magnetismo

{{< figura src="oersted.svg" alt="Una brújula debajo de un cable: sin corriente, la aguja está paralela al cable; con corriente, gira" pie="Una corriente eléctrica crea un **campo magnético** a su alrededor." ancho="500" >}}

{{< figura src="electroiman.svg|motor.svg" alt="Un clavo de hierro con una bobina de cable conectada a una pila atrae unos clips|Una bobina conectada a una pila gira entre los polos de un imán" ancho="290|270" rotulos="**Electroimán**<br>imán que se enciende y se apaga|**Motor eléctrico**<br>energía eléctrica → movimiento" >}}

### Faraday (1831): el magnetismo crea electricidad

{{< figura src="faraday.svg" alt="Con el imán quieto no hay corriente; al meterlo en la bobina aparece una corriente, y al sacarlo, una corriente en sentido contrario" pie="Un campo magnético que **cambia** crea una corriente en una bobina: es la **inducción electromagnética**." ancho="560" >}}

En un **alternador**, unos imanes giran cerca de unas bobinas y producen corriente alterna (movimiento → energía eléctrica). Así se obtiene la electricidad en casi todas las centrales eléctricas, como verás en el tema 8.

## Para practicar

{{< simulacion titulo="Kit de construcción de circuitos: CD (PhET)" url="https://phet.colorado.edu/es/simulations/circuit-construction-kit-dc" >}}
Monta circuitos con pilas, bombillas, resistencias e interruptores, y mide con el amperímetro y el voltímetro sin estropear nada.
{{< /simulacion >}}
