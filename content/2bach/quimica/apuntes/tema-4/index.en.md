---
title: "Topic 4: Chemical thermodynamics"
description: "Topic 4 of Chemistry in the 2nd year of Bachillerato: the first law, enthalpy, thermochemical equations, Hess’s law, enthalpies of formation and bond energies, entropy, Gibbs energy, spontaneity and how it comes up in the PAU in Andalusia."
summary: "Enthalpy, Hess’s law, entropy and Gibbs energy: when a reaction releases heat and when it is spontaneous, with PAU exam questions."
date: 2026-12-01
weight: 40
tema: 4
materia: ["quimica"]
pdf: "apuntes-termodinamica.pdf"
paginas: 17
tags: ["enthalpy", "Hess’s law", "entropy", "Gibbs energy", "spontaneity"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "If you have to give ice energy to melt it, why does an ice cube melt on its own on the table?"
  texto: "Because energy alone does not decide whether a process happens by itself. Reactions release or absorb heat (enthalpy), but they also change the disorder of matter (entropy). Gibbs energy combines the two and, together with the temperature, tells you whether a process is spontaneous."
  figura: "apertura-en.svg"
  figura_alt: "Enthalpy diagram for the combustion of methane: the level of CH4(g) + 2 O2(g) is at the top and that of CO2(g) + 2 H2O(l) at the bottom; a downward arrow shows ΔH = −890 kJ: chemical energy is released as heat."
  cita:
    texto: "The energy of the universe is constant. The entropy of the universe tends to a maximum."
    autor: "Rudolf Clausius"
    obra: "1865 (own translation)"
  pau:
    n: 13
    de: 18
    texto: "papers since 2024, when the topic came back into the syllabus, have a question or problem on it: spontaneity, reaction enthalpies or Gibbs energy."
---

{{< katex >}}

## 4.1 Systems, energy and the first law

**Thermodynamics** studies exchanges of energy. In chemistry it tells you how much energy a reaction releases or absorbs and whether it will happen by itself.

### System and surroundings

The **system** is the part of the universe we study (for example, the reactants and products of a reaction); the **surroundings** are everything else. According to what they exchange:

- **Open**: exchanges matter and energy (a glass of hot water).
- **Closed**: exchanges energy, but not matter (a stoppered bottle).
- **Isolated**: exchanges neither matter nor energy (an ideal vacuum flask).

{{< margen nota "State functions" >}}<span class="nw">\(U\),</span> <span class="nw">\(H\),</span> \(S\) and \(G\) are. Heat and work are not: they depend on how the process is carried out.{{< /margen >}}

The state of a system is described by **state variables**: pressure, volume, temperature, composition. A **state function** is a quantity whose value depends only on the state of the system, not on how it got there: its change between two states is always the same, whatever the path.

### The first law

**Internal energy**, <span class="nw">\(U\),</span> is the sum of all the energies of the particles in the system: kinetic, bond, interaction… Its absolute value cannot be measured, but its change can. The system can change its internal energy by exchanging **heat**, <span class="nw">\(Q\),</span> and **work**, <span class="nw">\(W\),</span> with the surroundings:

{{< formula >}}\Delta U = Q + W{{< /formula >}}

This is the **first law of thermodynamics**: energy is neither created nor destroyed, only transferred.

{{< figura src="signos-en.svg" alt="A box, the system, inside the surroundings. Heat and work arrows going into the system are labelled Q > 0 and W > 0; those coming out, Q < 0 and W < 0." ancho="300" pie="IUPAC sign convention: heat and work are positive when the system receives them and negative when it gives them out." >}}

{{< margen >}}Some books use <span class="nw">\(\Delta U = Q - W\),</span> with work positive when done by the system. The physics is the same; only the convention changes.{{< /margen >}}

**Expansion work.** In reactions, the work is usually that done by a gas expanding against the external pressure. At constant pressure:

{{< formula >}}W = -p\,\Delta V{{< /formula >}}

{{< margen nota "Example 4.1" >}}A gas absorbs 500 J of heat and expands at \(1.0\times 10^{5}\) Pa from 2.0 to 4.0 L: \(W = -p\,\Delta V = -200\ \mathrm{J}\) and <span class="nw">\(\Delta U = 500 - 200 = +300\ \mathrm{J}\).</span> Always convert the volume to m³.{{< /margen >}}

If the system expands <span class="nw">\((\Delta V > 0)\),</span> it does work on the surroundings and <span class="nw">\(W < 0\);</span> if it is compressed, it receives work and <span class="nw">\(W > 0\).</span>

## 4.2 Heat of reaction: enthalpy

### Heat at constant volume and at constant pressure

- If the reaction takes place at **constant volume** (in a closed, rigid container), there is no expansion work and all the exchange is heat: <span class="nw">\(Q_V = \Delta U\).</span>
- Most reactions take place at **constant pressure**, in open containers. The heat exchanged is called **enthalpy**, <span class="nw">\(H = U + pV\):</span> <span class="nw">\(Q_p = \Delta H\).</span>

{{< margen pau >}}Relation between \(Q_p\) and <span class="nw">\(Q_V\):</span> P4 b), P10, P11 a), P15 c), P18 a) and P19 b).{{< /margen >}}

