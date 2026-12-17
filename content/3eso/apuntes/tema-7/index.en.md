---
title: "Topic 7: Electricity and magnetism"
description: "Topic summary: electric charge, Coulomb's law, electric current and circuits, Ohm's law, resistors in series and in parallel, electrical energy, magnets and electromagnetism."
summary: "Electric charge, Coulomb's law, circuits, Ohm's law, electricity use, magnets and electromagnetism."
date: 2026-12-16
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-electricidad-magnetismo.pdf"
tags: ["electric charge", "Coulomb's law", "electric circuits", "Ohm's law", "electromagnetism"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Electric charge

{{< caja idea "Electric charge:" >}}
a property of protons (**+**) and electrons (**−**) that makes them attract or repel each other. It is measured in **coulombs** (C).
{{< /caja >}}

{{< figura src="cargas-en.svg" alt="A positive and a negative charge attract; two positive charges repel; two negative charges repel" ancho="520" >}}

- An object that **gains** electrons becomes **negative**; if it **loses** them, it becomes **positive**.
- Charge is **conserved**: it only moves from one object to another.
- The charge of the electron is very small: \(e = 1.6 \cdot 10^{-19}\,\text{C}\). The microcoulomb \((1\,\mu\text{C} = 10^{-6}\,\text{C})\) and the nanocoulomb \((1\,\text{nC} = 10^{-9}\,\text{C})\) are often used.

{{< caja cuidado >}}
an object becomes positively charged because it **loses electrons**, not because it gains protons: protons do not leave the nucleus.
{{< /caja >}}

### How an object is charged

{{< figura src="elec-frotamiento-en.svg|elec-contacto-en.svg|elec-induccion-en.svg" alt="A plastic rod rubbed with wool gains electrons|A charged sphere touches a neutral one and passes part of its charge to it|A charged rod is brought near a neutral sphere, without touching it, and separates its charges" ancho="200|170|180" rotulos="**Friction**<br>electrons pass from one object to another|**Contact**<br>both end up with the same sign|**Induction**<br>the charges separate without contact" >}}

**Conductors:** they let charges move through them (metals, salty water, the human body). **Insulators:** they do not let them move (plastic, glass, dry wood, dry air).

{{< figtexto lado="derecha" src="electroscopio-en.svg" alt="An uncharged electroscope, with its leaves together, and a charged one, with its leaves apart" ancho="300" >}}
The **electroscope** detects whether an object is charged. The charge reaches both leaves and, as it has the same sign, they repel each other and **move apart**.
{{< /figtexto >}}

## 2. Coulomb's law

{{< formula >}}F = k \cdot \frac{q_1 \cdot q_2}{d^{\,2}}{{< /formula >}}

where \(k = 9 \cdot 10^{9}\ \text{N·m}^2/\text{C}^2\), the charges are in coulombs and the distance is in metres.

{{< figura src="coulomb-en.svg" alt="Two charges with the same sign, a distance d apart, repel with a force F; two with different signs attract" ancho="540" >}}

- The **greater the charge**, the greater the force. At **twice the distance**, the force is **four times smaller**.
- It is similar to gravitation, but it can **attract or repel** and it is far stronger.

{{< caja cuidado >}}
put the charges into the formula **without their sign**. The sign only tells you whether they attract (different signs) or repel (same sign).
{{< /caja >}}

## 3. Electric current

{{< caja idea "Electric current:" >}}
the **ordered** movement of charges through a conductor. In wires, the charges that move are the **electrons**.
{{< /caja >}}

{{< figura src="corriente-en.svg" alt="In a wire, electrons move from the negative to the positive terminal, and the conventional current direction is the opposite" pie="By convention, current goes from the positive to the negative terminal, the opposite way to the electrons." ancho="540" >}}

| Quantity | What it tells us | Unit | Measured with |
| :--- | :--- | :--- | :--- |
| **Current** \((I)\) | the charge that passes every second: \(I = q/t\) | ampere (A) | ammeter |
| **Voltage** \((V)\) | the energy the generator gives to each coulomb | volt (V) | voltmeter |
| **Resistance** \((R)\) | how hard it is for the current to pass through a material | ohm (Ω) | ohmmeter |

- **Direct current (DC):** the charges always move in the same direction. Cells and batteries supply it.
- **Alternating current (AC):** it keeps changing direction. It is the current from the mains sockets.

## 4. The electric circuit

A circuit has a **generator**, **wires**, **loads** (bulbs, motors…) and **control** elements, such as switches. Current only flows if it is **closed**.

{{< figura src="abierto-cerrado-en.svg" alt="With the switch open, the bulb is off; with the switch closed, current flows and the bulb lights up" ancho="520" >}}

**Symbols** are used to draw it:

{{< figura src="s-pila.svg|s-abierto.svg|s-cerrado.svg|s-bombilla.svg|s-resistencia.svg|s-led.svg|s-motor.svg|s-fusible.svg|s-amperimetro.svg|s-voltimetro.svg" alt="Two parallel lines, one long and one short|A raised contact|A lowered contact|A circle with a cross|A rectangle|A triangle with a bar and two arrows|A circle with an M|A rectangle crossed by a line|A circle with an A|A circle with a V" ancho="100|100|100|100|100|100|100|100|100|100" rotulos="**Cell**|**Open switch**|**Closed switch**|**Lamp**|**Resistor**|**LED**|**Motor**|**Fuse**|**Ammeter**|**Voltmeter**" >}}

{{< figtexto lado="derecha" src="medir-en.svg" alt="A circuit with an ammeter in series with the cell and a voltmeter in parallel with the bulb" ancho="320" >}}
- The **ammeter** is connected **in series**: the current passes through it.
- The **voltmeter** is connected **in parallel**: one lead on each side of the component.
{{< /figtexto >}}

{{< caja cuidado "Beware of short circuits!" >}}
if the two terminals are joined with a wire, with no load in between, the current shoots up and the wires can burn. **Fuses** and **circuit breakers** cut off the current to prevent this.
{{< /caja >}}

## 5. Ohm's law

{{< formula >}}V = I \cdot R{{< /formula >}}

{{< figtexto src="triangulo-ohm.svg" alt="Ohm's law triangle: V at the top; I and R at the bottom" ancho="150" >}}
**Ohm's law triangle:** cover the quantity you are looking for and see how the other two are arranged.

\(I = \dfrac{V}{R} \qquad R = \dfrac{V}{I}\)
{{< /figtexto >}}

If we plot voltage against current, we get a **straight line through the origin**. The greater the resistance, the steeper the line.

{{< figura src="grafica-ohm-en.svg" alt="Graph of voltage against current: two straight lines through the origin; the 20 ohm line is steeper than the 10 ohm line" ancho="400" >}}

### Resistors in series and in parallel

{{< figura src="serie.svg|paralelo.svg" alt="A 12 V cell with two resistors of 4 and 8 ohms, one after the other|A 6 V cell with two resistors of 6 and 3 ohms on different branches" ancho="290|280" rotulos="**In series**<br>a single path|**In parallel**<br>several branches" >}}

| | In series | In parallel |
| :--- | :--- | :--- |
| **Current** | the same in all of them | it splits: \({I = I_1 + I_2}\) |
| **Voltage** | it is shared: \({V = V_1 + V_2}\) | the same in all of them |
| **Equivalent resistance** | \({R_\text{eq} = R_1 + R_2}\) | \({\tfrac{1}{R_\text{eq}} = \tfrac{1}{R_1} + \tfrac{1}{R_2}}\) |
| **If one burns out…** | they all go off | the others keep working |

{{< caja ejemplo "the series circuit in the figure" >}}
\(R_\text{eq} = 4 + 8 = 12\ \Omega\). The current is the same in both resistors:

{{< formula >}}I = \frac{V}{R_\text{eq}} = \frac{12}{12} = 1\ \text{A}{{< /formula >}}

The voltage is shared: \(V_1 = 1 \cdot 4 = 4\ \text{V}\) and \(V_2 = 1 \cdot 8 = 8\ \text{V}\). In total, 12 V.
{{< /caja >}}

## 6. Electrical energy

{{< formula >}}P = V \cdot I{{< /formula >}}

{{< formula >}}E = P \cdot t{{< /formula >}}

**Power** is measured in **watts** (W). On the electricity bill, energy is measured in **kilowatt-hours** (kWh): power in kW and time in hours. <span class="nw">\(1\ \text{kWh} = 3\,600\,000\ \text{J}\).</span>

To find out what it costs to use an appliance, multiply the energy, in kWh, by the price per kWh.

**Joule heating:** when a current flows, part of the electrical energy is transformed into **heat**. This is useful in a heater or a toaster; in other devices, it is energy that is lost.

## 7. Magnetism

**Magnets** attract iron, nickel and cobalt. They have two **poles**, north (N) and south (S), which cannot be separated: if we break a magnet, we get two magnets.

{{< figura src="imanes-en.svg" alt="Two magnets with unlike poles facing each other attract; with like poles facing each other they repel" ancho="500" >}}

{{< figtexto lado="derecha" src="lineas-campo-en.svg" alt="Field lines of a magnet: they leave the north pole and enter the south pole" ancho="330" >}}
**Magnetic field:** the region around a magnet where its effects can be felt. It is drawn with **field lines**, which outside the magnet go from the north pole to the south pole.

A **compass** is a magnetised needle: it points north and is used to detect magnetic fields.
{{< /figtexto >}}

## 8. Electromagnetism

### Oersted (1820): electricity creates magnetism

{{< figura src="oersted-en.svg" alt="A compass under a wire: with no current, the needle is parallel to the wire; with a current, it turns" pie="An electric current creates a **magnetic field** around it." ancho="500" >}}

{{< figura src="electroiman-en.svg|motor-en.svg" alt="An iron nail with a coil of wire connected to a cell attracts some paper clips|A coil connected to a cell turns between the poles of a magnet" ancho="290|270" rotulos="**Electromagnet**<br>a magnet that can be switched on and off|**Electric motor**<br>electrical energy → movement" >}}

### Faraday (1831): magnetism creates electricity

{{< figura src="faraday-en.svg" alt="With the magnet at rest there is no current; when it moves into the coil a current appears, and when it moves out, a current in the opposite direction" pie="A **changing** magnetic field creates a current in a coil: this is **electromagnetic induction**." ancho="560" >}}

In an **alternator**, magnets turn near some coils and produce alternating current (movement → electrical energy). This is how electricity is generated in almost all power stations, as you will see in topic 8.

## Practice

{{< simulacion titulo="Circuit Construction Kit: DC (PhET)" url="https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc" >}}
Build circuits with batteries, bulbs, resistors and switches, and take measurements with the ammeter and the voltmeter without breaking anything.
{{< /simulacion >}}
