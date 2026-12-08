---
title: "Topic 8: Redox reactions"
description: "Topic 8 of Chemistry in the 2nd year of Bachillerato: oxidation and reduction, oxidation number, balancing by the ion-electron method in acidic and basic solution, redox titrations, galvanic cells, reduction potentials, spontaneity, electrolysis, Faraday's laws, corrosion and how it comes up in the PAU in Andalusia."
summary: "Reactions in which electrons are transferred: ion-electron balancing, cells, potentials, electrolysis and corrosion, with PAU exam problems."
date: 2026-12-01
weight: 80
tema: 8
materia: ["quimica"]
pdf: "apuntes-redox.pdf"
paginas: 17
tags: ["redox", "ion-electron method", "galvanic cells", "reduction potentials", "electrolysis"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "How can a chemical reaction light up a torch?"
  texto: "In a redox reaction, some species lose electrons and others gain them. If the two halves of the reaction are separated and joined with a wire, the electrons have to travel along it: that is an electric current. The other way round, a current can force a reaction that would not happen on its own: that is electrolysis."
  figura: "apertura-en.svg"
  figura_alt: "Scale of standard reduction potentials, from −3.04 V (Li⁺/Li) to +2.87 V (F₂/F⁻), with the pairs of magnesium, aluminium, zinc, iron, hydrogen, copper, silver and chlorine. To the left, stronger reducing agents; to the right, stronger oxidising agents."
  cita:
    texto: "Nothing is too wonderful to be true, if it be consistent with the laws of nature."
    autor: "Michael Faraday"
    obra: "laboratory diary, 1849"
  pau:
    n: 42
    de: 42
    texto: "Andalusian PAU papers since 2020 have a redox question: an ion-electron balance with stoichiometry, a cell or an electrolysis."
---

{{< katex >}}

## 8.1 Oxidation and reduction

{{< margen nota "Where the names come from" >}}Originally, to be oxidised meant to combine with oxygen and to be reduced, to lose it: when a metal is obtained from its oxide, the mass of the ore is "reduced". Today's concept is much broader.{{< /margen >}}

When a strip of zinc is put into a copper(II) sulfate solution, the zinc becomes coated with copper and the solution loses its blue colour: <span class="nw">\(\ce{Zn + Cu^{2+} -> Zn^{2+} + Cu}\).</span> The zinc has given two electrons to the copper ions. It is an **oxidation-reduction** or **redox** reaction:

{{< clave "Oxidation and reduction" >}}
**Oxidation**: loss of electrons. **Reduction**: gain of electrons. The two always happen together.

The **oxidising agent** is the species that gains electrons (it is reduced); the **reducing agent**, the one that gives them up (it is oxidised).
{{< /clave >}}

{{< margen error >}}Saying that the oxidising agent "is oxidised". The oxidising agent oxidises something else and, because of that, is itself reduced.{{< /margen >}}

In the example, \(\ce{Cu^{2+}}\) is the oxidising agent and Zn, the reducing agent. As with acids and bases, **redox pairs** form: \(\ce{Cu^{2+}}/\ce{Cu}\) and \(\ce{Zn^{2+}}/\ce{Zn}\) (oxidised form/reduced form).

### Oxidation number

{{< margen pau >}}Identifying redox reactions, oxidising and reducing agents: P1, P2 and P3.{{< /margen >}}

In reactions between molecules there are no ions visibly losing or gaining electrons. To keep track of the electrons the **oxidation number** is used: the charge an atom would have if all its bonds were ionic. An element **is oxidised if its oxidation number increases** and **is reduced if it decreases**.

| Rule | Example |
| :--- | :--- |
| Uncombined elements: 0 | <span class="nw">\(\ce{Na}\),</span> <span class="nw">\(\ce{O2}\),</span> <span class="nw">\(\ce{Cl2}\),</span> \(\ce{P4}\) |
| Monatomic ions: their charge | <span class="nw">\(\ce{Fe^{3+}}\):</span> +3; <span class="nw">\(\ce{Cl-}\):</span> −1 |
| Oxygen: −2 (in peroxides, −1) | <span class="nw">\(\ce{H2O}\);</span> \(\ce{H2O2}\) |
| Hydrogen: +1 (in metal hydrides, −1) | <span class="nw">\(\ce{HCl}\);</span> \(\ce{NaH}\) |
| Alkali metals: +1; alkaline earths: +2; fluorine: −1 | <span class="nw">\(\ce{KMnO4}\);</span> \(\ce{CaF2}\) |
| The sum is 0 in a molecule and the charge in an ion | <span class="nw">\(\ce{Cr2O7^{2-}}\):</span> <span class="nw">\(2x - 14 = -2\),</span> \(x = +6\) |

{{< resuelto "8.1" "Is it a redox reaction?" >}}
Explain whether these are redox reactions and give the oxidising and reducing agents: *a)* <span class="nw">\(\ce{2 Al + 3 Cl2 -> 2 AlCl3}\);</span> *b)* <span class="nw">\(\ce{CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O}\).</span>
<!-- resolucion -->
*a)* Al goes from 0 to +3: it is oxidised, it is the reducing agent. Cl goes from 0 to −1: it is reduced, \(\ce{Cl2}\) is the oxidising agent. It is redox.

