---
title: "Topic 5: Chemical kinetics"
description: "Topic 5 of Chemistry in the 2nd year of Bachillerato: reaction rate, rate equation, orders and units of k, initial-rates method, collision theory, activation energy, factors, catalysts and how it comes up in the PAU in Andalusia."
summary: "How fast a reaction goes: rate equation, activation energy, factors and catalysts, with PAU exam questions."
date: 2026-12-01
weight: 50
tema: 5
materia: ["quimica"]
pdf: "apuntes-cinetica.pdf"
paginas: 14
tags: ["reaction rate", "rate equation", "activation energy", "collision theory", "catalysts"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "Why can petrol sit in a can for years, in contact with air, without burning, and yet burn in an instant with a spark?"
  texto: "Thermodynamics says whether a reaction can happen; kinetics, how fast. To react, molecules must collide with enough energy to get over a barrier, the activation energy. The spark gives a few molecules that energy, and the heat of their combustion gives it to the next ones."
  figura: "apertura-en.svg"
  figura_alt: "Graph of the concentration of a reactant against time at two temperatures: at 35 °C the curve falls much faster than at 25 °C."
  cita:
    texto: "A catalyst is any substance that alters the rate of a chemical reaction without appearing in the end products."
    autor: "Wilhelm Ostwald"
    obra: "definition of 1894 (own translation); Nobel Prize in 1909"
  pau:
    n: 14
    de: 42
    texto: "Andalusian PAU papers since 2020 have a kinetics question: the rate equation and its units, the factors and catalysts."
---

{{< katex >}}

## 5.1 Reaction rate

Some reactions are almost instantaneous, like an explosion or the precipitation of silver chloride; others take years, like the rusting of iron. **Chemical kinetics** studies the rate of reactions, the factors it depends on and the pathway by which they happen.

### Definition

{{< margen nota "Average rate" >}}If the concentration of A falls from 0.50 to 0.30 M in 40 s, the average rate at which A disappears is <span class="nw">\(0.20/40 = 5.0\times 10^{-3}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>{{< /margen >}}

The rate of a reaction measures how much the concentration of reactants or products changes per unit time. Since each substance is used up or formed according to its coefficient, for the reaction

\[
a\,\ce{A} + b\,\ce{B} \longrightarrow c\,\ce{C} + d\,\ce{D}
\]

a single reaction rate is defined by dividing by the coefficients:

{{< formula >}}\begin{aligned} v &= -\frac{1}{a}\frac{\mathrm{d}[\ce{A}]}{\mathrm{d}t} = -\frac{1}{b}\frac{\mathrm{d}[\ce{B}]}{\mathrm{d}t}\\ &= \frac{1}{c}\frac{\mathrm{d}[\ce{C}]}{\mathrm{d}t} = \frac{1}{d}\frac{\mathrm{d}[\ce{D}]}{\mathrm{d}t}\end{aligned}{{< /formula >}}

{{< margen pau >}}Relation between the rates of the substances: P2 d), P7 a), P11 a) and P15 c).{{< /margen >}}

The minus sign makes the rate positive, because the concentration of the reactants decreases. It is measured in mol·L⁻¹·s⁻¹.

{{< figura src="curvas-en.svg" alt="Graph of concentration against time: that of reactant A falls more and more slowly and that of product C rises more and more slowly. A tangent is drawn at one point on the curve for A; its slope is the rate at that instant." ancho="380" pie="At first the reaction is fast; then it slows because there are fewer reactants left. The rate at an instant is the slope of the tangent to the curve." >}}

{{< margen error >}}Thinking the rate is constant during the reaction. It falls as the reactants are used up (except in a zero-order reaction).{{< /margen >}}

The rate is not constant: it is greatest at the start and decreases as the reactants are used up. The **instantaneous rate** is the slope of the concentration–time curve at an instant; the one measured at the start is the **initial rate**.

