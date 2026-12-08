---
title: "Topic 6: Chemical equilibrium"
description: "Topic 6 of Chemistry in the 2nd year of Bachillerato: dynamic equilibrium, equilibrium constants Kc and Kp, reaction quotient, degree of dissociation, heterogeneous equilibria, Le Chatelier's principle, solubility product, precipitation, common ion and how it comes up in the PAU in Andalusia."
summary: "Why a reaction doesn't go to completion and how to shift it: Kc and Kp, degree of dissociation, Le Chatelier and solubility equilibria, with PAU exam problems."
date: 2026-12-01
weight: 60
tema: 6
materia: ["quimica"]
pdf: "apuntes-equilibrio.pdf"
paginas: 19
tags: ["chemical equilibrium", "equilibrium constant", "Le Chatelier", "degree of dissociation", "solubility product"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "If a reaction is left long enough, why aren't the reactants used up completely?"
  texto: "Because the products also react with each other and form the reactants again. A moment comes when both reactions run at the same rate and the concentrations stop changing: the system is at equilibrium. The equilibrium constant tells you where it stops, and Le Chatelier's principle, how to shift it to get more product."
  figura: "apertura-en.svg"
  figura_alt: "Graph of concentration against time: that of the reactants falls and that of the products rises until both level off. From then on, in a shaded band, the system is at equilibrium."
  cita:
    texto: "Every system in chemical equilibrium undergoes, when one of the factors that determine it is changed, a shift in such a direction that, if it occurred alone, it would produce a change of opposite sign in the factor concerned."
    autor: "Henry Le Chatelier"
    obra: "1884 (own translation)"
  pau:
    n: 41
    de: 42
    texto: "Andalusian PAU papers since 2020 have some question on this topic. Until 2024 there were nearly always two problems, one on a gas equilibrium and another on solubility."
---

{{< katex >}}

## 6.1 Chemical equilibrium

So far we have treated reactions as if they finished when one reactant runs out. Many do not: they are **reversible**. As the products form, they react with each other and regenerate the reactants:

\[
\ce{H2(g) + I2(g) <=> 2 HI(g)}
\]

{{< margen nota "The double arrow" >}}\(\ce{<=>}\) means the reaction takes place in both directions. The one going to the right is called the forward reaction, and the one going to the left, the reverse reaction.{{< /margen >}}

At first there are only reactants and the forward reaction is fast. As they are used up, it slows down; at the same time, as products form, the reverse reaction speeds up. A moment comes when the two rates are equal: from then on the concentrations no longer change. **Chemical equilibrium** has been reached.

{{< figura src="velocidades-en.svg" alt="Graph of rate against time: the rate of the forward reaction starts high and falls; that of the reverse reaction starts at zero and rises. The two curves meet and from then on, marked with a dashed line, they are equal: that is equilibrium." ancho="360" pie="The rate of the forward reaction falls and that of the reverse reaction rises until they are equal." >}}

{{< clave "A dynamic equilibrium" >}}
At equilibrium the reaction **does not stop**: the forward and reverse reactions keep going, at the same rate. That is why the concentrations stay constant, although they need not be equal to each other.
{{< /clave >}}

{{< margen pau >}}Equilibrium is dynamic: P7 c).{{< /margen >}}

The same equilibrium is reached starting from the reactants or from the products: if pure \(\ce{HI}\) is heated in a closed container, part of it decomposes until the same proportions are reached.

## 6.2 The equilibrium constant

### The law of mass action

{{< margen nota "Guldberg and Waage, 1864" >}}The Norwegians Cato Guldberg and Peter Waage stated the law of mass action while studying esterification.{{< /margen >}}

For a reversible reaction at equilibrium

\[
a\,\ce{A} + b\,\ce{B} \ce{<=>} c\,\ce{C} + d\,\ce{D}
\]

it holds, at a given temperature, that

{{< formula >}}K_c = \frac{[\ce{C}]^c\,[\ce{D}]^d}{[\ce{A}]^a\,[\ce{B}]^b}{{< /formula >}}

where the concentrations (in mol·L⁻¹) are those at equilibrium. \(K_c\) is the **equilibrium constant** in terms of concentrations. Here the exponents *are* the coefficients of the balanced equation.

{{< margen error >}}Confusing the equilibrium constant with the rate equation. In \(K_c\) the exponents are always the coefficients; in the rate equation, the experimental orders.{{< /margen >}}

- \(K_c\) **depends only on temperature**. It does not change with the initial concentrations, the pressure or the presence of a catalyst.
- If \(K_c\) is very **large**, at equilibrium there are mostly products: the reaction lies far to the right. If it is very **small**, there are hardly any products.
- If the equation is reversed, the constant becomes <span class="nw">\(1/K_c\);</span> if the coefficients are multiplied by <span class="nw">\(n\),</span> the constant is raised to the power <span class="nw">\(n\).</span>

{{< margen >}}\(K_c\) is usually written without units. If the question asks for them, they come from mol·L⁻¹ raised to <span class="nw">\(\Delta n\).</span>{{< /margen >}}