*b)* Ca (+2), C (+4), O (−2), H (+1) and Cl (−1) keep their oxidation numbers: it is not redox, it is an acid-base reaction.
{{< /resuelto >}}

{{< margen >}}A quick test: if a free element (Al, <span class="nw">\(\ce{Cl2}\),</span> <span class="nw">\(\ce{O2}\)…)</span> becomes combined in the reaction, or the other way round, it is redox.{{< /margen >}}

## 8.2 Balancing by the ion-electron method

{{< margen pau >}}Ion-electron balancing: P12 to P19 a).{{< /margen >}}

Redox reactions are often hard to balance by inspection. The ion-electron method splits the reaction into two half-reactions and makes the electrons given up equal to those gained.

### In acidic solution

1. Assign the oxidation numbers and identify the species oxidised and the species reduced.
2. Write the two half-reactions with the species that actually exist in solution (ions; oxides, elements and covalent compounds, as molecules).
3. Balance the atoms other than O and H.
4. Balance oxygen by adding \(\ce{H2O}\) and hydrogen by adding <span class="nw">\(\ce{H+}\).</span>
5. Balance the charge by adding electrons.
6. Multiply the half-reactions so the electrons are equal, and add them: this is the **ionic equation**.
7. Transfer the coefficients to the **molecular equation**, adding the spectator ions and checking all the atoms.

{{< resuelto "8.2" "Permanganate and iron(II) in acidic solution" >}}
Balance:

\[
\begin{aligned}
&\ce{KMnO4 + FeSO4 + H2SO4 ->}\\
&\quad\ce{MnSO4 + Fe2(SO4)3 + K2SO4 + H2O}
\end{aligned}
\]
<!-- resolucion -->
Mn goes from +7 to +2 (it is reduced) and Fe, from +2 to +3 (it is oxidised).

\[
\begin{aligned}
\text{Reduction:}\quad & \ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\\
\text{Oxidation:}\quad & \ce{Fe^{2+} -> Fe^{3+} + e-} \qquad (\times 5)
\end{aligned}
\]

Ionic:

\[
\ce{MnO4- + 5 Fe^{2+} + 8 H+ -> Mn^{2+} + 5 Fe^{3+} + 4 H2O}
\]

Since \(\ce{Fe2(SO4)3}\) has two iron atoms, everything is multiplied by 2 and the sulfates and potassium are completed:

\[
\begin{aligned}
&\ce{2 KMnO4 + 10 FeSO4 + 8 H2SO4 ->}\\
&\quad\ce{2 MnSO4 + 5 Fe2(SO4)3 + K2SO4 + 8 H2O}
\end{aligned}
\]
{{< /resuelto >}}

{{< margen >}}In acidic solution, permanganate always goes to <span class="nw">\(\ce{Mn^{2+}}\),</span> gaining 5 electrons. It is worth remembering.{{< /margen >}}

### In basic solution

{{< margen error >}}Leaving \(\ce{H+}\) in an equation in basic solution. No \(\ce{H+}\) can remain at the end: everything must be expressed with \(\ce{OH-}\) and <span class="nw">\(\ce{H2O}\).</span>{{< /margen >}}

It is balanced in the same way, but oxygen is balanced with \(\ce{OH-}\) and <span class="nw">\(\ce{H2O}\):</span> on the side with excess oxygen, add as many water molecules as there are extra oxygens and, on the other side, twice as many <span class="nw">\(\ce{OH-}\).</span> An equivalent way is to balance as in acidic solution and, at the end, add to both sides as many \(\ce{OH-}\) as there are <span class="nw">\(\ce{H+}\),</span> which combine into water.

{{< resuelto "8.3" "Permanganate and sulfite in basic solution" >}}
Balance:

\[
\begin{aligned}
&\ce{KMnO4 + Na2SO3 + H2O ->}\\
&\quad\ce{MnO2 + Na2SO4 + KOH}
\end{aligned}
\]
<!-- resolucion -->
\[
\begin{aligned}
\text{Reduction:}\quad & \ce{MnO4- + 2 H2O + 3 e- -> MnO2 + 4 OH-} \quad (\times 2)\\
\text{Oxidation:}\quad & \ce{SO3^{2-} + 2 OH- -> SO4^{2-} + H2O + 2 e-} \quad (\times 3)
\end{aligned}
\]