{{< margen nota "Example 5.1" >}}In <span class="nw">\(\ce{N2 + 3 H2 -> 2 NH3}\),</span> if \(\ce{H2}\) disappears at 0.060 mol·L⁻¹·s⁻¹, the reaction rate is \(0.060/3 = 0.020\) and \(\ce{NH3}\) forms at <span class="nw">\(2 \times 0.020 = 0.040\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>{{< /margen >}}

## 5.2 The rate equation

The rate depends on the concentrations of the reactants. The relationship is found **experimentally** and is called the **rate equation** (or rate law):

{{< formula >}}v = k\,[\ce{A}]^{\alpha}\,[\ce{B}]^{\beta}{{< /formula >}}

- \(\alpha\) and \(\beta\) are the **partial orders** with respect to A and B; their sum, <span class="nw">\(\alpha + \beta\),</span> is the **overall order**. They are usually small whole numbers (0, 1, 2) and **need not match the coefficients** in the chemical equation.
- \(k\) is the **rate constant**. It does not depend on the concentrations, but it does depend on the reaction, the **temperature** and whether there is a **catalyst**.

{{< margen nota "Zero order" >}}If a reaction is zero order with respect to a reactant, its concentration does not affect the rate: <span class="nw">\([\ce{A}]^0 = 1\).</span>{{< /margen >}}
{{< margen error >}}Writing the rate equation with the coefficients of the balanced equation. It is only right for elementary reactions; in general, the orders are experimental data.{{< /margen >}}
{{< margen pau >}}Rate equation and orders: P1 a) and d), P2 a), P5 a), P8, P9 a), P10 a), P11 c), P15 a), P16 a), P17 a) and P18 b).{{< /margen >}}

For example, for \(\ce{2 NO(g) + 2 H2(g) -> N2(g) + 2 H2O(g)}\) it has been measured that <span class="nw">\(v = k\,[\ce{NO}]^2\,[\ce{H2}]\):</span> the order with respect to \(\ce{H2}\) is 1, although its coefficient is 2.

### The units of k

{{< margen pau >}}Units of <span class="nw">\(k\):</span> P2 b), P5 b), P8 c), P9 b), P13, P14 a), P15 b) and P17 b).{{< /margen >}}

The rate is always measured in mol·L⁻¹·s⁻¹, so the units of \(k\) depend on the overall order. They are found by solving for <span class="nw">\(k = v / ([\ce{A}]^{\alpha}[\ce{B}]^{\beta})\):</span>

| Overall order | Example | Units of \(k\) |
| :---: | :--- | :--- |
| 0 | \(v = k\) | mol·L⁻¹·s⁻¹ |
| 1 | \(v = k\,[\ce{A}]\) | s⁻¹ |
| 2 | \(v = k\,[\ce{A}]^2\) or \(v = k\,[\ce{A}][\ce{B}]\) | L·mol⁻¹·s⁻¹ |
| 3 | \(v = k\,[\ce{A}]^2[\ce{B}]\) | L²·mol⁻²·s⁻¹ |

{{< margen >}}In reactions between gases, reducing the volume (or increasing the pressure) increases the concentrations of all the gases at once.{{< /margen >}}

{{< resuelto "5.2" "Using the rate equation" >}}
The reaction \(\ce{2 NO(g) + O2(g) -> 2 NO2(g)}\) has the rate equation <span class="nw">\(v = k\,[\ce{NO}]^2[\ce{O2}]\),</span> with \(k = 7.1\times 10^{3}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}\) at a certain temperature. *a)* Work out the rate when \([\ce{NO}] = 0.010\ \mathrm{M}\) and <span class="nw">\([\ce{O2}] = 0.020\ \mathrm{M}\).</span> *b)* How does the rate change if the volume of the container is halved?
<!-- resolucion -->
*a)* \(v\) \(= 7.1\times 10^{3} \times (0.010)^2 \times 0.020\) <span class="nw">\(= 1.4\times 10^{-2}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span>

*b)* Halving the volume doubles both concentrations:

\[
v' = k\,(2[\ce{NO}])^2\,(2[\ce{O2}]) = 2^2 \times 2 \times v = 8v
\]

The rate is multiplied by 8.
{{< /resuelto >}}

### The initial-rates method

To find the orders, several experiments are done changing the concentration of only one reactant at a time and measuring the initial rate. If doubling [A] doubles the rate, the order with respect to A is 1; if it quadruples, 2; if it does not change, 0.

{{< resuelto "5.3" "Finding the rate equation" >}}
For the reaction \(\ce{A + B -> C}\) the following initial rates have been measured. Find the rate equation and the value of <span class="nw">\(k\).</span>