**Equilibria in solution.** The same law applies to reactions in aqueous solution, such as <span class="nw">\(\ce{Fe^{3+}(aq) + SCN^-(aq) <=> FeSCN^{2+}(aq)}\),</span> whose constant is <span class="nw">\(K_c = [\ce{FeSCN^{2+}}]/([\ce{Fe^{3+}}][\ce{SCN-}])\).</span> Water, the solvent, does not appear.

### The reaction quotient

If the concentrations are not the equilibrium ones, the same expression is called the **reaction quotient**, <span class="nw">\(Q\).</span> Comparing it with \(K_c\) tells you which way the system will move:

{{< margen pau >}}Reaction quotient: P10 a).{{< /margen >}}

- <span class="nw">\(Q < K_c\):</span> there are too few products; the reaction moves **to the right**.
- <span class="nw">\(Q > K_c\):</span> there are too many products; it moves **to the left**.
- <span class="nw">\(Q = K_c\):</span> the system is at equilibrium.

{{< margen nota "Example 6.1" >}}For <span class="nw">\(\ce{H2 + I2 <=> 2 HI}\),</span> \(K_c = 50\) at 448 °C. With 0.10 mol of <span class="nw">\(\ce{H2}\),</span> 0.10 of \(\ce{I2}\) and 0.50 of \(\ce{HI}\) in 1 L, <span class="nw">\(Q = 0.50^2/(0.10 \cdot 0.10) = 25 < K_c\):</span> more \(\ce{HI}\) will form until the quotient equals 50.{{< /margen >}}

## 6.3 Equilibrium calculations

### The equilibrium table

{{< margen pau >}}Equilibrium problems: P10 to P16.{{< /margen >}}

Almost every problem is solved the same way: under the equation you write a table with the **initial** amounts (or concentrations), what **changes** according to the stoichiometry and what is there at **equilibrium**. What reacts is called <span class="nw">\(x\),</span> with the coefficients in front.

{{< resuelto "6.2" "Equilibrium concentrations" >}}
1.0 mol of \(\ce{H2}\) and 1.0 mol of \(\ce{I2}\) are put in a 2 L container at 448 °C <span class="nw">(\(K_c = 50\)).</span> Calculate the equilibrium concentrations.
<!-- resolucion -->
The initial concentrations are 0.50 M. If \(x\) mol·L⁻¹ of \(\ce{H2}\) react:

|  | \(\ce{H2}\) | \(\ce{I2}\) | \(\ce{2 HI}\) |
| :--- | :---: | :---: | :---: |
| Initial (M) | 0.50 | 0.50 | 0 |
| Change | \(-x\) | \(-x\) | \(+2x\) |
| Equilibrium | \(0.50 - x\) | \(0.50 - x\) | \(2x\) |

Both sides are perfect squares, so taking the square root is enough:

\[
50 = \frac{(2x)^2}{(0.50 - x)^2} \;\Rightarrow\; \frac{2x}{0.50 - x} = \sqrt{50} = 7.07 \;\Rightarrow\; x = 0.390\ \mathrm{M}
\]

At equilibrium: \([\ce{HI}] = 0.780\ \mathrm{M}\) and <span class="nw">\([\ce{H2}] = [\ce{I2}] = 0.110\ \mathrm{M}\).</span> Check: <span class="nw">\(0.780^2/0.110^2 \approx 50\).</span>
{{< /resuelto >}}

{{< margen >}}If the two sides are not perfect squares, you have to solve a quadratic equation.{{< /margen >}}

### The degree of dissociation

{{< margen pau >}}Degree of dissociation: P11 b), P12 b), P13 and P15 a).{{< /margen >}}

When a compound dissociates, the **degree of dissociation**, <span class="nw">\(\alpha\),</span> is useful: the fraction of each initial mole that has dissociated (if 20 % dissociates, <span class="nw">\(\alpha = 0.20\)).</span> If there are initially \(c_0\) mol·L⁻¹, \(c_0\alpha\) dissociate and \(c_0(1-\alpha)\) remain.

{{< margen nota "Example 6.3" >}}0.20 mol of \(\ce{COCl2}\) are put in 2 L and 20 % dissociates: <span class="nw">\(\ce{COCl2 <=> CO + Cl2}\).</span> With <span class="nw">\(c_0 = 0.10\ \mathrm{M}\),</span> at equilibrium 0.080 M of \(\ce{COCl2}\) remains and there is 0.020 M of each product: <span class="nw">\(K_c = 0.020^2/0.080 = 5.0\cdot 10^{-3}\).</span>{{< /margen >}}

With the degree of dissociation there is no need to call what reacts <span class="nw">\(x\):</span> it is <span class="nw">\(c_0\alpha\).</span>

## 6.4 Gas equilibria: K<sub>p</sub>

### Partial pressures

{{< margen nota "Dalton's law" >}}The total pressure of a gas mixture is the sum of its partial pressures: <span class="nw">\(p_T = \sum p_i\).</span>{{< /margen >}}

