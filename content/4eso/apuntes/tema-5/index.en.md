---
title: "Topic 5: Chemical reactions"
description: "Topic summary: physical and chemical changes, collision theory, balancing equations, activation energy, exothermic and endothermic reactions, rate of reaction, the mole, stoichiometric calculations, limiting reactant and types of reactions."
summary: "Collision theory, balancing equations, energy and rate of reaction, the mole, stoichiometry and types of reactions."
date: 2026-12-02
weight: 50
tema: 5
materia: ["quimica"]
pdf: "apuntes-reacciones-quimicas.pdf"
tags: ["collision theory", "balancing equations", "rate of reaction", "mole", "stoichiometry"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. How does a chemical reaction happen?

In a **physical change** the composition of matter does not change; in a **chemical change** (a reaction) some substances, the **reactants**, turn into others, the **products**. We notice it because a gas is given off, the colour changes, a solid forms, or heat or light is given out.

{{< caja idea "Collision theory:" >}}
for a reaction to happen, the particles of the reactants must **collide** with **enough energy** and the **right orientation** (effective collisions). Then some bonds break and others form: the atoms are rearranged, but they are neither created nor destroyed.
{{< /caja >}}

{{< figura src="colisiones-en.png" alt="Effective collision between H2 and Cl2: the molecules collide with enough energy and the right orientation, form an activated complex and give two HCl molecules. Ineffective collision: they collide with too little energy or the wrong orientation and bounce off" ancho="400" >}}

## 2. Chemical equations and balancing

A **chemical equation** represents the reaction with formulas: reactants on the left and products on the right. The state of each substance is shown in brackets: (s), (l), (g) or (aq).

{{< caja idea "Law of conservation of mass (Lavoisier):" >}}
in a chemical reaction, the mass of the reactants equals the mass of the products.
{{< /caja >}}

**Balancing** an equation means putting **coefficients** in front of the formulas so that there is the same number of atoms of each element on both sides.

{{< figura src="ajuste-agua-en.png" alt="Balancing the formation of water: 2 H2 + O2 gives 2 H2O; there are 4 H atoms and 2 O atoms on each side" ancho="300" >}}

{{< caja cuidado "Careful! Never change the subscripts." >}}
you would change the substance: \(\ce{H2O}\) is water, but \(\ce{H2O2}\) is hydrogen peroxide. Only the coefficients are changed.
{{< /caja >}}

**By inspection:** first the metals, then the non-metals, then H and finally O. If a coefficient is a fraction, multiply everything by 2:

\[\begin{aligned}&\ce{C2H6 + 7/2 O2 -> 2 CO2 + 3 H2O}\\ &\ce{2 C2H6 + 7 O2 -> 4 CO2 + 6 H2O}\end{aligned}\]

## 3. Energy and rate of reaction

{{< figtexto lado="derecha" src="activacion-en.png" alt="Energy diagram: the reactants have to overcome a barrier, the activation energy Ea, to reach the activated complex and form the products" ancho="270" >}}
{{< caja idea "Activation energy (\(E_a\)):" >}}
the minimum energy the reactants need for a collision to be effective. It is the "barrier" that has to be overcome.
{{< /caja >}}
{{< /figtexto >}}

The **heat of reaction** <span class="nw">(\(\Delta H\))</span> is the energy released or absorbed:

- **Exothermic** <span class="nw">(\(\Delta H < 0\)):</span> gives out heat; the products have less energy than the reactants. *Example:* combustion.
- **Endothermic** <span class="nw">(\(\Delta H > 0\)):</span> takes in heat; the products have more energy. *Example:* photosynthesis.

{{< figura src="entalpia-en.svg" alt="Energy diagrams: in the exothermic reaction the products end up below the reactants (ΔH < 0); in the endothermic one, above them (ΔH > 0)" ancho="620" >}}

The **rate of reaction** is the amount of reactant used up (or product formed) per unit of time. It increases with:

{{< figura src="concentracion-en.svg|superficie-en.svg|temperatura-en.svg|catalizador-en.svg" alt="More particles in the same volume: more collisions|A whole piece compared with a crushed one: the powder has more surface|At high temperature the particles move faster|The catalyst lowers the activation energy" ancho="150|150|150|140" rotulos="**Concentration**<br>more collisions|**Surface area**<br>crushed solids|**Temperature**<br>faster, more effective collisions|**Catalyst**<br>lower \(E_a\)" >}}

## 4. The mole

{{< caja idea "Mole:" >}}
the amount of substance that contains \(N_A = 6.022 \cdot 10^{23}\) particles (atoms, molecules or ions). This is **Avogadro's number**.
{{< /caja >}}

The **molar mass** <span class="nw">(\(M\))</span> is the mass of one mole, in g/mol. It matches the atomic or molecular mass: \(M(\ce{H2O}) = 2 \cdot 1 + 16 = 18\) g/mol.

{{< figura src="mapa-mol-en.svg" alt="The mole as a bridge: from mass to moles, divide by M; from particles to moles, by NA; from volume of gas to moles, by Vm; from volume of solution to moles, multiply by c" ancho="420" >}}

| Data | Moles |
| :--- | :--- |
| **Mass** \(m\) (g) | \({n = \dfrac{m}{M}}\) |
| **Particles** \(N\) | \({n = \dfrac{N}{N_A}}\) |
| **Volume of a gas** \(V\) (L) | <span class="nw">\({n = \dfrac{V}{V_m}}\),</span> with \({V_m = 22.4}\) L/mol at STP (0 °C and 1 atm) |
| **Volume of solution** \(V\) (L) | <span class="nw">\({n = c \cdot V}\),</span> with the concentration \(c\) in mol/L (M) |

**Proust's law** states that elements always combine in a fixed mass ratio: that is why each compound has a fixed formula.

## 5. Stoichiometric calculations

The **coefficients** of the balanced equation give the ratio in **moles** (and, for gases, in volume): in <span class="nw">\(\ce{2 H2 + O2 -> 2 H2O}\),</span> 2 mol of \(\ce{H2}\) react with 1 mol of \(\ce{O2}\) and give 2 mol of water.

{{< figura src="camino-en.svg" alt="Steps of a problem: the data (mass, volume of gas, volume of solution or particles of A) is converted to moles of A; the mole ratio gives moles of B; and from moles of B to what is asked" ancho="620" >}}

{{< caja nota "Steps:" >}}
balance the equation. **1.** Convert the data to moles. **2.** Use the mole ratio (the coefficients). **3.** Convert to the quantity asked for. Then check that the result makes sense.
{{< /caja >}}

- **Purity:** percentage of pure substance in a sample. Only the pure part reacts.
- **Yield:** <span class="nw">\(\dfrac{\text{amount obtained}}{\text{theoretical amount}} \cdot 100\).</span> It is hardly ever 100 %.

{{< caja idea "Limiting reactant:" >}}
the one that runs out first; the calculations are based on it. The other one is the **excess reactant**: some of it is left over. You find it by comparing how much of each reactant is needed with how much there is.
{{< /caja >}}

{{< figura src="limitante-en.png" alt="Before: 6 N2 molecules and 2 O2 molecules. After: 4 NO molecules form and 4 N2 molecules are left over; O2 is the limiting reactant" ancho="420" >}}

## 6. Types of chemical reactions

- **Synthesis,** <span class="nw">\(\ce{A + B -> AB}\):</span> \(\ce{C + O2 -> CO2}\)
- **Decomposition,** <span class="nw">\(\ce{AB -> A + B}\):</span> \(\ce{2 H2O -> 2 H2 + O2}\)
- **Displacement,** <span class="nw">\(\ce{A + BC -> AC + B}\):</span> \(\ce{Zn + 2 HCl -> ZnCl2 + H2}\)
- **Double displacement,** <span class="nw">\(\ce{AB + CD -> AD + CB}\):</span> \(\ce{Pb(NO3)2 + 2 KI -> PbI2 + 2 KNO3}\)
- **Combustion:** a fuel burns with \(\ce{O2}\) and gives \(\ce{CO2}\) and <span class="nw">\(\ce{H2O}\):</span> \(\ce{CH4 + 2 O2 -> CO2 + 2 H2O}\)

**Acid-base (neutralisation):** an acid gives away \(\ce{H+}\) ions and a base accepts them; a salt and water form: <span class="nw">\(\ce{HCl + NaOH -> NaCl + H2O}\).</span> Acidity is measured with **pH**:

{{< figura src="ph-en.svg" alt="pH scale from 0 to 14 with examples: acidic below 7 (battery acid, stomach acid, lemon, vinegar, tomato, coffee), neutral at 7 (pure water) and basic above (egg white, baking soda, antacid, ammonia, soapy water, bleach, drain cleaner)" ancho="620" >}}

**Redox:** there is a **transfer of electrons**. One substance is **oxidised** (loses electrons; it is the **reducing agent**) and another is **reduced** (gains electrons; it is the **oxidising agent**): <span class="nw">\(\ce{2 KBr + Cl2 -> 2 KCl + Br2}\).</span>