The two differ only in the expansion work, which matters when the number of moles of gas changes in the reaction. For ideal gases:

{{< formula >}}\Delta H = \Delta U + \Delta n\,R\,T{{< /formula >}}

where \(\Delta n\) is the change in the number of moles **of gas** (products minus reactants). If <span class="nw">\(\Delta n = 0\),</span> the two heats are the same.

{{< margen >}}Watch the units: \(R\,T\) comes out in J and \(\Delta H\) is usually in kJ.{{< /margen >}}

{{< resuelto "4.2" "Heat at constant volume" >}}
The enthalpy of combustion of carbon monoxide at 25 °C is −283.0 kJ/mol: <span class="nw">\(\ce{CO(g) + 1/2 O2(g) -> CO2(g)}\).</span> Work out the heat of reaction at constant volume. Data: <span class="nw">\(R = 8.31\ \mathrm{J\,mol^{-1}\,K^{-1}}\).</span>
<!-- resolucion -->
There are 1.5 mol of gaseous reactants and 1 mol of gaseous product: <span class="nw">\(\Delta n = 1 - 1.5 = -0.5\).</span> Solving for <span class="nw">\(\Delta U\):</span>

\[
\begin{aligned}
Q_V = \Delta U &= \Delta H - \Delta n\,R\,T\\
&= -283.0 - (-0.5) \times 8.31\times 10^{-3} \times 298\\
&= -281.8\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]

At constant volume slightly less heat is released: at constant pressure, the surroundings compress the system and supply a little energy.
{{< /resuelto >}}

### Exothermic and endothermic reactions

{{< margen nota "Why there is a heat of reaction" >}}When a reaction happens, some bonds break (energy must be supplied) and others form (energy is released). The balance is <span class="nw">\(\Delta H\).</span>{{< /margen >}}

If the reaction **gives out** heat, the enthalpy of the products is lower than that of the reactants: <span class="nw">\(\Delta H < 0\),</span> an **exothermic** reaction. If it **takes in** heat, <span class="nw">\(\Delta H > 0\),</span> an **endothermic** reaction.

{{< figura src="diagramas-en.svg" alt="Two enthalpy diagrams: for the exothermic reaction, the products are below the reactants (ΔH < 0); for the endothermic one, above (ΔH > 0)." ancho="320" pie="Enthalpy diagrams. In an exothermic reaction the products have less enthalpy than the reactants; in an endothermic one, more." >}}

### Thermochemical equations

A **thermochemical equation** is the balanced equation with the physical state of each substance and its <span class="nw">\(\Delta H\):</span>

\[
\ce{CH4(g) + 2 O2(g) -> CO2(g) + 2 H2O(l)} \qquad \Delta H^\circ = -890.3\ \mathrm{kJ}
\]

{{< margen error >}}Leaving out the physical states. \(\ce{H2O(l)}\) and \(\ce{H2O(g)}\) do not have the same enthalpy: with gaseous water, the combustion of methane releases 88 kJ less.{{< /margen >}}

- \(\Delta H\) refers to the amounts in the equation: if the coefficients are multiplied by 2, \(\Delta H\) is multiplied by 2.
- If the equation is reversed, \(\Delta H\) changes sign.

{{< margen >}}IUPAC sets standard pressure at 1 bar. Many books and the PAU use 1 atm; the difference is negligible.{{< /margen >}}