In a gas mixture, the **partial pressure** of each gas is the pressure it would exert if it alone filled the whole container:

{{< formula >}}p_i = \frac{n_i\,R\,T}{V} = c_i\,R\,T \qquad p_i = \chi_i\,p_T{{< /formula >}}

where \(\chi_i = n_i / n_T\) is the mole fraction.

### The constant K<sub>p</sub>

For equilibria between gases the constant can be written with the partial pressures, in atmospheres:

{{< formula >}}K_p = \frac{p_{\ce{C}}^c\,p_{\ce{D}}^d}{p_{\ce{A}}^a\,p_{\ce{B}}^b}{{< /formula >}}

{{< margen pau >}}Relation between \(K_p\) and <span class="nw">\(K_c\):</span> P7 a), P9 a) and almost all the problems P10 to P19.{{< /margen >}}

Substituting \(p_i = c_i RT\) gives the relation between the two constants:

{{< formula >}}K_p = K_c\,(R\,T)^{\Delta n}{{< /formula >}}

where \(\Delta n\) is the change in the number of moles **of gas** (products minus reactants) and <span class="nw">\(R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span> If <span class="nw">\(\Delta n = 0\),</span> <span class="nw">\(K_p = K_c\).</span>

{{< margen nota "Example 6.4" >}}For <span class="nw">\(\ce{COCl2(g) <=> CO(g) + Cl2(g)}\),</span> \(K_c = 5.0\cdot 10^{-3}\) at 600 K. Since <span class="nw">\(\Delta n = 1\),</span> <span class="nw">\(K_p = K_c\,RT\)</span> <span class="nw">\(= 5.0\cdot 10^{-3} \cdot 0.082 \cdot 600 = 0.246\).</span> Temperature always in kelvin.{{< /margen >}}

### Problems with the total pressure

Many problems give the total pressure at equilibrium. Since pressure is proportional to the number of moles of gas, it can be used to work out how much has reacted. With the degree of dissociation, for <span class="nw">\(\ce{A(g) <=> B(g) + C(g)}\):</span>

|  | \(\ce{A}\) | \(\ce{B}\) | \(\ce{C}\) | Total |
| :--- | :---: | :---: | :---: | :---: |
| Moles at equilibrium | \(n_0(1-\alpha)\) | \(n_0\alpha\) | \(n_0\alpha\) | \(n_0(1+\alpha)\) |
| Mole fraction | \(\dfrac{1-\alpha}{1+\alpha}\) | \(\dfrac{\alpha}{1+\alpha}\) | \(\dfrac{\alpha}{1+\alpha}\) | 1 |

{{< resuelto "6.5" "K<sub>p</sub> from the total pressure" >}}
At 600 K and a total pressure of 2.0 atm, \(\ce{COCl2}\) is 20 % dissociated. Calculate <span class="nw">\(K_p\).</span>
<!-- resolucion -->
With the mole fractions from the table and <span class="nw">\(\alpha = 0.20\):</span>

\[
K_p = \frac{p_{\ce{CO}}\,p_{\ce{Cl2}}}{p_{\ce{COCl2}}} = \frac{\left(\frac{\alpha}{1+\alpha}\,p_T\right)^2}{\frac{1-\alpha}{1+\alpha}\,p_T} = \frac{\alpha^2\,p_T}{1-\alpha^2}
\]

\[
K_p = \frac{0.04 \cdot 2.0}{0.96} = 0.083
\]
{{< /resuelto >}}

## 6.5 Heterogeneous equilibria

{{< margen pau >}}Heterogeneous equilibria: P2, P6, P9 c) and P17 to P19.{{< /margen >}}

In a **heterogeneous equilibrium** substances in different phases take part, for example solids and gases:

\[
\ce{CaCO3(s) <=> CaO(s) + CO2(g)}
\]

The concentration of a pure solid or liquid is constant (it depends only on its density), so **pure solids and liquids do not appear in the constant**:

\[
K_c = [\ce{CO2}] \qquad K_p = p_{\ce{CO2}}
\]

{{< margen error >}}Including solids in \(K_c\) or in <span class="nw">\(\Delta n\).</span> In the relation \(K_p = K_c(RT)^{\Delta n}\) only moles of gas count.{{< /margen >}}

At a given temperature, the pressure of \(\ce{CO2}\) in equilibrium with the carbonate is always the same, whether there is a lot of solid or a little, as long as some of each remains.

{{< resuelto "6.6" "Decomposition of ammonium hydrogen sulfide" >}}
For <span class="nw">\(\ce{NH4HS(s) <=> NH3(g) + H2S(g)}\),</span> \(K_p = 0.11\) at 25 °C. If \(\ce{NH4HS}\) is placed in an empty container, what is the total pressure at equilibrium? Calculate <span class="nw">\(K_c\).</span>
<!-- resolucion -->
Both gases form mole for mole, so <span class="nw">\(p_{\ce{NH3}} = p_{\ce{H2S}} = p\):</span>