| Experiment | \([\ce{A}]_0\) (M) | \([\ce{B}]_0\) (M) | \(v_0\) (mol·L⁻¹·s⁻¹) |
| :---: | :---: | :---: | :---: |
| 1 | 0.10 | 0.10 | \(2.0\times 10^{-3}\) |
| 2 | 0.20 | 0.10 | \(8.0\times 10^{-3}\) |
| 3 | 0.10 | 0.20 | \(4.0\times 10^{-3}\) |
<!-- resolucion -->
From 1 to 2, [A] is doubled with [B] constant and the rate is multiplied by <span class="nw">\(4 = 2^2\):</span> order 2 with respect to A. From 1 to 3, [B] is doubled and the rate doubles: order 1 with respect to B. So <span class="nw">\(v = k\,[\ce{A}]^2[\ce{B}]\),</span> overall order 3. With experiment 1:

\[
k = \frac{v}{[\ce{A}]^2[\ce{B}]} = \frac{2.0\times 10^{-3}}{(0.10)^2 \times 0.10} = 2.0\ \mathrm{L^2\,mol^{-2}\,s^{-1}}
\]
{{< /resuelto >}}

### Reaction mechanisms

{{< margen nota "Molecularity" >}}The number of particles that collide in an elementary step. It is almost always 1 or 2: three particles colliding at once is very unlikely.{{< /margen >}}

Most reactions do not happen in a single step, but in a series of **elementary steps**, which make up the **mechanism** of the reaction. In an elementary step, the orders do match the coefficients. If one step is much slower than the others, it is the **rate-determining step**: the rate of the overall reaction is the rate of that step.

{{< margen pau >}}Elementary reactions: P1 and P17.{{< /margen >}}

So, if the question says a reaction is **elementary**, its rate equation is written with the coefficients: for the elementary step <span class="nw">\(\ce{CO + Cl2 -> COCl2}\),</span> <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}]\).</span>

## 5.3 Collision theory and activation energy

### Collision theory

For two molecules to react they must **collide**. But in a gas there are billions of collisions per second, and if every one led to a reaction, all reactions would be instantaneous. Only **effective collisions** meet two conditions:

- The molecules collide with **enough energy** to break the bonds: equal to or greater than the **activation energy**, <span class="nw">\(E_a\).</span>
- They collide with the **right orientation**, so that the atoms that need to join come into contact.

### The activated complex

{{< margen nota "Transition state theory" >}}It explains the reaction through the activated complex, an unstable species with bonds half broken and half formed, which lasts an instant.{{< /margen >}}

During an effective collision a maximum-energy grouping forms, the **activated complex**, which can break up to give the products or go back to the reactants. The activation energy is the energy difference between the activated complex and the reactants: it is the **barrier** to be overcome.

{{< figura src="perfil-en.svg" alt="Energy profile of an exothermic reaction: the curve rises from the reactants to a maximum, the activated complex, and falls to the products, lower than the reactants. Ea (from reactants to maximum), Ea' (from products to maximum) and ΔH are marked." ancho="340" pie="Energy profile of an exothermic reaction. The higher the barrier, \(E_a\), the slower the reaction." >}}

{{< margen pau >}}Forward and reverse activation energies: P21 b).{{< /margen >}}

The reverse reaction also has to pass through the activated complex. The two activation energies and the enthalpy are related:

{{< formula >}}\Delta H = E_a - E_a'{{< /formula >}}

In an exothermic reaction, the reverse activation energy is greater than the forward one; in an endothermic one, smaller. For example (example 5.4 in the PDF), if \(E_a = 120\ \mathrm{kJ\,mol^{-1}}\) and <span class="nw">\(\Delta H = -40\ \mathrm{kJ\,mol^{-1}}\),</span> <span class="nw">\(E_a' = E_a - \Delta H = 160\ \mathrm{kJ\,mol^{-1}}\):</span> from the products, the barrier is 40 kJ higher.

{{< margen error >}}Linking the rate to <span class="nw">\(\Delta H\).</span> A very exothermic reaction can be extremely slow if its activation energy is high: the rate depends on the barrier, not on the difference between reactants and products.{{< /margen >}}

**Rate and spontaneity.** Thermodynamics and kinetics answer different questions. The combustion of petrol is very spontaneous <span class="nw">\((\Delta G \ll 0)\),</span> but its activation energy is high and, without a spark, it does not happen at any noticeable rate.

## 5.4 Factors that affect the rate

{{< margen pau >}}Factors: P5 c), P7 b), P9 c), P10 c), P14 c), P16 b), P18 c) and P19 c) and d).{{< /margen >}}