Ionic:

\[
\ce{2 MnO4- + 3 SO3^{2-} + H2O -> 2 MnO2 + 3 SO4^{2-} + 2 OH-}
\]

Molecular:

\[
\begin{aligned}
&\ce{2 KMnO4 + 3 Na2SO3 + H2O ->}\\
&\quad\ce{2 MnO2 + 3 Na2SO4 + 2 KOH}
\end{aligned}
\]
{{< /resuelto >}}

{{< margen >}}In basic or neutral solution, permanganate is reduced to <span class="nw">\(\ce{MnO2}\),</span> gaining 3 electrons.{{< /margen >}}

**Disproportionation.** Sometimes the same species is oxidised and reduced at the same time: this is **disproportionation** (or dismutation). For example, chlorine in basic solution: <span class="nw">\(\ce{Cl2 + 2 OH- -> Cl- + ClO- + H2O}\).</span> It is balanced in the same way, writing two half-reactions with <span class="nw">\(\ce{Cl2}\).</span>

## 8.3 Stoichiometry and redox titrations

{{< margen pau >}}Stoichiometric calculations with redox reactions: P12 to P19 b).{{< /margen >}}

Once balanced, a redox reaction is used like any other for stoichiometric calculations (topic 0): moles, limiting reactant, purity, gases, solutions.

{{< margen >}}Permanganate is an intense violet and <span class="nw">\(\ce{Mn^{2+}}\),</span> almost colourless: the first drop in excess turns the solution pink. It acts as its own indicator.{{< /margen >}}

A **redox titration** is like an acid-base one: an oxidising (or reducing) agent of known concentration is added from a burette until all of the species being analysed has reacted. The most common are **permanganate titrations**, with \(\ce{KMnO4}\) in acidic solution, and titrations with potassium dichromate. At the equivalence point, the moles of electrons given up by the reducing agent equal those gained by the oxidising agent.

{{< margen nota "Example 8.4" >}}To titrate 25.0 mL of \(\ce{Fe^{2+}}\) in acidic solution, 18.0 mL of 0.020 M \(\ce{KMnO4}\) are used: <span class="nw">\(3.6\cdot 10^{-4}\) mol</span> of <span class="nw">\(\ce{MnO4-}\).</span> Each one oxidises 5 <span class="nw">\(\ce{Fe^{2+}}\)</span> (example 8.2): <span class="nw">\(1.8\cdot 10^{-3}\) mol,</span> and <span class="nw">\([\ce{Fe^{2+}}] = 1.8\cdot 10^{-3}/0.0250 = 0.072\ \mathrm{M}\).</span>{{< /margen >}}

## 8.4 Galvanic cells

If a strip of zinc is put into copper sulfate, electrons pass directly from the zinc to the copper ions and the energy is released as heat. If the two half-reactions are separated into two containers and connected with a conducting wire, the electrons have to travel along the wire: an **electric current** is obtained. This is a **galvanic** (or voltaic) **cell**, which turns chemical energy into electrical energy.

{{< figura src="daniell-en.svg" alt="Daniell cell: one beaker with a zinc strip in Zn²⁺ solution and another with a copper strip in Cu²⁺ solution, joined by a salt bridge. A wire with a voltmeter joins the electrodes, and electrons go from the zinc (anode, negative terminal) to the copper (cathode, positive terminal)." ancho="330" pie="The Daniell cell. Electrons flow through the external circuit from the zinc anode to the copper cathode; the salt bridge closes the circuit and keeps both solutions neutral." >}}

{{< margen pau >}}Cells: anode, cathode, notation and potential: P4, P6, P7, P9 and P10.{{< /margen >}}

- **Anode**: the electrode where **oxidation** takes place. In a cell it is the negative terminal.
- **Cathode**: the electrode where **reduction** takes place. In a cell it is the positive terminal.
- **Salt bridge**: a tube with a solution of an inert salt <span class="nw">(\(\ce{KCl}\),</span> <span class="nw">\(\ce{KNO3}\))</span> that lets ions pass between the two containers and closes the circuit.

{{< margen nota "A way to remember" >}}"Anode" and "oxidation" both begin with a vowel; "cathode" and "reduction", with a consonant. It works for cells and for electrolysis.{{< /margen >}}

**Cell notation.** The anode is written on the left and the cathode on the right; a single bar separates different phases and a double bar, the salt bridge:

\[
\ce{Zn(s)} \mid \ce{Zn^{2+}(aq)} \parallel \ce{Cu^{2+}(aq)} \mid \ce{Cu(s)}
\]