**Standard state.** Since \(\Delta H\) depends on the pressure, the temperature and the state of the substances, it is tabulated under standard conditions: pure substances at 1 bar (or 1 atm) and 1 M solutions, usually at 25 °C. It is marked with the symbol °: <span class="nw">\(\Delta H^\circ\).</span>

### Enthalpies of formation and combustion

{{< margen pau >}}Enthalpies of formation: P5 a), P6 a) and P8 a).{{< /margen >}}

The **standard enthalpy of formation**, <span class="nw">\(\Delta H_f^\circ\),</span> is the enthalpy change when **one mole** of a substance is formed from its **elements** in their standard states:

\[
\ce{C(s) + 2 H2(g) -> CH4(g)} \qquad \Delta H_f^\circ = -74.8\ \mathrm{kJ\,mol^{-1}}
\]

By definition, the enthalpy of formation of an **element in its stable form** is zero: <span class="nw">\(\ce{O2(g)}\),</span> <span class="nw">\(\ce{H2(g)}\),</span> \(\ce{C(s)}\) (graphite), \(\ce{Fe(s)}\)…

The **enthalpy of combustion** is the enthalpy change when one mole of a substance burns in oxygen. In the complete combustion of an organic compound, \(\ce{CO2(g)}\) and \(\ce{H2O(l)}\) are formed.

**Heat and amount of substance.** Enthalpy is proportional to the amount that reacts: with moles you can work out the heat for any amount. For example (example 4.3 in the PDF), 1.0 kg of methane is 62.5 mol, and burning it at constant pressure releases <span class="nw">\(62.5 \times 890.3 = 5.56\times 10^{4}\ \mathrm{kJ}\).</span>

## 4.3 Hess’s law

{{< margen nota "Hess, 1840" >}}Germain Hess, a Swiss chemist working in Russia, stated it from measurements of heats of reaction, before the first law was formulated.{{< /margen >}}

Since enthalpy is a state function, its change does not depend on the path:

{{< clave "Hess’s law" >}}
If a reaction can be written as the sum of others, its \(\Delta H\) is the sum of the \(\Delta H\) of those reactions.
{{< /clave >}}

{{< margen pau >}}Hess’s law: P1 b), P2, P5 and P6 a).{{< /margen >}}

It is used to work out the enthalpies of reactions that cannot be measured directly. The method is to combine the given equations, multiplying them by a number or reversing them, until they add up to the required equation; the \(\Delta H\) values are combined in the same way.

{{< figura src="hess-en.svg" alt="Enthalpy diagram with three levels: C(s) + O2(g) at the top, CO(g) + ½ O2(g) in the middle and CO2(g) at the bottom. From top to bottom there is a drop of −393.5 kJ; by the two-step route, an unknown step to CO and another of −283.0 kJ from CO to CO2." ancho="320" pie="Hess’s law. Carbon can become \(\ce{CO2}\) in one step or in two, via \(\ce{CO}\). The total enthalpy change is the same." >}}

{{< margen >}}Always check that, on adding, the species that do not appear in the required equation cancel out (here, \(\ce{CO2}\) and half a mole of <span class="nw">\(\ce{O2}\)).</span>{{< /margen >}}

{{< resuelto "4.4" "Enthalpy of formation of carbon monoxide" >}}
Carbon cannot be burned to give only <span class="nw">\(\ce{CO}\):</span> some \(\ce{CO2}\) always forms. Work out \(\Delta H_f^\circ\) of \(\ce{CO}\) from these data:

\[
\begin{aligned}
&(1)\ \ \ce{C(s) + O2(g) -> CO2(g)} && \Delta H_1 = -393.5\ \mathrm{kJ}\\
&(2)\ \ \ce{CO(g) + 1/2 O2(g) -> CO2(g)} && \Delta H_2 = -283.0\ \mathrm{kJ}
\end{aligned}
\]
<!-- resolucion -->
We want <span class="nw">\(\ce{C(s) + 1/2 O2(g) -> CO(g)}\).</span> \(\ce{C}\) is a reactant in (1): leave it as it is. \(\ce{CO}\) must end up as a product: reverse (2), <span class="nw">\(\ce{CO2(g) -> CO(g) + 1/2 O2(g)}\),</span> with <span class="nw">\(\Delta H = +283.0\ \mathrm{kJ}\).</span> Adding:

\[
\begin{aligned}
\Delta H_f^\circ(\ce{CO}) &= \Delta H_1 - \Delta H_2 = -393.5 + 283.0\\
&= -110.5\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

## 4.4 Calculating reaction enthalpies

### From enthalpies of formation

{{< margen pau >}}Reaction enthalpy from enthalpies of formation: P3, P7, P8, P10, P20 a), P21 and P22 a).{{< /margen >}}

Applying Hess’s law, any reaction is equivalent to breaking the reactants down into their elements and forming the products from them. So:

{{< formula >}}\Delta H^\circ = \sum n\,\Delta H_f^\circ(\text{prod.}) - \sum n\,\Delta H_f^\circ(\text{react.}){{< /formula >}}

where \(n\) are the coefficients of the balanced equation.

{{< margen >}}\(\ce{O2}\) is an element: its enthalpy of formation is zero and it does not appear in the sum.{{< /margen >}}

{{< resuelto "4.5" "Combustion of propane" >}}
Work out the enthalpy of combustion of propane. \(\Delta H_f^\circ\) (kJ/mol): <span class="nw">\(\ce{C3H8(g)}\),</span> −103.8; <span class="nw">\(\ce{CO2(g)}\),</span> −393.5; <span class="nw">\(\ce{H2O(l)}\),</span> −285.8.
<!-- resolucion -->
The balanced combustion is \(\ce{C3H8(g) + 5 O2(g)}\) <span class="nw">\(\ce{-> 3 CO2(g) + 4 H2O(l)}\):</span>

\[
\begin{aligned}
\Delta H^\circ &= [3(-393.5) + 4(-285.8)] - (-103.8)\\
&= -2323.7 + 103.8 = -2219.9\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

### From bond energies

{{< margen >}}Mean bond energies (kJ/mol): H–H 436; C–H 413; C–C 347; C=C 614; O=O 498; O–H 463; C=O 799 (in <span class="nw">\(\ce{CO2}\));</span> N≡N 945; N–H 391; Cl–Cl 243; H–Cl 432.{{< /margen >}}

**Bond energy** is the energy needed to break one mole of bonds in the gas phase. In a reaction, breaking the bonds of the reactants takes energy and forming those of the products releases it:

{{< formula >}}\Delta H \approx \sum E(\text{broken}) - \sum E(\text{formed}){{< /formula >}}

{{< margen error >}}Subtracting the wrong way round. With enthalpies of formation it is “products minus reactants”; with bond energies, “broken minus formed”, that is, reactants minus products.{{< /margen >}}
{{< margen pau >}}Bond energies: P4 a), P9 and P11 b).{{< /margen >}}

The result is approximate, because bond energies are mean values (a C–H bond does not have exactly the same energy in every molecule) and it is only valid for reactions between gases.

{{< margen >}}The four C–H bonds in ethene are not broken: only the bonds that change count. Counting them all gives the same result.{{< /margen >}}

{{< resuelto "4.6" "Hydrogenation of ethene" >}}
Using the bond energies in the margin, work out the enthalpy of the reaction <span class="nw">\(\ce{CH2=CH2(g) + H2(g) -> CH3-CH3(g)}\).</span>
<!-- resolucion -->
One C=C bond and one H–H bond are broken; one C–C bond and two new C–H bonds are formed:

\[
\begin{aligned}
\Delta H &\approx (614 + 436) - (347 + 2 \times 413)\\
&= 1050 - 1173 = -123\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]

The experimental value is −137 kJ/mol: the difference is because bond energies are mean values.
{{< /resuelto >}}

### Fuels and food

{{< margen nota "Calories" >}}Nutrition uses the kilocalorie: 1 kcal = 4.18 kJ. The “calorie” on food labels is really a kilocalorie.{{< /margen >}}

Combustion reactions are the main source of energy for our society, and cellular respiration, which “burns” glucose, for living things. To compare fuels, the **energy density** (heat released per gram) is used:

|  | Hydrogen | Methane | Ethanol | Glucose |
| :--- | ---: | ---: | ---: | ---: |
| **\(\Delta H_c^\circ\) (kJ/mol)** | −285.8 | −890.3 | −1367 | −2803 |
| **Energy per gram (kJ/g)** | 142 | 55.5 | 29.7 | 15.6 |

Hydrogen is the fuel with the most energy per gram and its combustion produces only water. Burning fossil fuels produces <span class="nw">\(\ce{CO2}\),</span> the main gas responsible for the enhanced greenhouse effect.