All the factors are explained by collision theory: they increase the rate if they increase the number of effective collisions per second.

### Nature of the reactants

Reactions in which few bonds, or weak bonds, are broken are fast: reactions between ions in solution (precipitations, neutralisations) are almost instantaneous. Those that require many covalent bonds to be broken, like those of organic substances, tend to be slow.

### Concentration and pressure

Increasing the concentration of the reactants puts more particles in each unit of volume and gives more collisions per second; the rate equation says by how much. In gases, increasing the pressure by reducing the volume raises the concentrations and, with them, the rate (unless the reaction is zero order).

### Temperature

{{< margen >}}As a rough guide, in many reactions the rate doubles or triples for a 10 °C rise in temperature.{{< /margen >}}

Raising the temperature increases the rate a lot. The molecules move faster and collide more often, but, above all, the **fraction of molecules with energy equal to or greater than \(E_a\)** increases greatly.

{{< figura src="maxwell-en.svg" alt="Two curves of the energy distribution of molecules: at T1 the curve is taller and narrower; at T2, higher than T1, lower and spread towards high energies. Above the activation energy, the area under the T2 curve is much larger." ancho="360" pie="Energy distribution of molecules at two temperatures. At the higher temperature, the fraction of molecules with energy above \(E_a\) (shaded area) is much larger." >}}

{{< margen nota "Arrhenius, 1889" >}}Svante Arrhenius, a Swedish chemist, found this equation empirically. \(A\) is the frequency factor, related to the number of collisions and their orientation.{{< /margen >}}

The rate constant increases with temperature according to the **Arrhenius equation**:

{{< formula >}}k = A\,e^{-E_a/RT}{{< /formula >}}

The **higher** the temperature and the **lower** the activation energy, the greater <span class="nw">\(k\).</span>

{{< ampliacion "How much faster with temperature" >}}
For a reaction with <span class="nw">\(E_a = 50\ \mathrm{kJ\,mol^{-1}}\),</span> going from 25 °C to 35 °C:

\[
\begin{aligned}
\frac{k_{308}}{k_{298}} &= e^{\frac{E_a}{R}\left(\frac{1}{298} - \frac{1}{308}\right)}\\
&= e^{\frac{50\,000}{8.31}\times 1.09\times 10^{-4}} = e^{0.66} \approx 1.9
\end{aligned}
\]

The rate almost doubles with only 10 °C more. That is why food keeps much longer in the fridge, and longer still in the freezer.
{{< /ampliacion >}}

### Surface area

In reactions involving a solid, only the particles on its surface react. The more finely divided the solid, the larger the surface area and the faster the reaction: a lump of iron rusts over months, but fine iron powder burns in air; kindling catches fire before a log.

### Catalysts

Catalysts increase the rate without being used up. Because they are so important, we study them separately.

{{< resuelto "5.5" "An effervescent tablet" >}}
Explain why an effervescent tablet dissolves sooner if it is crushed and if the water is hot.
<!-- resolucion -->
Crushing it increases the surface area in contact with the water: more particles are exposed and there are more collisions per second. Heating the water makes the particles move faster and, above all, increases the fraction of collisions with enough energy to overcome the activation energy. Both factors increase the number of effective collisions.
{{< /resuelto >}}

## 5.5 Catalysts

{{< margen pau >}}Catalysts: P3 d), P17 c), P19 b), P20 c), P21 c) and P22.{{< /margen >}}

A **catalyst** is a substance that increases the rate of a reaction without being used up: it is recovered unchanged at the end. It works by providing an **alternative pathway** (a different mechanism) with a **lower activation energy**.

{{< figura src="catalizador-en.svg" alt="Two energy profiles for the same reaction: uncatalysed, with a high maximum; catalysed, dashed, with a lower maximum. Reactants and products are at the same height in both, so ΔH is unchanged." ancho="340" pie="A catalyst lowers the activation-energy barrier. It does not change the energy of the reactants or of the products, and so it does not change \(\Delta H\) either." >}}