\[
K_p = p^2 = 0.11 \;\Rightarrow\; p = 0.33\ \mathrm{atm} \qquad p_T = 2p = 0.66\ \mathrm{atm}
\]

With <span class="nw">\(\Delta n = 2\):</span> \(K_c = K_p / (RT)^2\) <span class="nw">\(= 0.11 / (0.082 \cdot 298)^2 = 1.8\cdot 10^{-4}\).</span>
{{< /resuelto >}}

## 6.6 Le Chatelier's principle

{{< clave "Le Chatelier's principle" >}}
If one of the factors that determine a system at equilibrium (concentration, pressure or temperature) is changed, the system shifts in the direction that counteracts that change, until a new equilibrium is reached.
{{< /clave >}}

{{< margen pau >}}Le Chatelier: P1 to P6, P8, P9 b) and c).{{< /margen >}}

### Changes in concentration

If a reactant is **added** or a product is **removed**, the equilibrium shifts to the right, using up part of what was added or replacing what was removed. The opposite happens if a product is added or a reactant removed. \(K_c\) does not change: the system readjusts until the quotient is equal to \(K_c\) again.

{{< figura src="lechatelier-en.svg" alt="Graph of concentrations against time for H2, I2 and HI at equilibrium. At one instant, marked with a dashed line, the concentration of H2 jumps up; afterwards it falls slightly, that of I2 falls and that of HI rises, until all three are constant again." ancho="390" pie="When \(\ce{H2}\) is added to the equilibrium \(\ce{H2 + I2 <=> 2 HI}\), part of the added \(\ce{H2}\) reacts with \(\ce{I2}\) and more \(\ce{HI}\) forms, until a new equilibrium is reached." >}}

### Changes in pressure or volume

{{< margen >}}In a heterogeneous equilibrium only moles of gas count: in <span class="nw">\(\ce{3 Fe(s) + 4 H2O(g) <=> Fe3O4(s) + 4 H2(g)}\),</span> <span class="nw">\(\Delta n = 0\).</span>{{< /margen >}}

When the **volume is reduced** (the pressure increased) at constant temperature, the equilibrium shifts towards the side with **fewer moles of gas**, because that lowers the pressure. When the volume is increased, towards the side with more. If both sides have the same number of moles of gas <span class="nw">(\(\Delta n = 0\)),</span> it does not shift.

{{< margen error >}}Thinking that adding an inert gas at constant volume shifts the equilibrium. It raises the total pressure, but not the partial pressures or the concentrations of the reacting gases: nothing happens.{{< /margen >}}

**Inert gas.** If a gas that does not react (helium, argon) is added at constant volume, the concentrations do not change and the equilibrium does not shift.

### Changes in temperature

This is the only factor that **changes the value of the constant**. When the **temperature is raised**, the equilibrium shifts in the **endothermic** direction, which absorbs heat; on cooling, in the exothermic direction.

- Endothermic forward reaction <span class="nw">(\(\Delta H > 0\)):</span> on heating, \(K\) increases and more products form.
- Exothermic forward reaction <span class="nw">(\(\Delta H < 0\)):</span> on heating, \(K\) decreases and fewer products form.

### Catalysts

A catalyst speeds up the forward and reverse reactions equally: it makes the equilibrium be reached sooner, but it **does not shift it** or change the constant.

| Change | The equilibrium shifts | Does \(K\) change? |
| :--- | :--- | :---: |
| Add a reactant or remove a product | towards the products | no |
| Add a product or remove a reactant | towards the reactants | no |
| Reduce the volume (higher pressure) | towards fewer moles of gas | no |
| Increase the volume (lower pressure) | towards more moles of gas | no |
| Heat | in the endothermic direction | yes |
| Cool | in the exothermic direction | yes |
| Catalyst, or inert gas at constant \(V\) | no shift | no |

