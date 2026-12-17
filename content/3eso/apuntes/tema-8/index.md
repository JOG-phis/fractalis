---
title: "Tema 8: La energía"
description: "Resumen del tema: formas y transformaciones de la energía, energía mecánica, trabajo, potencia, calor y temperatura, fuentes de energía, centrales eléctricas y ahorro energético."
summary: "Energía mecánica, trabajo, potencia, calor, fuentes de energía y ahorro energético."
date: 2026-12-16
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-energia.pdf"
tags: ["energía mecánica", "trabajo", "potencia", "calor", "fuentes de energía"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. La energía

{{< caja idea "Energía:" >}}
capacidad de los cuerpos para **producir cambios**. En el Sistema Internacional se mide en **julios** (J).
{{< /caja >}}

\(1\ \text{cal} = 4{,}18\ \text{J} \qquad 1\ \text{kWh} = 3\,600\,000\ \text{J}\)

{{< figura src="forma-cinetica.svg|forma-potencial.svg|forma-elastica.svg|forma-termica.svg|forma-quimica.svg|forma-electrica.svg|forma-radiante.svg|forma-sonora.svg|forma-nuclear.svg" alt="Cuerpo en movimiento|Maceta a cierta altura|Muelle comprimido|Taza caliente|Pila|Rayo|Sol|Altavoz|Átomo" ancho="105|110|130|70|90|60|75|85|85" rotulos="Cinética|Potencial gravitatoria|Potencial elástica|Térmica|Química|Eléctrica|Radiante|Sonora|Nuclear" >}}

- Se **transforma** de una forma en otra, se **transfiere** (con trabajo o calor) y se **almacena**.
- Se **conserva**: ni se crea ni se destruye, solo se transforma.
- Se **degrada**: en cada transformación, parte se convierte en calor que no se aprovecha.

{{< figura src="bombillas.svg" alt="De cada 100 J de energía eléctrica, una bombilla incandescente da 5 J de luz y 95 J de calor; una LED, 40 J de luz y 60 J de calor" pie="Las dos conservan la energía, pero la LED aprovecha mucha más para dar luz." ancho="520" >}}

## 2. La energía mecánica

| Energía | La tiene un cuerpo por… | Fórmula |
| :--- | :--- | :--- |
| **Cinética** \((E_c)\) | estar en movimiento | \({E_c = \tfrac{1}{2}\, m \cdot v^2}\) |
| **Potencial gravitatoria** \((E_p)\) | estar a cierta altura | \({E_p = m \cdot g \cdot h}\) |
| **Mecánica** \((E_m)\) | la suma de las dos | \({E_m = E_c + E_p}\) |

La masa va en kg, la velocidad en m/s y la altura en m; \(g = 9{,}8\,\text{m/s}^2\).

{{< caja idea "Conservación de la energía mecánica:" >}}
si **no hay rozamiento**, la energía mecánica no cambia: \(E_{m,\,\text{inicial}} = E_{m,\,\text{final}}\). La potencial se transforma en cinética, y al revés.
{{< /caja >}}

{{< figura src="montana.svg" alt="Montaña rusa: en A, a 25 m, toda la energía es potencial; en B, en el suelo, toda es cinética; en C, a 10 m, hay parte de cada una" ancho="540" >}}

{{< caja ejemplo "la velocidad al final de la bajada" >}}
El vagón está parado en A, a 25 m de altura. Sin rozamiento, toda su energía potencial se transforma en cinética al llegar a B. La masa se va de los dos lados:

{{< formula >}}m \cdot g \cdot h_A = \tfrac{1}{2}\, m \cdot v_B^{\,2}{{< /formula >}}

{{< formula >}}v_B = \sqrt{2 \cdot 9{,}8 \cdot 25}{{< /formula >}}

Resultado: <span class="nw">\(v_B = 22{,}1\ \text{m/s}\).</span>
{{< /caja >}}

**Con rozamiento**, parte de la energía mecánica se transforma en **calor** y el cuerpo acaba parándose. La energía total sí se conserva.

## 3. El trabajo

{{< caja idea "Trabajo:" >}}
energía que transfiere una **fuerza** al **desplazar** un cuerpo. Se mide en julios.
{{< /caja >}}

{{< formula >}}W = F \cdot d{{< /formula >}}

{{< figura src="signos.svg" alt="(a) Fuerza en el mismo sentido que el desplazamiento: trabajo positivo. (b) Rozamiento, en sentido contrario: trabajo negativo. (c) Fuerza perpendicular al desplazamiento: trabajo nulo" ancho="560" >}}

El trabajo cambia la energía del cuerpo: \(W = \Delta E = E_\text{final} - E_\text{inicial}\). Si es positivo, el cuerpo gana energía; si es negativo, la pierde.

{{< caja cuidado >}}
si no hay desplazamiento, **no hay trabajo**. Sostener una mochila sin moverte cansa, pero en Física el trabajo es cero.
{{< /caja >}}

## 4. La potencia

La potencia es la **rapidez** con la que se realiza un trabajo:

{{< formula >}}P = \frac{W}{t}{{< /formula >}}

Se mide en **vatios** (W): \(1\ \text{W} = 1\ \text{J/s}\). También se usan el kilovatio \((1\ \text{kW} = 1000\ \text{W})\) y el caballo de vapor \((1\ \text{CV} = 735{,}5\ \text{W})\).

{{< caja cuidado >}}
el **kW** es potencia y el **kWh** es energía: la que gasta en una hora un aparato de 1 kW.
{{< /caja >}}

## 5. El calor y sus efectos

- **Temperatura:** indica lo caliente que está un cuerpo. Cuanto más deprisa se mueven sus partículas, mayor es.
- **Calor:** energía que pasa del cuerpo más caliente al más frío, hasta que los dos tienen la misma temperatura.

{{< formula >}}T\,(\text{K}) = T\,(^\circ\text{C}) + 273{{< /formula >}}

{{< figura src="equilibrio-termico.svg" alt="Un cuerpo a 80 °C y otro a 20 °C en contacto acaban los dos a 50 °C" pie="Cuando las temperaturas se igualan, se llega al **equilibrio térmico**." ancho="460" >}}

{{< caja cuidado >}}
los cuerpos **no tienen** calor: tienen temperatura y **ceden** o **absorben** calor.
{{< /caja >}}

El calor produce tres **efectos**: cambia la temperatura, **dilata** los cuerpos y provoca **cambios de estado** (mientras duran, la temperatura no varía).

{{< figura src="prop-conduccion.svg|prop-conveccion.svg|prop-radiacion.svg" alt="Una barra metálica calentada por un extremo|Corrientes en un líquido que se calienta|El Sol emite radiación que atraviesa el vacío" ancho="200|200|200" rotulos="**Conducción**<br>en sólidos, de partícula a partícula|**Convección**<br>en fluidos, con corrientes|**Radiación**<br>sin materia, como el calor del Sol" >}}

**Conductores térmicos:** los metales. **Aislantes térmicos:** madera, plástico, corcho, lana, aire.

{{< figtexto lado="derecha" src="maquina.svg" alt="Una máquina térmica recibe calor de un foco caliente, realiza trabajo útil y cede al foco frío el calor que no aprovecha" ancho="300" >}}
Una **máquina térmica**, como el motor de un coche, transforma **parte** del calor en trabajo. El resto se pierde: nunca se puede aprovechar todo.
{{< /figtexto >}}

## 6. Las fuentes de energía *(energy sources)*

| | Cuáles son | Características |
| :--- | :--- | :--- |
| **No renovables** *(non-renewable)* | carbón, petróleo y gas natural (combustibles fósiles) y uranio (nuclear) | Se agotan. Contaminan (\(\mathrm{CO_2}\), residuos radiactivos). Siempre disponibles. |
| **Renovables** *(renewable)* | solar, eólica, hidráulica, biomasa, geotérmica y mareomotriz | No se agotan. Contaminan muy poco. Muchas dependen del tiempo. |

{{< figura src="fuente-fosiles.svg|fuente-nuclear.svg|fuente-solar.svg|fuente-eolica.svg|fuente-hidraulica.svg|fuente-biomasa.svg|fuente-geotermica.svg|fuente-mareomotriz.svg" alt="Central de combustibles fósiles|Central nuclear|Paneles solares|Aerogeneradores|Presa hidráulica|Árbol y troncos|Casa sobre roca caliente|Boya en el mar" ancho="130|130|130|130|130|130|130|130" rotulos="Fósiles|Nuclear|Solar|Eólica|Hidráulica|Biomasa|Geotérmica|Mareomotriz" >}}

### De la fuente al enchufe

{{< figura src="central.svg" alt="La fuente (vapor, viento o agua) mueve la turbina; la turbina mueve el alternador, que produce electricidad; el transformador eleva la tensión y la red eléctrica la lleva a casas y fábricas" pie="Así funcionan casi todas las **centrales eléctricas**. Las placas fotovoltaicas son distintas: dan electricidad directamente, sin turbina." ancho="640" >}}

**Impacto ambiental:** cambio climático (por el \(\mathrm{CO_2}\)), lluvia ácida, residuos radiactivos y ocupación del territorio.

{{< caja nota "En Andalucía" >}}
destaca la energía **solar** (Plataforma Solar de Almería, centrales termosolares de Granada), junto con la **eólica** de Cádiz y la **biomasa** del olivar.
{{< /caja >}}

## 7. El ahorro energético

- **Ahorro:** consumir menos, evitando los gastos innecesarios. Por ejemplo, apagar la luz al salir.
- **Eficiencia:** obtener lo mismo gastando menos. Por ejemplo, cambiar una bombilla incandescente por una LED.

{{< figtexto lado="derecha" src="etiqueta.svg" alt="Etiqueta energética, con siete flechas de la A, la más eficiente, a la G, la menos eficiente" ancho="230" >}}
La **etiqueta energética** indica la eficiencia de un aparato, de la **A** (la mejor) a la **G**.

Otras medidas: no dejar aparatos en *standby*, aislar bien las casas, usar el transporte público y la bicicleta, y reducir, reutilizar y reciclar.
{{< /figtexto >}}

## Para practicar

{{< simulacion titulo="Energía en la pista de patinaje (PhET)" url="https://phet.colorado.edu/es/simulations/energy-skate-park-basics" >}}
Lanza a una patinadora por distintas pistas y mira cómo se transforman su energía cinética y su energía potencial. Añade rozamiento y observa qué cambia.
{{< /simulacion >}}