## 4.5 Entropy

### Spontaneous processes

A **spontaneous** process is one that happens by itself, without any continuous outside action: iron rusts, water falls, a perfume spreads. The reverse process is not spontaneous.

{{< margen error >}}Confusing spontaneous with fast. Diamond turns spontaneously into graphite, but so slowly that you do not notice. Speed is a matter of kinetics (topic 5).{{< /margen >}}

Many spontaneous processes are exothermic, but not all: ice melts at room temperature, ammonium nitrate dissolves in water and cools it, and calcium carbonate decomposes when heated, and all three are endothermic. The sign of \(\Delta H\) is not enough to predict spontaneity.

### Entropy

**Entropy**, <span class="nw">\(S\),</span> is a state function that measures the **spreading out of energy** and matter, usually described as the **disorder** of the system: the more ways the particles have of being arranged and moving, the higher the entropy.

{{< figura src="estados-en.svg" alt="Three containers: in the solid, particles in ordered rows; in the liquid, close together but disordered; in the gas, far apart and moving in all directions. An arrow shows that entropy increases." ancho="320" pie="The entropy of a substance increases from solid to liquid and from liquid to gas: the particles have more and more freedom to move and spread out." >}}

{{< clave "Second law of thermodynamics" >}}
In every spontaneous process, the entropy **of the universe** increases: <span class="nw">\(\Delta S_{\text{universe}} = \Delta S_{\text{system}} + \Delta S_{\text{surroundings}} > 0\).</span>
{{< /clave >}}

{{< margen >}}When water freezes, its entropy decreases; but the heat it gives out increases the entropy of the surroundings, and below 0 °C that increase is larger.{{< /margen >}}

The entropy of the *system* can decrease in a spontaneous process, as long as that of the surroundings increases more. That is why looking at \(\Delta S\) of the system is not enough.

**Third law.** The entropy of a perfect crystal at 0 K is zero. Unlike enthalpy, the entropy of each substance has an absolute value, <span class="nw">\(S^\circ\),</span> tabulated in J·mol⁻¹·K⁻¹. Elements do not have zero entropy.

### The sign of ΔS

{{< margen pau >}}Predicting the sign of <span class="nw">\(\Delta S\):</span> P12, P13 d), P14 b), P15 b) and d), P16 c), P17 b) and P18 b).{{< /margen >}}

The entropy of a system **increases** \((\Delta S > 0)\) when:

- a substance melts, evaporates or sublimes;
- a solid dissolves in a liquid;
- in a reaction **the number of moles of gas increases**. This is the most useful criterion: gases have far more entropy than solids and liquids.

**Calculation.** Since entropy is a state function, the entropy change of a reaction is worked out like the enthalpy change:

{{< formula >}}\Delta S^\circ = \sum n\,S^\circ(\text{prod.}) - \sum n\,S^\circ(\text{react.}){{< /formula >}}

{{< margen nota "Example 4.7" >}}In \(\ce{2 SO2(g) + O2(g) -> 2 SO3(g)}\) you go from 3 moles of gas to 2: entropy should decrease. With \(S^\circ\) of 248.2, 205.2 and 256.8 J·mol⁻¹·K⁻¹: <span class="nw">\(\Delta S^\circ = 513.6 - 701.6 = -188.0\ \mathrm{J\,K^{-1}}\).</span>{{< /margen >}}

{{< ampliacion "Entropy and probability" >}}
Boltzmann related entropy to the number of ways, <span class="nw">\(W\),</span> in which the particles can be arranged and the energy shared out without changing the state of the system: <span class="nw">\(S = k \ln W\),</span> where \(k\) is the Boltzmann constant. A gas filling the whole container has vastly more arrangements than one gathered in a corner; that is why a gas expands spontaneously and never gathers by itself. The equation is engraved on his tombstone in Vienna.
{{< /ampliacion >}}

## 4.6 Gibbs energy and spontaneity

{{< margen nota "Gibbs, 1876" >}}Josiah Willard Gibbs, an American physicist, introduced this function, which lets you study spontaneity by looking only at the system.{{< /margen >}}

Measuring the entropy of the surroundings is awkward. At constant pressure and temperature, the second law can be written using only quantities of the system with the **Gibbs energy** (or free energy), <span class="nw">\(G = H - TS\):</span>

{{< formula >}}\Delta G = \Delta H - T\,\Delta S{{< /formula >}}

