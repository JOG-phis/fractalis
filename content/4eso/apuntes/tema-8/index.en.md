---
title: "Topic 8: Fluids"
description: "Topic summary: pressure, Pascal's principle and the hydraulic press, hydrostatic pressure, the hydrostatic paradox and communicating vessels, Archimedes' principle, apparent weight and floating."
summary: "Pressure, Pascal's principle, hydrostatic pressure, communicating vessels and Archimedes' principle."
date: 2026-12-02
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-fluidos.pdf"
tags: ["pressure", "pascal's principle", "hydrostatic pressure", "archimedes' principle", "floating"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

In English, pressure is written \(p\) and weight <span class="nw">\(W\);</span> the Spanish PDF uses \(P\) for both, and \(E\) (*empuje*) for the buoyant force, written \(F_B\) here.

## 1. Pressure

{{< caja idea "Pressure:" >}}
force applied **perpendicularly** per unit area.
{{< /caja >}}

{{< formula >}}p = \frac{F}{A}{{< /formula >}}

In SI units it is measured in **pascals**: 1 Pa = 1 N/m². The same force produces **more pressure the smaller the area**: that is why a sharp knife cuts and snowshoes stop us sinking into the snow.

## 2. Pascal's principle

{{< caja idea "Pascal's principle:" >}}
the pressure applied at a point in an incompressible fluid at rest is transmitted **equally** in all directions and to every point of the fluid.
{{< /caja >}}

{{< figtexto lado="derecha" src="prensa.svg" alt="Hydraulic press: a small force F1 on the piston of area A1 creates a pressure p that is transmitted to the large piston of area A2, which rises with a larger force F2" ancho="260" >}}
In a **hydraulic press**, the pressure is the same on both pistons:

{{< formula >}}\frac{F_1}{A_1} = \frac{F_2}{A_2}{{< /formula >}}

If <span class="nw">\(A_2 > A_1\),</span> then <span class="nw">\(F_2 > F_1\):</span> a small force lifts a heavy load. It is used in car jacks, hydraulic brakes and diggers.
{{< /figtexto >}}

## 3. Hydrostatic pressure

This is the pressure a fluid **at rest** exerts on any point inside it or on the walls of its container.

{{< formula >}}p = \rho \cdot g \cdot h{{< /formula >}}

where \(\rho\) is the density of the fluid (kg/m³), \(g = 9.8\) m/s² and \(h\) is the **depth** (m).

{{< figura src="cubo.svg" alt="A cube immersed in a liquid: the pressure increases with depth, so the arrows on the bottom face are longer than those on the top face; those on the sides balance out" ancho="460" >}}

- Pressure **increases with depth** and acts in **all directions**.
- That is why the fluid pushes harder on the bottom face of an immersed object than on the top one: this is where **buoyancy** comes from.

{{< caja nota "Hydrostatic paradox and communicating vessels:" >}}
the pressure **does not depend on the shape of the container**, only on the depth. That is why, in connected containers, the liquid reaches **the same level** in all of them.
{{< /caja >}}

{{< figura src="vasos-en.svg" alt="Communicating vessels of very different shapes joined at the base: the liquid reaches the same height in all of them" ancho="420" >}}

## 4. Archimedes' principle

{{< caja idea "Archimedes' principle:" >}}
any object fully or partly immersed in a fluid experiences an upward **buoyant force** equal to the **weight of the fluid displaced**.
{{< /caja >}}

{{< formula >}}F_B = \rho_{\text{fluid}} \cdot g \cdot V_{\text{immersed}}{{< /formula >}}

Inside the fluid, the object seems to weigh less. Its **apparent weight** is:

{{< formula >}}W_{\text{app}} = W - F_B{{< /formula >}}

{{< figura src="peso-aparente-en.png" alt="A ball is lowered into a container of water: the level rises because it displaces a volume of water equal to its own; the upward buoyant force equals the weight of that fluid and the apparent weight is less than the real weight" ancho="480" >}}

Depending on the weight \(W\) and the buoyant force <span class="nw">\(F_B\):</span>

{{< figura src="casos-en.png" alt="Three cases: if the buoyant force is less than the weight, the object sinks; if it is equal, it stays in equilibrium inside the fluid; if it is greater, it rises and floats partly out of the fluid" pie="Cases of Archimedes' principle (based on an image from Fisicalab)." ancho="520" >}}

| Case | What happens | Example |
| :--- | :--- | :--- |
| \({W > F_B}\) | It **sinks**: \({\rho_{\text{object}} > \rho_{\text{fluid}}}\) | A stone in water |
| \({W = F_B}\) | It stays in **equilibrium** inside the fluid: \({\rho_{\text{object}} = \rho_{\text{fluid}}}\) | A submarine, a fish |
| \({W < F_B}\) | It **rises** and floats: \({\rho_{\text{object}} < \rho_{\text{fluid}}}\) | A helium balloon in air |

{{< caja cuidado >}}
when an object **floats** on the surface, only part of it is under the fluid: the buoyant force on that part equals the weight of the object, <span class="nw">\(F_B = W\).</span>
{{< /caja >}}