{{< resuelto "6.7" "The contact process" >}}
Sulfuric acid is made by oxidising <span class="nw">\(\ce{SO2}\):</span> <span class="nw">\(\ce{2 SO2(g) + O2(g) <=> 2 SO3(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> Explain which conditions favour the formation of <span class="nw">\(\ce{SO3}\).</span>
<!-- resolucion -->
*Temperature*: the forward reaction is exothermic, so the yield is higher at low temperature. *Pressure*: it goes from 3 to 2 moles of gas; a high pressure shifts it towards <span class="nw">\(\ce{SO3}\).</span> *Concentrations*: an excess of oxygen (air) and removing \(\ce{SO3}\) as it forms also shift the equilibrium to the right. *Catalyst* <span class="nw">(\(\ce{V2O5}\)):</span> it does not change the yield, but it allows working at about 450 °C, a temperature at which the reaction is fast enough.
{{< /resuelto >}}

### Equilibrium and rate in industry

{{< margen nota "Fritz Haber" >}}He received the Nobel Prize in 1918 for the synthesis of ammonia. Today half of the world's fertilisers are made with his process.{{< /margen >}}

In the synthesis of ammonia, <span class="nw">\(\ce{N2(g) + 3 H2(g) <=> 2 NH3(g)}\),</span> with <span class="nw">\(\Delta H < 0\),</span> the equilibrium is favoured by a high pressure (from 4 to 2 moles of gas) and a low temperature. But at low temperature the reaction is extremely slow. The **Haber-Bosch process** strikes a compromise: about 450 °C, pressures of 200 atm or more, an iron catalyst and continuous removal of the ammonia, which is liquefied and separated, while the unreacted \(\ce{N2}\) and \(\ce{H2}\) go back into the reactor.

{{< ampliacion "The equilibrium constant and Gibbs energy" >}}
The equilibrium constant is related to the standard Gibbs energy from topic 4: <span class="nw">\(\Delta G^\circ = -RT\ln K\).</span> If <span class="nw">\(\Delta G^\circ < 0\),</span> \(K > 1\) and products predominate at equilibrium; if <span class="nw">\(\Delta G^\circ > 0\),</span> \(K < 1\) and reactants predominate. That is why a reaction that is "non-spontaneous" under standard conditions still produces some product: what \(\Delta G^\circ\) tells you is which way the equilibrium lies.
{{< /ampliacion >}}

## 6.7 Solubility equilibria

### Solubility and the solubility product

The **solubility**, <span class="nw">\(s\),</span> of a substance is the maximum amount that can dissolve in a given amount of solvent at a given temperature. It is expressed in g·L⁻¹ or in mol·L⁻¹ (molar solubility). A solution containing that amount is **saturated**.

{{< figura src="saturada-en.svg" alt="A beaker with undissolved solid at the bottom and positive and negative ions spread through the solution. Two opposite arrows show the dissolution of the solid and the precipitation of the ions." ancho="310" pie="In a saturated solution, the solid dissolves and the ions precipitate at the same rate: it is a heterogeneous equilibrium." >}}

Sparingly soluble salts, such as silver chloride, split into ions when they dissolve. In the saturated solution a heterogeneous equilibrium is set up between the solid and the ions:

\[
\ce{AgCl(s) <=> Ag^+(aq) + Cl^-(aq)} \qquad K_s = [\ce{Ag+}][\ce{Cl-}]
\]

{{< margen pau >}}Expression for \(K_s\) and relation with <span class="nw">\(s\):</span> P20 a), P21 a) and P23 b).{{< /margen >}}

Its constant is the **solubility product**, <span class="nw">\(K_s\).</span> As in any heterogeneous equilibrium, the solid does not appear. It depends only on temperature.

### Relation between s and K<sub>s</sub>

If \(s\) moles of salt dissolve in one litre, the concentrations of the ions depend on the formula:

| Type | Example | Ions | \(K_s\) |
| :--- | :--- | :--- | :--- |
| AB | \(\ce{AgCl}\) | <span class="nw">\(\ce{Ag+}\):</span> \(s\) · <span class="nw">\(\ce{Cl-}\):</span> \(s\) | \(s^2\) |
| AB₂ | <span class="nw">\(\ce{PbI2}\),</span> \(\ce{Mg(OH)2}\) | <span class="nw">\(\ce{Pb^{2+}}\):</span> \(s\) · <span class="nw">\(\ce{I-}\):</span> \(2s\) | \(4s^3\) |
| A₂B | \(\ce{Ag2CrO4}\) | <span class="nw">\(\ce{Ag+}\):</span> \(2s\) · <span class="nw">\(\ce{CrO4^{2-}}\):</span> \(s\) | \(4s^3\) |
| AB₃ | \(\ce{Al(OH)3}\) | <span class="nw">\(\ce{Al^{3+}}\):</span> \(s\) · <span class="nw">\(\ce{OH-}\):</span> \(3s\) | \(27s^4\) |

{{< margen error >}}Forgetting that the concentration of an ion is \(2s\) or <span class="nw">\(3s\),</span> or not squaring or cubing it. In <span class="nw">\(\ce{PbI2}\),</span> \([\ce{I-}] = 2s\) and \(K_s\) contains <span class="nw">\((2s)^2\).</span>{{< /margen >}}

{{< resuelto "6.8" "Solubility from K<sub>s</sub>" >}}
Calculate the molar solubility of \(\ce{AgCl}\) \((K_s = 1.8\cdot 10^{-10})\) and of \(\ce{Mg(OH)2}\) <span class="nw">\((K_s = 5.6\cdot 10^{-12})\).</span> Which is more soluble?
<!-- resolucion -->
<span class="nw">\(\ce{AgCl}\):</span> <span class="nw">\(s^2 = 1.8\cdot 10^{-10}\),</span> so <span class="nw">\(s = 1.3\cdot 10^{-5}\ \mathrm{M}\).</span>

<span class="nw">\(\ce{Mg(OH)2}\):</span> <span class="nw">\(4s^3 = 5.6\cdot 10^{-12}\),</span> so <span class="nw">\(s = \sqrt[3]{1.4\cdot 10^{-12}} = 1.1\cdot 10^{-4}\ \mathrm{M}\).</span>