- <span class="nw">\(\Delta G < 0\):</span> the process is **spontaneous**.
- <span class="nw">\(\Delta G > 0\):</span> it is not spontaneous; the reverse process is.
- <span class="nw">\(\Delta G = 0\):</span> the system is at **equilibrium**.

### The four cases

{{< margen pau >}}Spontaneity from the signs of \(\Delta H\) and <span class="nw">\(\Delta S\):</span> P12 to P19, P23 a).{{< /margen >}}

The sign of \(\Delta G\) depends on the signs of \(\Delta H\) and \(\Delta S\) and, sometimes, on the temperature. A negative \(\Delta H\) favours spontaneity, and so does a positive <span class="nw">\(\Delta S\),</span> the more so the higher \(T\) is:

{{< figura src="cuadrantes-en.svg" alt="Four-quadrant diagram with ΔS on the horizontal axis and ΔH on the vertical one: ΔH > 0 and ΔS > 0, spontaneous at high T; ΔH > 0 and ΔS < 0, never spontaneous; ΔH < 0 and ΔS > 0, always spontaneous; ΔH < 0 and ΔS < 0, spontaneous at low T." ancho="300" pie="Spontaneity from the signs of \(\Delta H\) and \(\Delta S\). When they have the same sign, the temperature decides." >}}

{{< margen error >}}Mixing units. \(\Delta H\) is usually in kJ and \(\Delta S\) in J/K: convert \(\Delta S\) to kJ/K before multiplying by <span class="nw">\(T\),</span> and always use kelvin.{{< /margen >}}

**The equilibrium temperature.** If \(\Delta H\) and \(\Delta S\) have the same sign, there is a temperature at which <span class="nw">\(\Delta G = 0\).</span> Assuming \(\Delta H\) and \(\Delta S\) do not change with temperature:

{{< formula >}}T_{\text{eq}} = \frac{\Delta H}{\Delta S}{{< /formula >}}

If \(\Delta H > 0\) and <span class="nw">\(\Delta S > 0\),</span> the reaction is spontaneous above that temperature; if \(\Delta H < 0\) and <span class="nw">\(\Delta S < 0\),</span> below it.

{{< margen >}}This reaction is the key step in making sulfuric acid. It is carried out at about 450 °C (below <span class="nw">\(T_{\text{eq}}\))</span> and with a catalyst, so that it is fast.{{< /margen >}}

{{< resuelto "4.8" "Is the oxidation of sulfur dioxide spontaneous?" >}}
For the reaction <span class="nw">\(\ce{2 SO2(g) + O2(g) -> 2 SO3(g)}\),</span> \(\Delta H^\circ = -197.8\ \mathrm{kJ}\) and \(\Delta S^\circ = -188.0\ \mathrm{J\,K^{-1}}\) (example 4.7). Is it spontaneous at 25 °C? Up to what temperature is it spontaneous?
<!-- resolucion -->
At 298 K, converting \(\Delta S\) to kJ/K:

\[
\begin{aligned}
\Delta G^\circ &= \Delta H^\circ - T\,\Delta S^\circ = -197.8 - 298 \times (-0.1880)\\
&= -197.8 + 56.0 = -141.8\ \mathrm{kJ}
\end{aligned}
\]

It is spontaneous. Since \(\Delta H < 0\) and <span class="nw">\(\Delta S < 0\),</span> it is spontaneous at low temperatures, up to

\[
T_{\text{eq}} = \frac{\Delta H}{\Delta S} = \frac{-197.8}{-0.1880} = 1052\ \mathrm{K}
\]

Above 1052 K (779 °C) it stops being spontaneous and the decomposition of \(\ce{SO3}\) becomes spontaneous.
{{< /resuelto >}}

### How to solve the problems

{{< clave "Strategy" >}}
1. Write the balanced equation, with physical states.
2. Work out \(\Delta H^\circ\) from enthalpies of formation, Hess’s law or bond energies, depending on the data.
3. Work out \(\Delta S^\circ\) from absolute entropies.
4. Convert \(\Delta S\) to kJ/K and \(T\) to kelvin, and work out <span class="nw">\(\Delta G = \Delta H - T\,\Delta S\).</span>
5. Interpret the sign and, if needed, work out <span class="nw">\(T_{\text{eq}} = \Delta H / \Delta S\).</span>
{{< /clave >}}