{{< clave "What a catalyst does and does not do" >}}
**It does**: lower the activation energy and increase the rate; it lowers the barrier of the forward and reverse reactions equally, so it speeds up both.

**It does not**: get used up, change \(\Delta H\) or <span class="nw">\(\Delta G\),</span> make a non-spontaneous reaction spontaneous or shift the position of equilibrium (it only makes it reached sooner).
{{< /clave >}}

{{< margen error >}}Saying a catalyst “supplies energy” or “lowers the enthalpy”. It only changes the pathway of the reaction.{{< /margen >}}

**Inhibitors.** Some substances decrease the rate of a reaction: they are inhibitors. They are used, for example, as food preservatives or as corrosion inhibitors.

### Types of catalyst and applications

- **Homogeneous**: in the same phase as the reactants, usually in solution (the acids that catalyse esterification).
- **Heterogeneous**: in another phase, almost always a solid on whose surface the reactants are adsorbed. They are the most used in industry: iron in the synthesis of ammonia (Haber–Bosch process); vanadium(V) oxide, <span class="nw">\(\ce{V2O5}\),</span> in making sulfuric acid (contact process); platinum, palladium and rhodium in car catalytic converters, which turn <span class="nw">\(\ce{CO}\),</span> nitrogen oxides and unburnt hydrocarbons into <span class="nw">\(\ce{CO2}\),</span> \(\ce{N2}\) and <span class="nw">\(\ce{H2O}\);</span> nickel in hydrogenating vegetable oils to make margarine.
- **Biological**: **enzymes**, proteins that catalyse the reactions of living things with enormous efficiency and selectivity. Each enzyme acts on a particular substance, its substrate.

{{< margen >}}Thanks to iron, ammonia synthesis is carried out at about 450 °C. At that temperature the equilibrium is less favourable than when cold, but without a catalyst the reaction would be too slow (topic 6).{{< /margen >}}

In industry, the catalyst allows lower temperatures to be used, saving energy and giving more product when a high temperature would harm the equilibrium.

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF (those from 2020–2026 and a selection of the very similar ones from 2012–2019), with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Question 2B" >}}
Given the elementary equation <span class="nw">\(\ce{CO + Cl2 -> COCl2}\),</span> justify whether the following statements are true or false: *a)* Its rate equation is <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}][\ce{COCl2}]\).</span> *b)* The reaction rate changes as the reaction proceeds. *c)* The constant \(k\) does not depend on temperature. *d)* If the concentration of \(\ce{Cl2}\) is doubled, the rate doubles.
<!-- solucion -->
*a)* False: since it is elementary, <span class="nw">\(v = k\,[\ce{CO}][\ce{Cl2}]\);</span> the products do not appear. *b)* True: it falls as the reactants are used up. *c)* False: it increases with temperature (Arrhenius). *d)* True: the order with respect to \(\ce{Cl2}\) is 1.
{{< /pau >}}

{{< pau n="3" ref="June 2025 · Reserve 2" apartado="Question 2B" >}}
The reaction \(\ce{A + 2 B -> C}\) is first order with respect to each reactant. When the concentration of A is 0.2 M and that of B is 0.8 M, the rate of formation of C is <span class="nw">\(5.6\times 10^{-1}\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *a)* Find the rate constant. *b)* What will the rate be when \([\ce{A}] = 0.1\ \mathrm{mol\,L^{-1}}\) and \([\ce{B}] = 0.4\ \mathrm{mol\,L^{-1}}\)? *c)* What is the overall order of the reaction? *d)* Reason how adding a catalyst would affect the reaction rate.
<!-- solucion -->
*a)* The coefficient of C is 1, so <span class="nw">\(v = 0.56\):</span> <span class="nw">\(k = 0.56/(0.2 \times 0.8) = 3.5\ \mathrm{L\,mol^{-1}\,s^{-1}}\).</span> *b)* <span class="nw">\(v = 3.5 \times 0.1 \times 0.4 = 0.14\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *c)* 2. *d)* It would increase it: it lowers the activation energy and increases <span class="nw">\(k\).</span>
{{< /pau >}}