## 8.5 Reduction potentials

### The hydrogen electrode

The potential difference between the electrodes of a cell is its **electromotive force**. The potential of a single electrode cannot be measured, so one is taken as a reference: the **standard hydrogen electrode** (platinum in a 1 M \(\ce{H+}\) solution with \(\ce{H2}\) at 1 bar), which is given 0 V. The **standard reduction potential**, <span class="nw">\(E^\circ\),</span> of an electrode is that of the cell it forms with the hydrogen electrode, under standard conditions (1 M, 1 bar, 25 °C). Tables write each pair as oxidised form/reduced form, and the potential always refers to the reduction half-reaction (for example, <span class="nw">\(\ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\)).</span>

| Pair | \(E^\circ\) (V) | Pair | \(E^\circ\) (V) |
| :--- | ---: | :--- | ---: |
| \(\ce{F2}/\ce{F-}\) | +2.87 | \(\ce{Cu^{2+}}/\ce{Cu}\) | +0.34 |
| \(\ce{MnO4-}/\ce{Mn^{2+}}\) | +1.51 | \(\ce{H+}/\ce{H2}\) | 0.00 |
| \(\ce{Au^{3+}}/\ce{Au}\) | +1.50 | \(\ce{Pb^{2+}}/\ce{Pb}\) | −0.13 |
| \(\ce{Cl2}/\ce{Cl-}\) | +1.36 | \(\ce{Sn^{2+}}/\ce{Sn}\) | −0.14 |
| \(\ce{Cr2O7^{2-}}/\ce{Cr^{3+}}\) | +1.33 | \(\ce{Ni^{2+}}/\ce{Ni}\) | −0.25 |
| \(\ce{O2}/\ce{H2O}\) | +1.23 | \(\ce{Fe^{2+}}/\ce{Fe}\) | −0.44 |
| \(\ce{Br2}/\ce{Br-}\) | +1.07 | \(\ce{Zn^{2+}}/\ce{Zn}\) | −0.76 |
| \(\ce{NO3-}/\ce{NO}\) | +0.96 | \(\ce{Al^{3+}}/\ce{Al}\) | −1.66 |
| \(\ce{Ag+}/\ce{Ag}\) | +0.80 | \(\ce{Mg^{2+}}/\ce{Mg}\) | −2.37 |
| \(\ce{Fe^{3+}}/\ce{Fe^{2+}}\) | +0.77 | \(\ce{Na+}/\ce{Na}\) | −2.71 |
| \(\ce{I2}/\ce{I-}\) | +0.54 | \(\ce{Li+}/\ce{Li}\) | −3.04 |

{{< margen pau >}}Oxidising and reducing power: P6 a) and P8 d).{{< /margen >}}

The **higher** <span class="nw">\(E^\circ\),</span> the greater the tendency of the oxidised form to be reduced: it is a **stronger oxidising agent** (<span class="nw">\(\ce{F2}\),</span> <span class="nw">\(\ce{MnO4-}\)).</span> The **lower** <span class="nw">\(E^\circ\),</span> the greater the tendency of the reduced form to be oxidised: it is a **stronger reducing agent** (the alkali metals, magnesium).

### The potential of a cell

In a cell, the electrode with the higher reduction potential acts as the cathode and the one with the lower, as the anode:

{{< formula >}}E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}{{< /formula >}}

{{< margen error >}}Multiplying the potential by the coefficient when balancing the electrons. The potential does not depend on the amount: the half-reaction is multiplied, \(E^\circ\) is not.{{< /margen >}}

For the Daniell cell: <span class="nw">\(E^\circ = 0.34 - (-0.76) = 1.10\ \mathrm{V}\).</span>

### Spontaneity

{{< margen pau >}}Predicting whether a reaction happens: P4 d), P5 d), P6 d), P8 and P9 a).{{< /margen >}}

The electrical energy a cell can provide is related to the Gibbs energy from topic 4:

{{< formula >}}\Delta G^\circ = -n\,F\,E^\circ{{< /formula >}}

where \(n\) is the number of moles of electrons exchanged and \(F = 96\,500\ \mathrm{C\,mol^{-1}}\) is the Faraday constant (the charge of one mole of electrons). If <span class="nw">\(E^\circ > 0\),</span> <span class="nw">\(\Delta G^\circ < 0\):</span> **the reaction is spontaneous** as written. If <span class="nw">\(E^\circ < 0\),</span> the reverse reaction is spontaneous.