## How the PAU asks it {.pau}

Five of the 23 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The topic came back to the PAU in 2024; before 2017 it also came up, with very similar problems. From the context-based questions (question 5) only the text and the parts on this topic are included. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="July 2026 · Reserve 2" apartado="Question 5 b) and c)" datos="\text{Relative atomic masses: Ag} = 108 | \text{O} = 16" >}}
**Button cells.** […] One of the most common button cells is the silver cell, based on a redox reaction between zinc and <span class="nw">\(\ce{Ag2O}\).</span> Inside the cell, zinc is oxidised to zinc oxide, while \(\ce{Ag2O}\) is reduced to silver. […] *b)* Work out the enthalpy of the redox reaction in the text from the following reactions: <span class="nw">\(\ce{Zn(s) + 1/2 O2(g) -> ZnO(s)}\),</span> <span class="nw">\(\Delta H^\circ = -348.3\ \mathrm{kJ\,mol^{-1}}\);</span> <span class="nw">\(\ce{4 Ag(s) + O2(g) -> 2 Ag2O(s)}\),</span> <span class="nw">\(\Delta H^\circ = -62.2\ \mathrm{kJ\,mol^{-1}}\).</span> *c)* Work out the energy released over the life of the button cell, if it contains 0.25 g of <span class="nw">\(\ce{Ag2O}\).</span>
<!-- solucion -->
*b)* \(\ce{Zn + Ag2O -> ZnO + 2 Ag}\) is the first reaction plus half the second reversed: <span class="nw">\(\Delta H = -348.3 - \tfrac12(-62.2) = -317.2\ \mathrm{kJ\,mol^{-1}}\).</span> *c)* 0.25 g of \(\ce{Ag2O}\) \((M = 232\ \mathrm{g\,mol^{-1}})\) is \(1.08\times 10^{-3}\) mol: 0.34 kJ is released.
{{< /pau >}}

{{< pau n="4" ref="June 2024 · Reserve" apartado="Question C2" datos="R = 8.31\ \mathrm{J\,mol^{-1}\,K^{-1}}" >}}
For the reaction <span class="nw">\(\ce{4 NH3(g) + 3 O2(g) -> 6 H2O(l) + 2 N2(g)}\),</span> work out: *a)* the standard reaction enthalpy; *b)* the change in internal energy (heat at constant volume) at 25 ºC. Bond energies (kJ/mol): N–H, 390; O=O, 499; N≡N, 946; O–H, 460.
<!-- solucion -->
*a)* 12 N–H and 3 O=O bonds are broken; 12 O–H and 2 N≡N are formed: \(\Delta H\) \(\approx (12 \times 390 + 3 \times 499) - (12 \times 460 + 2 \times 946)\) <span class="nw">\(= -1235\ \mathrm{kJ}\).</span> *b)* For gases, <span class="nw">\(\Delta n = 2 - 7 = -5\):</span> <span class="nw">\(\Delta U = \Delta H - \Delta n\,RT = -1223\ \mathrm{kJ}\).</span>
{{< /pau >}}

{{< pau n="12" ref="June 2026 · Main exam" apartado="Question 2A" >}}
Justify the spontaneity of each of the following processes as a function of temperature: *a)* <span class="nw">\(\ce{CaCO3(s) -> CaO(s) + CO2(g)}\),</span> <span class="nw">\(\Delta H > 0\).</span> *b)* <span class="nw">\(\ce{2 NO2(g) -> 2 NO(g) + O2(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> *c)* <span class="nw">\(\ce{Fe(s) + 2 HCl(aq) -> FeCl2(aq) + H2(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> *d)* <span class="nw">\(\ce{H2(g) + CO(g) -> HCHO(g)}\),</span> <span class="nw">\(\Delta H > 0\).</span>
<!-- solucion -->
*a)* \(\Delta S > 0\) (a gas forms): spontaneous at high <span class="nw">\(T\).</span> *b)* \(\Delta S > 0\) (2 to 3 mol of gas) and <span class="nw">\(\Delta H < 0\):</span> always. *c)* \(\Delta S > 0\) (a gas forms) and <span class="nw">\(\Delta H < 0\):</span> always. *d)* \(\Delta S < 0\) (2 to 1 mol of gas) and <span class="nw">\(\Delta H > 0\):</span> never.
{{< /pau >}}

