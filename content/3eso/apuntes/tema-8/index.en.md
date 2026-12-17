---
title: "Topic 8: Energy"
description: "Topic summary: forms of energy and energy transformations, mechanical energy, work, power, heat and temperature, energy sources, power stations and saving energy."
summary: "Mechanical energy, work, power, heat, energy sources and saving energy."
date: 2026-12-16
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-energia.pdf"
tags: ["mechanical energy", "work", "power", "heat", "energy sources"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

{{< caja nota >}}
the symbols follow the Spanish PDF: \(E_c\) is kinetic energy (*cinética*, often \(E_k\) in English) and \(E_p\) is potential energy. \(W\) is work.
{{< /caja >}}

## 1. Energy

{{< caja idea "Energy:" >}}
the ability of objects to **produce changes**. In SI units it is measured in **joules** (J).
{{< /caja >}}

\(1\ \text{cal} = 4.18\ \text{J} \qquad 1\ \text{kWh} = 3\,600\,000\ \text{J}\)

{{< figura src="forma-cinetica.svg|forma-potencial-en.svg|forma-elastica-en.svg|forma-termica.svg|forma-quimica-en.svg|forma-electrica.svg|forma-radiante.svg|forma-sonora.svg|forma-nuclear.svg" alt="A moving object|A flowerpot at a certain height|A compressed spring|A hot mug|A battery|A lightning bolt|The Sun|A loudspeaker|An atom" ancho="105|110|130|70|90|60|75|85|85" rotulos="Kinetic|Gravitational potential|Elastic potential|Thermal|Chemical|Electrical|Radiant|Sound|Nuclear" >}}

- It is **transformed** from one form into another, **transferred** (by work or heat) and **stored**.
- It is **conserved**: it is neither created nor destroyed, only transformed.
- It is **degraded**: in every transformation, part of it becomes heat that cannot be used.

{{< figura src="bombillas-en.svg" alt="Out of every 100 J of electrical energy, an incandescent bulb gives 5 J of light and 95 J of heat; an LED, 40 J of light and 60 J of heat" pie="Both conserve energy, but the LED uses much more of it to give light." ancho="520" >}}

## 2. Mechanical energy

| Energy | An object has it because of… | Formula |
| :--- | :--- | :--- |
| **Kinetic** \((E_c)\) | its motion | \({E_c = \tfrac{1}{2}\, m \cdot v^2}\) |
| **Gravitational potential** \((E_p)\) | its height | \({E_p = m \cdot g \cdot h}\) |
| **Mechanical** \((E_m)\) | the sum of both | \({E_m = E_c + E_p}\) |

Mass is in kg, speed in m/s and height in m; \(g = 9.8\,\text{m/s}^2\).

{{< caja idea "Conservation of mechanical energy:" >}}
if there is **no friction**, mechanical energy does not change: \(E_{m,\,\text{initial}} = E_{m,\,\text{final}}\). Potential energy is transformed into kinetic energy, and vice versa.
{{< /caja >}}

{{< figura src="montana-en.svg" alt="Roller coaster: at A, 25 m high, all the energy is potential; at B, at ground level, it is all kinetic; at C, 10 m high, there is some of each" ancho="540" >}}

{{< caja ejemplo "the speed at the bottom of the slope" >}}
The car is at rest at A, 25 m high. Without friction, all its potential energy has been transformed into kinetic energy when it reaches B. The mass cancels out:

{{< formula >}}m \cdot g \cdot h_A = \tfrac{1}{2}\, m \cdot v_B^{\,2}{{< /formula >}}

{{< formula >}}v_B = \sqrt{2 \cdot 9.8 \cdot 25}{{< /formula >}}

Result: <span class="nw">\(v_B = 22.1\ \text{m/s}\).</span>
{{< /caja >}}

**With friction**, part of the mechanical energy is transformed into **heat** and the object ends up stopping. The total energy is still conserved.

## 3. Work

{{< caja idea "Work:" >}}
the energy transferred by a **force** when it **moves** an object. It is measured in joules.
{{< /caja >}}

{{< formula >}}W = F \cdot d{{< /formula >}}

{{< figura src="signos-en.svg" alt="(a) Force in the same direction as the displacement: positive work. (b) Friction, in the opposite direction: negative work. (c) Force perpendicular to the displacement: zero work" ancho="560" >}}

Work changes the energy of the object: \(W = \Delta E = E_\text{final} - E_\text{initial}\). If it is positive, the object gains energy; if it is negative, it loses energy.

{{< caja cuidado >}}
if there is no displacement, **there is no work**. Holding a backpack without moving is tiring, but in Physics the work is zero.
{{< /caja >}}

## 4. Power

Power is **how quickly** work is done:

{{< formula >}}P = \frac{W}{t}{{< /formula >}}

It is measured in **watts** (W): \(1\ \text{W} = 1\ \text{J/s}\). The kilowatt \((1\ \text{kW} = 1000\ \text{W})\) and metric horsepower (CV in Spanish; \(1\ \text{CV} = 735.5\ \text{W}\)) are also used.

{{< caja cuidado >}}
the **kW** is power and the **kWh** is energy: what a 1 kW appliance uses in one hour.
{{< /caja >}}

## 5. Heat and its effects

- **Temperature:** it tells us how hot an object is. The faster its particles move, the higher it is.
- **Heat:** energy that passes from the hotter object to the colder one, until both have the same temperature.

{{< formula >}}T\,(\text{K}) = T\,(^\circ\text{C}) + 273{{< /formula >}}

{{< figura src="equilibrio-termico-en.svg" alt="An object at 80 °C and another at 20 °C in contact both end up at 50 °C" pie="When the temperatures become equal, **thermal equilibrium** is reached." ancho="460" >}}

{{< caja cuidado >}}
objects **do not have** heat: they have a temperature, and they **give off** or **absorb** heat.
{{< /caja >}}

Heat has three **effects**: it changes the temperature, makes objects **expand** and causes **changes of state** (while they last, the temperature does not change).

{{< figura src="prop-conduccion-en.svg|prop-conveccion.svg|prop-radiacion-en.svg" alt="A metal bar heated at one end|Currents in a liquid being heated|The Sun gives off radiation that travels through a vacuum" ancho="200|200|200" rotulos="**Conduction**<br>in solids, from particle to particle|**Convection**<br>in fluids, with currents|**Radiation**<br>with no matter, like the Sun's heat" >}}

**Thermal conductors:** metals. **Thermal insulators:** wood, plastic, cork, wool, air.

{{< figtexto lado="derecha" src="maquina-en.svg" alt="A heat engine receives heat from a hot reservoir, does useful work and gives the heat it does not use to the cold reservoir" ancho="300" >}}
A **heat engine**, such as a car engine, transforms **part** of the heat into work. The rest is lost: it is never possible to use it all.
{{< /figtexto >}}

## 6. Energy sources

| | Which they are | Features |
| :--- | :--- | :--- |
| **Non-renewable** | coal, oil and natural gas (fossil fuels) and uranium (nuclear) | They run out. They pollute (\(\mathrm{CO_2}\), radioactive waste). Always available. |
| **Renewable** | solar, wind, hydroelectric, biomass, geothermal and tidal | They do not run out. They pollute very little. Many depend on the weather. |

{{< figura src="fuente-fosiles.svg|fuente-nuclear.svg|fuente-solar.svg|fuente-eolica.svg|fuente-hidraulica.svg|fuente-biomasa.svg|fuente-geotermica-en.svg|fuente-mareomotriz.svg" alt="Fossil fuel power station|Nuclear power station|Solar panels|Wind turbines|Hydroelectric dam|A tree and logs|A house on hot rock|A buoy at sea" ancho="130|130|130|130|130|130|130|130" rotulos="Fossil fuels|Nuclear|Solar|Wind|Hydroelectric|Biomass|Geothermal|Tidal" >}}

### From the source to the socket

{{< figura src="central-en.svg" alt="The source (steam, wind or water) moves the turbine; the turbine moves the generator, which produces electricity; the transformer raises the voltage and the power grid takes it to homes and factories" pie="This is how almost all **power stations** work. Photovoltaic panels are different: they give electricity directly, without a turbine." ancho="640" >}}

**Environmental impact:** climate change (due to \(\mathrm{CO_2}\)), acid rain, radioactive waste and land use.

{{< caja nota "In Andalusia" >}}
**solar** energy stands out (the Plataforma Solar de Almería, the solar thermal power stations in Granada), along with **wind** power in Cádiz and **biomass** from olive groves.
{{< /caja >}}

## 7. Saving energy

- **Saving:** using less, avoiding unnecessary consumption. For example, turning off the light when you leave.
- **Efficiency:** getting the same result with less energy. For example, replacing an incandescent bulb with an LED.

{{< figtexto lado="derecha" src="etiqueta-en.svg" alt="Energy label, with seven arrows from A, the most efficient, to G, the least efficient" ancho="230" >}}
The **energy label** shows how efficient an appliance is, from **A** (the best) to **G**.

Other measures: not leaving devices on standby, insulating homes well, using public transport and bicycles, and reducing, reusing and recycling.
{{< /figtexto >}}

## Practice

{{< simulacion titulo="Energy Skate Park: Basics (PhET)" url="https://phet.colorado.edu/en/simulations/energy-skate-park-basics" >}}
Send a skater along different tracks and see how her kinetic and potential energy are transformed. Add friction and see what changes.
{{< /simulacion >}}