{{< resuelto "8.5" "A magnesium-copper cell" >}}
A cell is built with Mg and Cu electrodes in 1 M solutions of their ions. Write the half-reactions and the notation, and calculate \(E^\circ\) and <span class="nw">\(\Delta G^\circ\).</span>
<!-- resolucion -->
Cu has the higher <span class="nw">\(E^\circ\):</span> it is the cathode. Anode: <span class="nw">\(\ce{Mg -> Mg^{2+} + 2 e-}\);</span> cathode: <span class="nw">\(\ce{Cu^{2+} + 2 e- -> Cu}\).</span> Notation: <span class="nw">\(\ce{Mg(s)} \mid \ce{Mg^{2+}} \parallel \ce{Cu^{2+}} \mid \ce{Cu(s)}\).</span>

\[
E^\circ = 0.34 - (-2.37) = 2.71\ \mathrm{V}
\]

\[
\Delta G^\circ = -2 \cdot 96\,500 \cdot 2.71 = -523\ \mathrm{kJ}
\]
{{< /resuelto >}}

{{< margen >}}With \(E^\circ\) in volts and \(F\) in C/mol, \(\Delta G\) comes out in joules.{{< /margen >}}

{{< resuelto "8.6" "Which metals dissolve in acid?" >}}
Is hydrogen given off when zinc is added to hydrochloric acid? And copper?
<!-- resolucion -->
<span class="nw">\(\ce{Zn + 2 H+ -> Zn^{2+} + H2}\):</span> <span class="nw">\(E^\circ = 0 - (-0.76) = +0.76\ \mathrm{V} > 0\):</span> yes, it reacts.

<span class="nw">\(\ce{Cu + 2 H+ -> Cu^{2+} + H2}\):</span> <span class="nw">\(E^\circ = 0 - 0.34 = -0.34\ \mathrm{V} < 0\):</span> it does not react. Metals with negative \(E^\circ\) displace hydrogen from acids; those with positive \(E^\circ\) (Cu, Ag, Au) do not. Copper does dissolve in nitric acid, because the oxidising agent is \(\ce{NO3-}\) <span class="nw">(\(E^\circ = 0.96\ \mathrm{V}\)).</span>
{{< /resuelto >}}

## 8.6 Electrolysis

{{< margen pau >}}Electrolysis: P11 and P20 to P25.{{< /margen >}}

In **electrolysis** an electric current is used to drive a **non-spontaneous** redox reaction: electrical energy is turned into chemical energy. It is carried out in an **electrolytic cell**, with two electrodes connected to a power supply and immersed in a molten or dissolved electrolyte, so that the ions can move.

{{< figura src="electrolisis-en.svg" alt="Electrolytic cell with molten sodium chloride and two electrodes connected to a power supply. Anions move to the positive electrode, the anode, where chloride is oxidised to chlorine; cations move to the negative one, the cathode, where sodium is reduced." ancho="280" pie="Electrolysis of molten sodium chloride. Cations move to the cathode, where they are reduced; anions, to the anode, where they are oxidised." >}}

{{< margen error >}}Thinking that the anode is always the negative terminal. In electrolysis the anode (oxidation) is connected to the positive terminal of the power supply; in a cell, the anode is the negative terminal.{{< /margen >}}

- **Cathode**, connected to the **negative** terminal: cations arrive and are **reduced**.
- **Anode**, connected to the **positive** terminal: anions arrive and are **oxidised**.

**Electrolysis in aqueous solution.** In solution, water can also react: at the cathode it can be reduced to \(\ce{H2}\) and at the anode, oxidised to <span class="nw">\(\ce{O2}\).</span> For example, when aqueous \(\ce{CuSO4}\) is electrolysed, copper is deposited at the cathode and oxygen is given off at the anode: <span class="nw">\(\ce{2 H2O -> O2 + 4 H+ + 4 e-}\).</span>

### Faraday's laws

{{< margen nota "Faraday, 1833" >}}He found that the mass deposited is proportional to the charge that passes. The explanation came later: each ion needs a fixed number of electrons.{{< /margen >}}

The amount of substance deposited or given off at an electrode is proportional to the charge that flows, <span class="nw">\(Q = I\,t\).</span> If each ion exchanges \(n\) electrons:

{{< formula >}}m = \frac{I\,t}{n\,F}\,M{{< /formula >}}

where \(M\) is the molar mass. The reasoning is always the same: charge → moles of electrons <span class="nw">(\(Q/F\))</span> → moles of substance (dividing by <span class="nw">\(n\))</span> → mass or volume.

{{< margen nota "Example 8.7" >}}Chromium plating: passing 10 A for 1 h through a \(\ce{Cr^{3+}}\) solution, <span class="nw">\(Q = 36\,000\ \mathrm{C}\),</span> 0.373 mol of electrons. With <span class="nw">\(\ce{Cr^{3+} + 3 e- -> Cr}\),</span> 0.124 mol of Cr are deposited: <span class="nw">\(m = 0.124 \cdot 52 = 6.5\ \mathrm{g}\).</span>{{< /margen >}}