{{< pau n="13" ref="July 2026 · Main exam" apartado="Question 2A" >}}
Reason whether the following statements are true or false: *a)* Exothermic processes always happen spontaneously. *b)* In a non-spontaneous reaction it can happen that \(\Delta H > 0\) and <span class="nw">\(\Delta S < 0\).</span> *c)* Raising the temperature favours spontaneity if \(\Delta H > 0\) and <span class="nw">\(\Delta S > 0\).</span> *d)* Entropy increases when ice melts.
<!-- solucion -->
*a)* False: if <span class="nw">\(\Delta S < 0\),</span> only at low temperature. *b)* True: then \(\Delta G = \Delta H - T\Delta S > 0\) always. *c)* True: the term \(-T\Delta S\) becomes more negative. *d)* True: it goes from solid to liquid.
{{< /pau >}}

{{< pau n="20" ref="June 2026 · Reserve 2" apartado="Question 3B" >}}
Manganese dioxide can be reduced with carbon monoxide: <span class="nw">\(\ce{MnO2(s) + CO(g) -> MnO(s) + CO2(g)}\).</span> *a)* Work out the standard enthalpy change for this reaction. *b)* Find the free energy change at 600 °C and say whether the reaction is spontaneous.

|  | \(\ce{MnO2(s)}\) | \(\ce{CO(g)}\) | \(\ce{CO2(g)}\) | \(\ce{MnO(s)}\) |
| :--- | ---: | ---: | ---: | ---: |
| \(\Delta H_f^\circ\) (kJ/mol) | −520.0 | −110.6 | −393.5 | −385.0 |
| \(S^\circ\) (J·K⁻¹·mol⁻¹) | 54.0 | 197.7 | 213.8 | 44.0 |
<!-- solucion -->
*a)* \(\Delta H^\circ\) \(= (-385.0 - 393.5) - (-520.0 - 110.6)\) <span class="nw">\(= -147.9\ \mathrm{kJ}\).</span> *b)* \(\Delta S^\circ\) \(= (44.0 + 213.8) - (54.0 + 197.7)\) <span class="nw">\(= +6.1\ \mathrm{J\,K^{-1}}\);</span> at 873 K, <span class="nw">\(\Delta G = -147.9 - 873 \times 0.0061 = -153.2\ \mathrm{kJ}\):</span> spontaneous.
{{< /pau >}}

All 23 PAU questions, 15 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**First law**

\(\Delta U = Q + W\) (positive what the system receives) · \(W = -p\,\Delta V\)

\(Q_V = \Delta U\) · \(Q_p = \Delta H\) · \(\Delta H = \Delta U + \Delta n\,RT\) (moles of gas)

**Enthalpy**

Exothermic <span class="nw">\(\Delta H < 0\);</span> endothermic <span class="nw">\(\Delta H > 0\).</span> Reverse: change the sign. Multiply: multiply.

\(\Delta H_f^\circ\) of elements in their stable form = 0.

**Calculating ΔH**

Hess: combine the equations and their <span class="nw">\(\Delta H\).</span>

\(\Delta H^\circ\) \(= \sum n\,\Delta H_f^\circ(\text{prod.})\) \(- \sum n\,\Delta H_f^\circ(\text{react.})\)

Bonds: \(\Delta H \approx \sum E(\text{broken}) - \sum E(\text{formed})\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Spontaneity</p><p>\(\Delta G = \Delta H - T\,\Delta S\)&emsp;<span class="nw">\(\Delta G < 0\):</span> spontaneous<br>\(T_{\text{eq}} = \Delta H/\Delta S\)</p></div>

**Entropy**

Increases on melting, evaporating, dissolving and when the moles of gas increase. 2nd law: <span class="nw">\(\Delta S_{\text{universe}} > 0\).</span>

**The four cases**

<span class="nw">\(\Delta H < 0,\ \Delta S > 0\):</span> always · <span class="nw">\(\Delta H > 0,\ \Delta S < 0\):</span> never · same sign: \(T\) decides.

**Ideas that often come up**

- Exothermic does not mean spontaneous.
- Spontaneous does not mean fast.
- \(\Delta S\) in J/K and \(\Delta H\) in kJ: match them before calculating.
- \(Q_p = Q_V\) only if <span class="nw">\(\Delta n_{\text{gas}} = 0\).</span>
{{< /resumen >}}