Magnesium hydroxide is almost ten times more soluble, even though its \(K_s\) is smaller.
{{< /resuelto >}}

{{< margen >}}Solubilities can only be compared from the \(K_s\) values if the salts are of the same type (both AB, both AB₂…).{{< /margen >}}

## 6.8 Precipitation and the common ion

### Does a precipitate form?

{{< margen pau >}}Predicting precipitation: P21 c) and P25 b).{{< /margen >}}

When two solutions containing the ions of a sparingly soluble salt are mixed, you calculate the **ionic product**, <span class="nw">\(Q\),</span> with the concentrations **after mixing** (each is diluted in the total volume):

- <span class="nw">\(Q > K_s\):</span> the solution is supersaturated and salt **precipitates** until <span class="nw">\(Q = K_s\).</span>
- <span class="nw">\(Q \leq K_s\):</span> no precipitate forms.

{{< resuelto "6.9" "Does silver chloride precipitate?" >}}
50 mL of \(1.0\cdot 10^{-4}\ \mathrm{M}\) \(\ce{AgNO3}\) are mixed with 50 mL of \(1.0\cdot 10^{-4}\ \mathrm{M}\) <span class="nw">\(\ce{NaCl}\).</span> Does a precipitate form? <span class="nw">\(K_s(\ce{AgCl}) = 1.8\cdot 10^{-10}\).</span>
<!-- resolucion -->
On mixing, the volume doubles: <span class="nw">\([\ce{Ag+}] = [\ce{Cl-}] = 5.0\cdot 10^{-5}\ \mathrm{M}\).</span>

\[
Q = [\ce{Ag+}][\ce{Cl-}] = (5.0\cdot 10^{-5})^2 = 2.5\cdot 10^{-9} > K_s
\]

A precipitate of \(\ce{AgCl}\) forms.
{{< /resuelto >}}

{{< margen error >}}Forgetting the dilution: when equal volumes are mixed, the concentrations are halved.{{< /margen >}}

### The common-ion effect

{{< margen pau >}}Common ion: P20 d), P21 b), P22 b), P23 a) and c), P24 b), P26 b), P27 b) and P28 b).{{< /margen >}}

If another soluble salt sharing an ion is added to a saturated solution of a salt (for example, \(\ce{NaCl}\) to a solution of <span class="nw">\(\ce{AgCl}\)),</span> the concentration of that ion rises and, by Le Chatelier's principle, the equilibrium shifts towards the solid: salt precipitates. **Solubility decreases in the presence of a common ion**.

{{< margen nota "Example 6.10" >}}In 0.10 M <span class="nw">\(\ce{NaCl}\),</span> <span class="nw">\([\ce{Cl-}] = 0.10 + s \approx 0.10\ \mathrm{M}\)</span> <span class="nw">(\(s\)</span> is negligible; check it at the end). The solubility of \(\ce{AgCl}\) is <span class="nw">\(s = 1.8\cdot 10^{-10}/0.10 = 1.8\cdot 10^{-9}\ \mathrm{M}\):</span> about ten thousand times less than in pure water.{{< /margen >}}

### The effect of pH on hydroxides

{{< margen pau >}}pH and solubility: P21 d) and P24.{{< /margen >}}

The solubility of a sparingly soluble hydroxide depends on pH. If an acid is added, the \(\ce{H3O+}\) ions neutralise the <span class="nw">\(\ce{OH-}\),</span> its concentration falls and the equilibrium \(\ce{M(OH)2(s) <=> M^{2+}(aq) + 2 OH^-(aq)}\) shifts to the right: the hydroxide **dissolves more at low pH**. If a base is added, \(\ce{OH-}\) is a common ion and the solubility decreases. That is why the \(\ce{Mg(OH)2}\) in antacids dissolves in stomach acid.

**Applications.** Solubility equilibria explain the formation of stalactites and of kidney stones (calcium oxalate), the protection of tooth enamel with fluorides (fluorapatite is less soluble than hydroxyapatite) and the removal of metal ions from water by making them precipitate.

## How the PAU asks it {.pau}

Six of the 28 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Reserve 2" apartado="Question 2A" >}}
The Haber-Bosch process is one of the most efficient for obtaining ammonia, and it is based on the following equilibrium: <span class="nw">\(\ce{3 H2(g) + N2(g) <=> 2 NH3(g)}\),</span> <span class="nw">\(\Delta H^\circ = -46\ \mathrm{kJ\,mol^{-1}}\).</span> Explain whether each of the following changes to the system favours the production of ammonia or not: *a)* A decrease in the volume of the reactor at constant temperature. *b)* Removing ammonia. *c)* Raising the temperature in the reactor. *d)* Increasing the concentration of <span class="nw">\(\ce{H2(g)}\).</span>
<!-- solucion -->
*a)* Yes: the equilibrium shifts towards fewer moles of gas (from 4 to 2). *b)* Yes: it shifts to the right to replace it. *c)* No: the forward reaction is exothermic, so it shifts to the left (and \(K\) decreases). *d)* Yes: it shifts to the right.
{{< /pau >}}

