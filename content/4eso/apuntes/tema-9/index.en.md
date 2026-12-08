---
title: "Topic 9: Energy"
description: "Topic summary: energy and its conservation, kinetic, potential and mechanical energy, elastic potential energy, work, power, effects of heat (specific heat capacity, latent heat and thermal expansion) and heat engines."
summary: "Mechanical energy and its conservation, work, power, heat, thermal expansion and the efficiency of heat engines."
date: 2026-12-02
weight: 90
tema: 9
materia: ["fisica"]
pdf: "apuntes-energia.pdf"
tags: ["mechanical energy", "work", "power", "heat", "heat engines"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

The symbols follow the Spanish PDF: \(E_c\) is kinetic energy (*cinética*, often \(E_k\) in English) and \(E_p\) is potential energy. \(W\) is work.

## 1. Energy and its conservation

{{< caja idea "Energy:" >}}
the ability of a system to do work. In SI units it is measured in **joules** (J); the calorie is also used: 1 cal = 4.18 J.
{{< /caja >}}

{{< caja idea "Principle of conservation of energy:" >}}
energy is neither created nor destroyed, it is only **transformed**. In an isolated system, the total energy stays constant.
{{< /caja >}}

## 2. Mechanical energy

| Energy | Depends on… | Formula |
| :--- | :--- | :--- |
| **Kinetic** | speed | \({E_c = \tfrac{1}{2}\, m\, v^2}\) |
| **Gravitational potential** | height | \({E_p = m\, g\, h}\) |
| **Elastic potential** | how much a spring is deformed | \({E_{pe} = \tfrac{1}{2}\, k\, x^2}\) |
| **Mechanical** | — | \({E_m = E_c + E_p}\) |

{{< caja idea "Conservation of mechanical energy:" >}}
if no non-conservative forces (such as friction) act, mechanical energy is conserved: <span class="nw">\(E_{m,\,\text{initial}} = E_{m,\,\text{final}}\).</span> Kinetic and potential energy keep changing into each other.
{{< /caja >}}

{{< figura src="montana-en.svg" alt="A car on a roller coaster: at A, at the very top, Ep is maximum and Ec = 0; at B, at the bottom, Ep is minimum and Ec maximum; at C it has some Ep and some Ec; the mechanical energy is constant" ancho="520" >}}

With **friction**, some mechanical energy is transformed into heat and the mechanical energy decreases (although the total energy is conserved).

{{< figtexto lado="derecha" src="resorte-en.svg" alt="A block attached to a spring: at the equilibrium position and with the spring stretched by a distance x" ancho="260" >}}
**Elastic potential energy** is stored in a spring stretched or compressed by a distance <span class="nw">\(x\).</span> The spring constant \(k\) (N/m) shows how stiff the spring is.
{{< /figtexto >}}

## 3. Work

A force does **work** when it moves its point of application:

{{< formula >}}W = F \cdot d \cdot \cos\theta\qquad (\text{J}){{< /formula >}}

where \(\theta\) is the angle between the force and the displacement.

{{< figura src="trabajo.svg" alt="A block moves a distance d while a force F pulls it at an angle θ to the horizontal" ancho="380" >}}

{{< figura src="signos.svg" alt="(a) Force in the direction of the displacement: W > 0. (b) Friction in the opposite direction: W < 0. (c) Force perpendicular to the displacement: W = 0" ancho="540" >}}

- \(W > 0\) if <span class="nw">\(\theta < 90^\circ\):</span> the force helps the motion.
- \(W < 0\) if <span class="nw">\(\theta > 90^\circ\):</span> the force opposes it, like friction.
- \(W = 0\) if the force is perpendicular to the displacement or if there is no displacement.

{{< caja nota "Work and energy:" >}}
all work involves a change in energy: <span class="nw">\(W = \Delta E = E_f - E_i\).</span> Work is energy transferred from one object to another.
{{< /caja >}}

## 4. Power

Power measures **how quickly** work is done:

{{< formula >}}P = \frac{W}{\Delta t} = F \cdot v \cdot \cos\theta{{< /formula >}}

It is measured in **watts**: 1 W = 1 J/s. The kilowatt (kW) and metric horsepower are also used: 1 hp ≈ 735.5 W.

{{< caja cuidado "Careful! The kWh is energy, not power." >}}
1 kWh is the energy used by a 1 kW appliance in one hour: \(1\ \text{kWh} = 1000\ \text{W} \cdot 3600\ \text{s} = 3.6 \cdot 10^6\) J.
{{< /caja >}}

## 5. Effects of heat

**Heat** <span class="nw">(\(Q\))</span> is energy that flows from a hot object to a colder one. When an object receives heat, it can:

- **Change temperature:** <span class="nw">\(Q = m \cdot c \cdot \Delta T\).</span> The **specific heat capacity** \(c\) is the energy needed to raise 1 kg by 1 K: water 4186, aluminium 900 and iron 450 J/(kg·K).
- **Change state,** at constant temperature: <span class="nw">\(Q = m \cdot L\),</span> where \(L\) is the **latent heat** (J/kg) of fusion or of vaporisation.

{{< figura src="calentamiento-en.svg" alt="Heating curve of water: the temperature rises in the solid, stays at 0 °C during melting, rises in the liquid, stays at 100 °C during vaporisation and rises again in the gas" ancho="500" >}}

- **Expand:** almost all objects get bigger when heated.

{{< figtexto lado="derecha" src="dilatacion-en.svg" alt="A bar of length L0 at temperature T0 gets longer by ΔL when heated to a higher temperature T" ancho="280" >}}
{{< formula >}}\Delta L = L_0 \cdot \alpha \cdot \Delta T{{< /formula >}}

\(\alpha\) is the coefficient of linear expansion (K⁻¹). For areas, \(\Delta A = A_0\, \beta\, \Delta T\) with <span class="nw">\(\beta \approx 2\alpha\);</span> for volumes, \(\Delta V = V_0\, \gamma\, \Delta T\) with <span class="nw">\(\gamma \approx 3\alpha\).</span>
{{< /figtexto >}}

## 6. Heat engines

{{< figtexto src="maquina-en.svg" alt="Diagram of a heat engine: it takes in heat Qh from the hot reservoir, does work W = Qh − Qc and gives out heat Qc to the cold reservoir" ancho="200" >}}
They turn part of the heat \(Q_h\) they take in from the **hot reservoir** into **work** \(W\) and give out the rest, <span class="nw">\(Q_c\),</span> to the **cold reservoir**: <span class="nw">\(W = Q_h - Q_c\).</span> Car engines and thermal power stations are examples. (In the Spanish PDF, *c* means hot and *f* cold.)
{{< /figtexto >}}

{{< formula >}}\eta = \frac{W}{Q_h} = 1 - \frac{Q_c}{Q_h}{{< /formula >}}

The efficiency never reaches 100 %. Its theoretical limit is given by the **Carnot cycle**, with temperatures in kelvin:

{{< formula >}}\eta_{\text{max}} = 1 - \frac{T_c}{T_h}{{< /formula >}}

*Example:* an engine that takes in 2000 J and gives out 1200 J does \(W = 800\) J of work; its efficiency is <span class="nw">\(\eta = 800 / 2000 = 0.4\),</span> that is, 40 %.