{{< margen >}}Parts in series receive the same charge: if two cells are connected, the moles of electrons are the same in both.{{< /margen >}}

**Applications.** Electrolysis is used to obtain very reactive metals that cannot be extracted any other way (sodium, magnesium, aluminium); to refine copper to 99.99 % purity; to obtain chlorine, hydrogen and caustic soda from brine; and to coat objects with a thin layer of another metal (**electroplating**: chromium, nickel, silver and gold plating).

## 8.7 Batteries, fuel cells and corrosion

### Cells and batteries

- **Primary cells** cannot be recharged: the alkaline cell (zinc and manganese dioxide, 1.5 V) or silver and lithium button cells.
- **Batteries** or secondary cells are rechargeable: when charged, an external current reverses the reaction (it is an electrolysis). Examples are the lead-acid car battery and the **lithium-ion** batteries of phones and electric cars, in which \(\ce{Li+}\) ions move from one electrode to the other.

### Fuel cells

{{< margen nota "Advantage" >}}Their only product is water and their efficiency is higher than that of a combustion engine. The drawback is producing and storing the hydrogen.{{< /margen >}}

In a **fuel cell** the reactants are supplied continuously from outside. The most common uses hydrogen and oxygen: at the anode, <span class="nw">\(\ce{2 H2 -> 4 H+ + 4 e-}\);</span> at the cathode, <span class="nw">\(\ce{O2 + 4 H+ + 4 e- -> 2 H2O}\).</span> The overall reaction is <span class="nw">\(\ce{2 H2 + O2 -> 2 H2O}\),</span> with <span class="nw">\(E^\circ = 1.23\ \mathrm{V}\).</span>

### Corrosion and how to prevent it

{{< margen pau >}}Corrosion and sacrificial anodes: P25.{{< /margen >}}

**Corrosion** is the oxidation of a metal by its surroundings. Iron, in the presence of water and oxygen, forms a tiny cell: some areas of the metal act as the anode <span class="nw">(\(\ce{Fe -> Fe^{2+} + 2 e-}\))</span> and others as the cathode, where oxygen is reduced; the \(\ce{Fe^{2+}}\) ends up forming hydrated iron(III) oxide, rust. It is prevented:

- by sealing the metal with **paint**, plastic or oil;
- by coating it with a metal that passivates or that is oxidised before iron: **galvanising** is a zinc coating;
- with **sacrificial anodes**: pieces of a more reactive metal (Zn, Mg, Al) attached to the iron, which are oxidised instead of it; the iron acts as the cathode and is protected (**cathodic protection**). They are used on ships, pipelines and tanks.

## How the PAU asks it {.pau}

Six of the 25 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer. If not given, <span class="nw">\(F = 96\,500\ \mathrm{C\,mol^{-1}}\).</span>

{{< pau n="1" ref="June 2023 · Reserve" apartado="Question B2" >}}
Explain whether the following statements are true or false: *a)* All combustion reactions are redox processes. *b)* The oxidising agent is the species that donates electrons in a redox process. *c)* When \(\ce{HNO3}\) is converted into NO, the nitrogen is oxidised.
<!-- solucion -->
*a)* True: the fuel is oxidised and \(\ce{O2}\) is reduced. *b)* False: the oxidising agent accepts electrons (and is reduced). *c)* False: N goes from +5 to +2; it is reduced.
{{< /pau >}}

{{< pau n="4" ref="June 2026 · Reserve 1" apartado="Question 2B" >}}
A cell is built with an electrode of metallic zinc immersed in a \(\ce{Zn(NO3)2}\) solution and another electrode of metallic silver immersed in an \(\ce{AgNO3}\) solution. *a)* Identify and write the oxidation and reduction half-reactions of the cell. *b)* Write the cell notation. *c)* Write the balanced overall reaction and calculate the standard potential of the cell. *d)* Explain whether a piece of metallic silver will dissolve in a \(\ce{Zn(NO3)2}\) solution. Data: <span class="nw">\(E^\circ(\ce{Zn^{2+}}/\ce{Zn}) = -0.76\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{Ag+}/\ce{Ag}) = 0.80\ \mathrm{V}\).</span>
<!-- solucion -->
*a)* Oxidation (anode): <span class="nw">\(\ce{Zn -> Zn^{2+} + 2 e-}\);</span> reduction (cathode): <span class="nw">\(\ce{Ag+ + e- -> Ag}\).</span> *b)* <span class="nw">\(\ce{Zn(s)} \mid \ce{Zn^{2+}(aq)} \parallel \ce{Ag+(aq)} \mid \ce{Ag(s)}\).</span> *c)* <span class="nw">\(\ce{Zn + 2 Ag+ -> Zn^{2+} + 2 Ag}\);</span> <span class="nw">\(E^\circ = 0.80 - (-0.76) = 1.56\ \mathrm{V}\).</span> *d)* No: for <span class="nw">\(\ce{2 Ag + Zn^{2+} -> 2 Ag+ + Zn}\),</span> <span class="nw">\(E^\circ = -0.76 - 0.80 = -1.56\ \mathrm{V} < 0\).</span>
{{< /pau >}}