{{< pau n="7" ref="July 2023 · Main exam" apartado="Question B2" >}}
State whether the following statements are true or false, with reasons: *a)* In a reaction between gases of the type <span class="nw">\(\ce{A(g) + 2 B(g) <=> 2 C(g)}\),</span> the values of \(K_c\) and \(K_p\) are equal. *b)* For an endothermic reaction at equilibrium, the amount of products increases when the temperature is raised. *c)* When a reaction mixture reaches equilibrium, the formation of products stops.
<!-- solucion -->
*a)* False: <span class="nw">\(\Delta n = 2 - 3 = -1\),</span> so <span class="nw">\(K_p = K_c\,(RT)^{-1}\).</span> *b)* True: on heating, the equilibrium shifts in the endothermic direction, towards the products. *c)* False: equilibrium is dynamic; the forward and reverse reactions keep going at the same rate.
{{< /pau >}}

{{< pau n="13" ref="July 2024 · Main exam" apartado="Question C1" >}}
0.1 mol of \(\ce{PCl5}\) is put in a closed 0.5 L flask and heated to 525 °C, and 48 % of it dissociates according to the reaction <span class="nw">\(\ce{PCl5(g) <=> PCl3(g) + Cl2(g)}\).</span> Calculate: *a)* The concentrations of the gases at equilibrium and the value of \(K_C\) at that temperature. *b)* The total pressure inside the flask when equilibrium is reached and the value of \(K_P\) at that temperature. Data: <span class="nw">\(R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span>
<!-- solucion -->
*a)* \(c_0 = 0.1/0.5 = 0.20\ \mathrm{M}\) and <span class="nw">\(\alpha = 0.48\):</span> <span class="nw">\([\ce{PCl5}] = 0.20 \cdot 0.52 = 0.104\ \mathrm{M}\);</span> <span class="nw">\([\ce{PCl3}] = [\ce{Cl2}] = 0.20 \cdot 0.48 = 0.096\ \mathrm{M}\).</span> <span class="nw">\(K_C = 0.096^2/0.104 = 0.089\).</span>

*b)* \(n_T = 0.1\,(1 + 0.48) = 0.148\) mol and <span class="nw">\(T = 798\ \mathrm{K}\):</span> <span class="nw">\(p_T = 0.148 \cdot 0.082 \cdot 798/0.5 = 19.4\ \mathrm{atm}\).</span> With <span class="nw">\(\Delta n = 1\):</span> <span class="nw">\(K_P = 0.089 \cdot 0.082 \cdot 798 = 5.8\).</span>
{{< /pau >}}

{{< pau n="19" ref="June 2024 · Reserve" apartado="Question C1" >}}
2 g of \(\ce{CaCO3}\) are put in a 2 L container and heated to 800 °C, and the following equilibrium is set up: <span class="nw">\(\ce{CaCO3(s) <=> CaO(s) + CO2(g)}\).</span> Calculate: *a)* The constants \(K_P\) and \(K_C\) at that temperature if the pressure at equilibrium is 0.236 atm. *b)* The grams of \(\ce{CaCO3}\) and of \(\ce{CaO}\) in the container once equilibrium is reached. Data: relative atomic masses: Ca = 40; O = 16; C = 12; <span class="nw">\(R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span>
<!-- solucion -->
*a)* Only \(\ce{CO2}\) is a gas: <span class="nw">\(K_P = p_{\ce{CO2}} = 0.236\).</span> With \(\Delta n = 1\) and <span class="nw">\(T = 1073\ \mathrm{K}\):</span> <span class="nw">\(K_C = 0.236/(0.082 \cdot 1073) = 2.68\cdot 10^{-3}\).</span>

*b)* Moles of <span class="nw">\(\ce{CO2}\):</span> <span class="nw">\(2.68\cdot 10^{-3} \cdot 2 = 5.36\cdot 10^{-3}\) mol,</span> which are the moles of \(\ce{CaCO3}\) decomposed and of \(\ce{CaO}\) formed. There were 2/100 = 0.020 mol of <span class="nw">\(\ce{CaCO3}\):</span> 0.0146 mol, 1.46 g, remain. There is <span class="nw">\(5.36\cdot 10^{-3} \cdot 56 = 0.30\) g</span> of <span class="nw">\(\ce{CaO}\).</span>
{{< /pau >}}