{{< pau n="10" ref="June 2021 · Reserve" apartado="Question B2" >}}
For the reaction <span class="nw">\(\ce{2 NO(g) + 2 H2(g) -> N2(g) + 2 H2O(g)}\),</span> the experimentally determined rate equation is <span class="nw">\(v = k\,[\ce{NO}]^2\,[\ce{H2}]\).</span> *a)* What are the partial orders of reaction? And the overall order? *b)* If the rate constant for this reaction at 1000 K is <span class="nw">\(6.0\times 10^{4}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}\),</span> work out the reaction rate when \([\ce{NO}] = 0.015\ \mathrm{M}\) and <span class="nw">\([\ce{H2}] = 0.035\ \mathrm{M}\).</span> *c)* How will an increase in pressure affect the reaction rate, at constant temperature? Justify your answer.
<!-- solucion -->
*a)* 2 with respect to NO and 1 with respect to <span class="nw">\(\ce{H2}\);</span> overall order 3. *b)* \(v\) \(= 6.0\times 10^{4} \times (0.015)^2 \times 0.035\) <span class="nw">\(= 0.47\ \mathrm{mol\,L^{-1}\,s^{-1}}\).</span> *c)* It increases: raising the pressure raises the concentrations of the gases.
{{< /pau >}}

{{< pau n="19" ref="July 2026 · Reserve 1" apartado="Question 2B" >}}
State, with reasons, whether the following statements are true or false: *a)* The value of the activation energy does not affect the rate constant. *b)* Adding a catalyst affects the forward reaction but not the reverse one. *c)* Powdered aluminium burns faster than a piece of aluminium. *d)* How long frozen food keeps depends on the temperature of the freezer.
<!-- solucion -->
*a)* False: by the Arrhenius equation, the higher <span class="nw">\(E_a\),</span> the smaller <span class="nw">\(k\).</span> *b)* False: it lowers both barriers equally and speeds up both reactions. *c)* True: larger surface area. *d)* True: at lower temperature, decomposition reactions are slower.
{{< /pau >}}

{{< pau n="21" ref="2012 · Model paper 3" apartado="Option B, question 3" >}}
For an endothermic reaction: *a)* Draw the enthalpy diagram of the reaction. *b)* Which is greater, the forward or the reverse activation energy? *c)* How will adding a catalyst affect the diagram?
<!-- solucion -->
*a)* As in the figure in section 5.3, but with the products above the reactants. *b)* The forward one: <span class="nw">\(E_a = E_a' + \Delta H\),</span> with <span class="nw">\(\Delta H > 0\).</span> *c)* It lowers the maximum (and with it both activation energies); \(\Delta H\) does not change.
{{< /pau >}}

All 22 PAU questions, 14 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Rate**

\(v = -\frac{1}{a}\frac{\mathrm{d}[\ce{A}]}{\mathrm{d}t} = \frac{1}{c}\frac{\mathrm{d}[\ce{C}]}{\mathrm{d}t}\) (mol·L⁻¹·s⁻¹). It falls as the reactants are used up.

**Rate equation**

<span class="nw">\(v = k\,[\ce{A}]^{\alpha}[\ce{B}]^{\beta}\):</span> experimental orders (equal to the coefficients only for elementary reactions).

Units of <span class="nw">\(k\):</span> order 1, s⁻¹ · order 2, L·mol⁻¹·s⁻¹ · order 3, L²·mol⁻²·s⁻¹

Initial rates: doubling [A] → ×2 (order 1), ×4 (order 2), same (order 0).

**Activation energy**

Effective collisions: energy ≥ \(E_a\) and the right orientation. <span class="nw">\(\Delta H = E_a - E_a'\).</span>
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Arrhenius</p><p><span class="nw">\(k = A\,e^{-E_a/RT}\):</span> higher \(T\) or lower <span class="nw">\(E_a\),</span> larger <span class="nw">\(k\).</span></p></div>

**Factors**

Nature · concentration and pressure · temperature · surface area · catalysts.

**Catalysts**

Alternative pathway with lower <span class="nw">\(E_a\).</span> They speed up the forward and reverse reactions. They do not change <span class="nw">\(\Delta H\),</span> \(\Delta G\) or the equilibrium. Homogeneous, heterogeneous and enzymes.

**Ideas that often come up**

- Orders are not the coefficients (except in elementary reactions).
- \(k\) depends on \(T\) and the catalyst, not on concentrations.
- A spontaneous reaction can be extremely slow.
- Halving the volume doubles all the concentrations.
{{< /resumen >}}