{{< pau n="8" ref="June 2025 · Reserve 2" apartado="Question 2A" >}}
Given the following standard reduction potentials: <span class="nw">\(E^\circ(\ce{Cu^{2+}}/\ce{Cu}) = +0.34\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{Ni^{2+}}/\ce{Ni}) = -0.25\ \mathrm{V}\);</span> <span class="nw">\(E^\circ(\ce{HNO3}/\ce{NO}) = +0.96\ \mathrm{V}\).</span> Explain which of the following statements are true or false: *a)* When a piece of metallic Cu is put into nitric acid <span class="nw">(\(\ce{HNO3}\)),</span> the Cu goes into solution as \(\ce{Cu^{2+}}\) ions. *b)* When metallic Ni is put into a \(\ce{Cu^{2+}}\) solution, the Ni is oxidised to <span class="nw">\(\ce{Ni^{2+}}\).</span> *c)* If metallic Ni is added to a nitric acid solution, the Ni is not oxidised. *d)* \(\ce{HNO3}\) is the most oxidising species.
<!-- solucion -->
*a)* True: <span class="nw">\(E^\circ = 0.96 - 0.34 = 0.62\ \mathrm{V} > 0\).</span> *b)* True: <span class="nw">\(E^\circ = 0.34 - (-0.25) = 0.59\ \mathrm{V}\).</span> *c)* False: <span class="nw">\(E^\circ = 0.96 - (-0.25) = 1.21\ \mathrm{V}\);</span> it is oxidised. *d)* True: it has the highest reduction potential.
{{< /pau >}}

{{< pau n="14" ref="July 2025 · Main exam" apartado="Question 3B" >}}
When hydrochloric acid (HCl) reacts with potassium dichromate <span class="nw">(\(\ce{K2Cr2O7}\)),</span> chromium trichloride <span class="nw">(\(\ce{CrCl3}\)),</span> dichlorine <span class="nw">(\(\ce{Cl2}\)),</span> potassium chloride (KCl) and water <span class="nw">(\(\ce{H2O}\))</span> are formed. *a)* Balance the molecular equation by the ion-electron method. *b)* What volume of HCl of 37 % purity by mass and density 1.19 g·mL⁻¹ will be needed for 7 g of \(\ce{K2Cr2O7}\) to react? Data: relative atomic masses: H = 1; O = 16; Cl = 35.5; K = 39; Cr = 52.
<!-- solucion -->
*a)* Reduction: <span class="nw">\(\ce{Cr2O7^{2-} + 14 H+ + 6 e- -> 2 Cr^{3+} + 7 H2O}\);</span> oxidation: <span class="nw">\(\ce{2 Cl- -> Cl2 + 2 e-}\)</span> (×3). Molecular:

\[
\ce{K2Cr2O7 + 14 HCl -> 2 CrCl3 + 3 Cl2 + 2 KCl + 7 H2O}
\]

*b)* <span class="nw">\(7/294 = 0.0238\) mol</span> of dichromate; of HCl, <span class="nw">\(14 \cdot 0.0238 = 0.333\) mol,</span> 12.2 g. Of solution: <span class="nw">\(12.2/0.37 = 32.9\) g,</span> which take up <span class="nw">\(32.9/1.19 = 27.6\) mL.</span>
{{< /pau >}}

{{< pau n="17" ref="June 2023 · Reserve" apartado="Question C4" >}}
Potassium permanganate reacts with hydrogen peroxide in sulfuric acid solution to give manganese(II) sulfate, water, oxygen and potassium sulfate:

\[
\begin{aligned}
&\ce{KMnO4 + H2O2 + H2SO4 ->}\\
&\quad\ce{MnSO4 + H2O + O2 + K2SO4}
\end{aligned}
\]

*a)* Balance the ionic and molecular equations by the ion-electron method. *b)* If 20 mL of a 0.2 M \(\ce{KMnO4}\) solution are used to titrate 100 mL of <span class="nw">\(\ce{H2O2}\),</span> what is the concentration of the <span class="nw">\(\ce{H2O2}\)?</span>
<!-- solucion -->
*a)* Reduction: <span class="nw">\(\ce{MnO4- + 8 H+ + 5 e- -> Mn^{2+} + 4 H2O}\)</span> (×2); oxidation: <span class="nw">\(\ce{H2O2 -> O2 + 2 H+ + 2 e-}\)</span> (×5).