{{< pau n="21" ref="July 2025 · Main exam" apartado="Question 2B" >}}
The \(K_S\) of \(\ce{Ca(OH)2}\) at 25 °C is <span class="nw">\(5\cdot 10^{-6}\).</span> *a)* From the corresponding equilibrium, write the expression of the solubility product in terms of the molar solubility. *b)* Explain whether the solubility of \(\ce{Ca(OH)2}\) in water will increase when \(\ce{CaCl2}\) is added. *c)* Explain whether \(\ce{Ca(OH)2}\) will precipitate in a solution at 25 °C in which \([\ce{Ca^{2+}}] = 10^{-1}\ \mathrm{M}\) and <span class="nw">\([\ce{OH-}] = 10^{-2}\ \mathrm{M}\).</span> *d)* Explain how the solubility changes when the pH of a \(\ce{Ca(OH)2}\) solution is lowered.
<!-- solucion -->
*a)* <span class="nw">\(\ce{Ca(OH)2(s) <=> Ca^{2+}(aq) + 2 OH^-(aq)}\):</span> <span class="nw">\(K_S = s\,(2s)^2 = 4s^3\).</span> *b)* No: \(\ce{Ca^{2+}}\) is a common ion; the equilibrium shifts towards the solid and the solubility decreases. *c)* <span class="nw">\(Q = 10^{-1} \cdot (10^{-2})^2 = 10^{-5} > K_S\):</span> it precipitates. *d)* It increases: when the pH falls, the \(\ce{H3O+}\) ions neutralise the \(\ce{OH-}\) and the equilibrium shifts to the right.
{{< /pau >}}

{{< pau n="27" ref="June 2023 · Main exam" apartado="Question C2" >}}
At 25 °C, the solubility product constant of \(\ce{PbSO4}\) is <span class="nw">\(K_s = 1.6\cdot 10^{-8}\).</span> Using the corresponding chemical reactions, calculate: *a)* The solubility of \(\ce{PbSO4}\) in water at 25 °C, in mg·L⁻¹. *b)* The maximum mass of \(\ce{PbSO4}\) that can dissolve in 2 L of a 0.01 M aqueous solution of \(\ce{Na2SO4}\) at 25 °C. Data: relative atomic masses: Pb = 207.2; S = 32; O = 16.
<!-- solucion -->
*a)* <span class="nw">\(\ce{PbSO4(s) <=> Pb^{2+}(aq) + SO4^{2-}(aq)}\):</span> <span class="nw">\(K_s = s^2\),</span> <span class="nw">\(s = 1.26\cdot 10^{-4}\ \mathrm{M}\).</span> With \(M = 303.2\) g/mol: <span class="nw">\(0.0384\ \mathrm{g\,L^{-1}} = 38.4\ \mathrm{mg\,L^{-1}}\).</span>

*b)* Common ion: <span class="nw">\([\ce{SO4^{2-}}] \approx 0.01\ \mathrm{M}\),</span> <span class="nw">\(s = 1.6\cdot 10^{-8}/0.01 = 1.6\cdot 10^{-6}\ \mathrm{M}\).</span> In 2 L: <span class="nw">\(3.2\cdot 10^{-6}\) mol</span> <span class="nw">\(\cdot\ 303.2 = 9.7\cdot 10^{-4}\) g,</span> about 0.97 mg.
{{< /pau >}}

All 28 PAU questions, 16 more exercises and the solutions to all of them are in the topic PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Dynamic equilibrium**

The forward and reverse reactions happen at the same rate; the concentrations are constant, not equal.

**Equilibrium constant**

<span class="nw">\(K_c = \frac{[\ce{C}]^c[\ce{D}]^d}{[\ce{A}]^a[\ce{B}]^b}\):</span> exponents = coefficients. Depends only on <span class="nw">\(T\).</span>

Quotient <span class="nw">\(Q\):</span> <span class="nw">\(Q < K\),</span> to the right · <span class="nw">\(Q > K\),</span> to the left.

Reversing the equation: <span class="nw">\(1/K\).</span> Multiplying by <span class="nw">\(n\):</span> <span class="nw">\(K^n\).</span>

**Calculations**

Table: initial · change · equilibrium. Degree of dissociation: \(c_0\alpha\) dissociate, \(c_0(1-\alpha)\) remain.

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Gases</p><p><span class="nw">\(p_i = c_i RT = \chi_i\,p_T\)</span> · <span class="nw">\(K_p = K_c\,(RT)^{\Delta n}\),</span> with \(\Delta n\) in moles of gas.</p></div>
<!-- columna -->
**Heterogeneous equilibria**

Pure solids and liquids do not appear in \(K\) or count in <span class="nw">\(\Delta n\).</span>

**Le Chatelier**

The system counteracts the change. More reactant → right · smaller volume → fewer moles of gas · heating → endothermic direction (and \(K\) changes) · catalyst or inert gas at constant \(V\) → nothing.

**Solubility**

AB: <span class="nw">\(K_s = s^2\)</span> · AB₂ and A₂B: <span class="nw">\(K_s = 4s^3\)</span> · AB₃: <span class="nw">\(K_s = 27s^4\).</span>

Precipitates if <span class="nw">\(Q > K_s\),</span> with the concentrations after mixing.

**Ideas that often come up**

- A common ion lowers the solubility.
- Hydroxides dissolve more at low pH.
- Adding more solid to a saturated solution changes nothing.
- \(K_p\) is smaller than \(K_c\) if \(\Delta n < 0\) (with <span class="nw">\(RT > 1\)).</span>
{{< /resumen >}}