\[
\ce{2 MnO4- + 5 H2O2 + 6 H+ -> 2 Mn^{2+} + 5 O2 + 8 H2O}
\]

\[
\begin{aligned}
&\ce{2 KMnO4 + 5 H2O2 + 3 H2SO4 ->}\\
&\quad\ce{2 MnSO4 + 5 O2 + K2SO4 + 8 H2O}
\end{aligned}
\]

*b)* <span class="nw">\(0.020 \cdot 0.2 = 4.0\cdot 10^{-3}\) mol</span> of <span class="nw">\(\ce{MnO4-}\);</span> of <span class="nw">\(\ce{H2O2}\),</span> <span class="nw">\(\tfrac{5}{2} \cdot 4.0\cdot 10^{-3} = 0.010\) mol</span> in 0.100 L: 0.10 M.
{{< /pau >}}

{{< pau n="22" ref="July 2025 · Reserve 1" apartado="Question 3B" >}}
We want to silver-plate a teapot with 15 g of silver by passing a current of 5 A through an aqueous \(\ce{AgNO3}\) solution. *a)* Write the reduction half-reaction and calculate the time needed. *b)* Find the amount of gold that will be deposited from an \(\ce{AuCl3}\) solution, using the same current as in the previous part for 45 min. Write the corresponding half-reaction. Data: <span class="nw">\(F = 96\,500\ \mathrm{C\,mol^{-1}}\);</span> relative atomic masses: Ag = 108; Au = 197.
<!-- solucion -->
*a)* <span class="nw">\(\ce{Ag+ + e- -> Ag}\).</span> <span class="nw">\(15/108 = 0.139\) mol</span> of Ag and of electrons: <span class="nw">\(Q = 0.139 \cdot 96\,500 = 1.34\cdot 10^{4}\ \mathrm{C}\);</span> <span class="nw">\(t = Q/I = 2681\ \mathrm{s}\),</span> about 44.7 min.

*b)* <span class="nw">\(\ce{Au^{3+} + 3 e- -> Au}\).</span> <span class="nw">\(Q = 5 \cdot 2700 = 13\,500\ \mathrm{C}\),</span> 0.140 mol of electrons and <span class="nw">\(0.140/3 = 0.0466\) mol</span> of Au: 9.19 g.
{{< /pau >}}

All 25 PAU questions, 17 more exercises and the solutions to all of them are in the topic PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Redox**

Oxidation: loss of electrons (the oxidation number goes up). Reduction: gain (it goes down). The oxidising agent is reduced; the reducing agent is oxidised.

**Ion-electron method**

Half-reactions → balance atoms → O with <span class="nw">\(\ce{H2O}\),</span> H with \(\ce{H+}\) (in basic solution, with \(\ce{OH-}\) and <span class="nw">\(\ce{H2O}\))</span> → charge with \(e^-\) → equalise electrons and add → molecular equation.

<span class="nw">\(\ce{MnO4-}\):</span> to \(\ce{Mn^{2+}}\) (5 e⁻) in acid; to \(\ce{MnO2}\) (3 e⁻) in base. <span class="nw">\(\ce{Cr2O7^{2-}}\):</span> to \(\ce{Cr^{3+}}\) (6 e⁻).

**Cells**

Anode: oxidation, − terminal. Cathode: reduction, + terminal. Notation: anode | ion ‖ ion | cathode.

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Potential and spontaneity</p><p><span class="nw">\(E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}\)</span> · <span class="nw">\(\Delta G^\circ = -nFE^\circ\):</span> spontaneous if <span class="nw">\(E^\circ > 0\).</span></p></div>
<!-- columna -->
**Potentials**

Higher <span class="nw">\(E^\circ\):</span> stronger oxidising agent. Lower <span class="nw">\(E^\circ\):</span> stronger reducing agent. Metals with \(E^\circ < 0\) displace \(\ce{H2}\) from acids.

**Electrolysis**

A non-spontaneous reaction driven by a current. Cathode (−): reduction. Anode (+): oxidation.

<span class="nw">\(m = \frac{I\,t}{n\,F}\,M\)</span> · charge → moles of \(e^-\) → moles → mass.

**Corrosion**

Paint, galvanising, sacrificial anodes (Zn, Mg, Al).

**Ideas that often come up**

- The oxidising agent gains electrons.
- \(E^\circ\) is not multiplied by the coefficients.
- In a cell the anode is −; in electrolysis, +.
- The electrolyte must be molten or dissolved.
{{< /resumen >}}
