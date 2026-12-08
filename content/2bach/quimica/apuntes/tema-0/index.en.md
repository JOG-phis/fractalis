---
title: "Topic 0: Nomenclature and chemical calculations"
description: "Topic 0 of Chemistry in the 2nd year of Bachillerato (revision of year 1): inorganic nomenclature following IUPAC 2005, the mole, gases, solutions, stoichiometry (limiting reactant, purity and yield) and how it comes up in the PAU in Andalusia."
summary: "Revision of year 1: inorganic nomenclature, the mole, gases, solutions and reaction calculations, with PAU exam questions."
date: 2026-12-01
weight: 1
tema: 0
materia: ["quimica"]
pdf: "apuntes-formulacion-calculos.pdf"
paginas: 18
tags: ["inorganic nomenclature", "mole", "gases", "solutions", "stoichiometry"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Revision of year 1"
  pregunta: "How much commercial hydrochloric acid do you need to measure out to make a quarter of a litre of 0.5 molar solution?"
  texto: "Before talking about atoms, bonds or equilibria you need two things: to write and read formulas, and to count particles in moles. With that you can solve half of any chemistry problem."
  figura: "apertura-en.svg"
  figura_alt: "Top: a bottle of commercial hydrochloric acid (37 %, 1.19 g/mL), a pipette used to measure 10.4 mL and a 250 mL volumetric flask with the 0.5 M solution. Bottom: the mole route: grams of A, divided by the molar mass, moles of A; with the coefficients, moles of B; times the molar mass, grams of B."
  cita:
    texto: "Nothing is created, either in the operations of art or in those of nature, and it can be taken as a principle that in every operation there is an equal quantity of matter before and after the operation."
    autor: "Antoine Lavoisier"
    obra: "*Traité élémentaire de chimie*, 1789 (own translation)"
  pau:
    n: 42
    de: 42
    texto: "Andalusian PAU papers since 2020 ask you to name or write the formulas of inorganic compounds. And almost every problem starts with a calculation in moles."
---

{{< katex >}}

## 0.1 Inorganic nomenclature

{{< margen pau >}}Until 2024, question A1 or A2: six compounds, usually four inorganic and two organic. Since 2025, the last part of question 5. Practise with P1 to P6.{{< /margen >}}
{{< margen nota "In Spanish" >}}The PDF and the PAU use the Spanish names. In Spanish the name is read the other way round from the formula: \(\ce{FeCl3}\) is *cloruro de hierro(III)*, “chloride of iron(III)”.{{< /margen >}}

In the PAU, compounds are named and formulated following the IUPAC 2005 recommendations. This section revises what you already know from year 4 of ESO and year 1 of Bachillerato, arranged for quick reference: first oxidation numbers, then the three ways of naming and, finally, each family of compounds. The names here are the English IUPAC names.

### Oxidation numbers

The **oxidation number** of an element in a compound is the charge each atom would have if all the bonds were ionic. Four rules are used to work it out:

- In elements <span class="nw">(\(\ce{Fe}\),</span> <span class="nw">\(\ce{O2}\),</span> <span class="nw">\(\ce{P4}\))</span> it is zero.
- Oxygen has <span class="nw">\(-2\),</span> except in peroxides \((-1)\) and with fluorine.
- Hydrogen has \(+1\) with non-metals and \(-1\) in metal hydrides.
- The oxidation numbers add up to zero in a neutral compound and to the charge in an ion.

{{< margen error >}}Mixing up the oxidation number of the central atom and the charge of the ion. In \(\ce{SO4^2-}\) sulfur has <span class="nw">\(+6\);</span> the charge of the ion is <span class="nw">\(2-\).</span>{{< /margen >}}
{{< margen >}}With these rules, in <span class="nw">\(\ce{K2Cr2O7}\):</span> <span class="nw">\(2(+1) + 2x + 7(-2) = 0\),</span> so chromium has <span class="nw">\(x = +6\).</span>{{< /margen >}}

These are the most common oxidation numbers in the PAU:

| Metals | | Oxidation number |
| :--- | :--- | :--- |
| **Group 1 and silver** | <span class="nw">\(\ce{Li}\),</span> <span class="nw">\(\ce{Na}\),</span> <span class="nw">\(\ce{K}\),</span> <span class="nw">\(\ce{Rb}\),</span> <span class="nw">\(\ce{Cs}\),</span> \(\ce{Ag}\) | \(+1\) |
| **Group 2, zinc and cadmium** | <span class="nw">\(\ce{Be}\),</span> <span class="nw">\(\ce{Mg}\),</span> <span class="nw">\(\ce{Ca}\),</span> <span class="nw">\(\ce{Sr}\),</span> <span class="nw">\(\ce{Ba}\),</span> <span class="nw">\(\ce{Zn}\),</span> \(\ce{Cd}\) | \(+2\) |
| **Aluminium** | \(\ce{Al}\) | \(+3\) |
| **Copper and mercury** | <span class="nw">\(\ce{Cu}\),</span> \(\ce{Hg}\) | <span class="nw">\(+1\),</span> \(+2\) |
| **Gold** | \(\ce{Au}\) | <span class="nw">\(+1\),</span> \(+3\) |
| **Iron, cobalt, nickel** | <span class="nw">\(\ce{Fe}\),</span> <span class="nw">\(\ce{Co}\),</span> \(\ce{Ni}\) | <span class="nw">\(+2\),</span> \(+3\) |
| **Tin, lead, platinum** | <span class="nw">\(\ce{Sn}\),</span> <span class="nw">\(\ce{Pb}\),</span> \(\ce{Pt}\) | <span class="nw">\(+2\),</span> \(+4\) |
| **Chromium** | \(\ce{Cr}\) | <span class="nw">\(+2\),</span> <span class="nw">\(+3\),</span> \(+6\) |
| **Manganese** | \(\ce{Mn}\) | <span class="nw">\(+2\),</span> <span class="nw">\(+3\),</span> <span class="nw">\(+4\),</span> <span class="nw">\(+6\),</span> \(+7\) |

| Non-metals | | Negative · positive |
| :--- | :--- | :--- |
| **Halogens** | \(\ce{F}\) (only <span class="nw">\(-1\));</span> <span class="nw">\(\ce{Cl}\),</span> <span class="nw">\(\ce{Br}\),</span> \(\ce{I}\) | \(-1\) · <span class="nw">\(+1\),</span> <span class="nw">\(+3\),</span> <span class="nw">\(+5\),</span> \(+7\) |
| **Chalcogens** | \(\ce{O}\) <span class="nw">\((-2)\);</span> <span class="nw">\(\ce{S}\),</span> <span class="nw">\(\ce{Se}\),</span> \(\ce{Te}\) | \(-2\) · <span class="nw">\(+4\),</span> \(+6\) |
| **Pnictogens** | <span class="nw">\(\ce{N}\);</span> <span class="nw">\(\ce{P}\),</span> <span class="nw">\(\ce{As}\),</span> \(\ce{Sb}\) | \(-3\) · <span class="nw">\(+3\),</span> \(+5\) |
| **Carbon group** | <span class="nw">\(\ce{C}\),</span> \(\ce{Si}\) | \(-4\) · \(+4\) |
| **Boron** | \(\ce{B}\) | \(-3\) · \(+3\) |

### Three ways of naming

{{< margen pau >}}In the PAU any correct IUPAC name is accepted. If the question gives a name, just write the formula; if it gives the formula, one name is enough.{{< /margen >}}

IUPAC accepts three nomenclatures for binary compounds and hydroxides. All three describe the same compound; what changes is how the proportion of the elements is shown:

| Nomenclature | How it shows the proportion | \(\ce{Fe2O3}\) |
| :--- | :--- | :--- |
| **Compositional** | Multiplying prefixes: mono-, di-, tri-, tetra-, penta-, hexa-, hepta-… | diiron trioxide |
| **With oxidation number** | Oxidation number of the element in Roman numerals, in brackets and with no space | iron(III) oxide |
| **With charge number** | Charge of the cation in Arabic numerals, with its sign | iron(3+) oxide |

The last two are only used if the element written on the left is a metal, and if the metal has only one oxidation number it is not given: \(\ce{Al2O3}\) is *aluminium oxide*. For compounds of two non-metals the prefixes are used: \(\ce{N2O5}\) is *dinitrogen pentaoxide*.

**The order.** In the formula the less electronegative element is written first, and in English the name follows the same order: *sodium chloride*, <span class="nw">\(\ce{NaCl}\).</span> IUPAC sets the order with a sequence of electronegativities in which oxygen comes after the halogens, which are more electronegative than it. That is why compounds of oxygen and a halogen are *oxygen halides*: <span class="nw">\(\ce{OF2}\),</span> <span class="nw">\(\ce{O3Cl2}\).</span>

### Binary compounds

{{< margen pau >}}\(\ce{O3Cl2}\) and \(\ce{O3I2}\) have come up in P4 and P3: they are named as oxygen halides.{{< /margen >}}

| Type | Formula | Examples |
| :--- | :--- | :--- |
| **Oxides** | \(\mathrm{X_2O}_n\) | <span class="nw">\(\ce{Fe2O3}\):</span> iron(III) oxide; <span class="nw">\(\ce{PbO2}\):</span> lead(IV) oxide; <span class="nw">\(\ce{N2O5}\):</span> dinitrogen pentaoxide; <span class="nw">\(\ce{Mn2O7}\):</span> manganese(VII) oxide |
| **Oxygen halides** | \(\mathrm{O}_m\mathrm{X}_n\) | <span class="nw">\(\ce{OF2}\):</span> oxygen difluoride; <span class="nw">\(\ce{O3Cl2}\):</span> trioxygen dichloride; <span class="nw">\(\ce{O5Br2}\):</span> pentaoxygen dibromide |
| **Peroxides** | \(\mathrm{M_2(O_2)}_n\) | <span class="nw">\(\ce{H2O2}\):</span> hydrogen peroxide; <span class="nw">\(\ce{Na2O2}\):</span> sodium peroxide; <span class="nw">\(\ce{BaO2}\):</span> barium peroxide |
| **Metal hydrides** | \(\mathrm{MH}_n\) | <span class="nw">\(\ce{CaH2}\):</span> calcium hydride; <span class="nw">\(\ce{PbH4}\):</span> lead(IV) hydride or lead tetrahydride |
| **Hydrides of groups 13, 14 and 15** | \(\mathrm{XH}_n\) | <span class="nw">\(\ce{NH3}\):</span> ammonia (azane); <span class="nw">\(\ce{CH4}\):</span> methane; <span class="nw">\(\ce{PH3}\):</span> phosphane; <span class="nw">\(\ce{SiH4}\):</span> silane; <span class="nw">\(\ce{BH3}\):</span> borane |
| **Hydrogen halides and chalcogenides** | <span class="nw">\(\ce{HX}\),</span> \(\ce{H2X}\) | <span class="nw">\(\ce{HCl}\):</span> hydrogen chloride; <span class="nw">\(\ce{H2S}\):</span> hydrogen sulfide; <span class="nw">\(\ce{H2Se}\):</span> hydrogen selenide. In solution: hydrochloric acid, hydrosulfuric acid |
| **Binary salts** | \(\mathrm{M}_a\mathrm{X}_b\) | <span class="nw">\(\ce{FeCl3}\):</span> iron(III) chloride; <span class="nw">\(\ce{Sb2S5}\):</span> antimony(V) sulfide; <span class="nw">\(\ce{Ag2Se}\):</span> silver selenide; <span class="nw">\(\ce{PCl5}\):</span> phosphorus pentachloride; <span class="nw">\(\ce{SF6}\):</span> sulfur hexafluoride |

{{< margen error >}}Simplifying a peroxide. The \(\ce{O2^2-}\) group does not split: \(\ce{BaO2}\) is not simplified to <span class="nw">\(\ce{BaO}\),</span> and \(\ce{Na2O2}\) is not <span class="nw">\(\ce{NaO}\).</span>{{< /margen >}}

To write a formula from oxidation numbers, swap them: the oxidation number of each element becomes the subscript of the other and, if possible, simplify. Antimony(V) sulfide: \(\ce{Sb^{5+}}\) and \(\ce{S^{2-}}\) give <span class="nw">\(\ce{Sb2S5}\).</span> Lead(IV) oxide: <span class="nw">\(\ce{Pb2O4}\),</span> which simplifies to <span class="nw">\(\ce{PbO2}\).</span>

### Hydroxides

{{< margen >}}Mercury(I) is the double cation <span class="nw">\(\ce{Hg2^2+}\):</span> mercury(I) chloride is \(\ce{Hg2Cl2}\) and mercury(I) sulfate, <span class="nw">\(\ce{Hg2SO4}\).</span>{{< /margen >}}

They are made of a metal cation and the hydroxide anion, <span class="nw">\(\ce{OH-}\).</span> The formula is <span class="nw">\(\mathrm{M(OH)}_n\),</span> with as many \(\ce{OH}\) groups as the oxidation number of the metal, and they are named like binary compounds: <span class="nw">\(\ce{Cr(OH)3}\),</span> *chromium(III) hydroxide* or *chromium trihydroxide*; <span class="nw">\(\ce{Sn(OH)4}\),</span> *tin(IV) hydroxide*; <span class="nw">\(\ce{Cd(OH)2}\),</span> *cadmium hydroxide*.

### Oxoacids

{{< margen nota "Other names" >}}IUPAC also accepts hydrogen nomenclature: \(\ce{H2SO4}\) is *dihydrogen(tetraoxidosulfate)*. In the PAU the traditional name is enough.{{< /margen >}}

They contain hydrogen, oxygen and a non-metal (or a transition metal with a high oxidation number). IUPAC accepts their traditional names, which show the oxidation number of the central element with prefixes and suffixes:

| Element | Ox. no. | Formula | Name |
| :--- | :--- | :--- | :--- |
| <span class="nw">\(\ce{Cl}\),</span> <span class="nw">\(\ce{Br}\),</span> \(\ce{I}\) | \(+1\) / \(+3\) | \(\ce{HClO}\) / \(\ce{HClO2}\) | hypochlorous acid / chlorous acid |
| | \(+5\) / \(+7\) | \(\ce{HClO3}\) / \(\ce{HClO4}\) | chloric acid / perchloric acid <span class="nw">(\(\ce{HIO4}\):</span> periodic) |
| <span class="nw">\(\ce{S}\),</span> \(\ce{Se}\) | \(+4\) / \(+6\) | \(\ce{H2SO3}\) / \(\ce{H2SO4}\) | sulfurous acid / sulfuric acid |
| \(\ce{N}\) | \(+3\) / \(+5\) | \(\ce{HNO2}\) / \(\ce{HNO3}\) | nitrous acid / nitric acid |
| <span class="nw">\(\ce{P}\),</span> \(\ce{As}\) | \(+3\) / \(+5\) | \(\ce{H3PO3}\) / \(\ce{H3PO4}\) | phosphorous acid / phosphoric acid <span class="nw">(\(\ce{H3AsO4}\):</span> arsenic) |
| \(\ce{C}\) | \(+4\) | \(\ce{H2CO3}\) | carbonic acid |
| \(\ce{B}\) | \(+3\) | \(\ce{H3BO3}\) | boric acid |
| \(\ce{Cr}\) | \(+6\) | \(\ce{H2CrO4}\) / \(\ce{H2Cr2O7}\) | chromic acid / dichromic acid |
| \(\ce{Mn}\) | \(+6\) / \(+7\) | \(\ce{H2MnO4}\) / \(\ce{HMnO4}\) | manganic acid / permanganic acid |

**How to write them.** If the oxidation number \(n\) of the central element is odd, the acid has one hydrogen: <span class="nw">\(\mathrm{HXO}_{(n+1)/2}\).</span> If it is even, it has two: <span class="nw">\(\mathrm{H_2XO}_{(n+2)/2}\).</span> Phosphorus, arsenic and boron have three: <span class="nw">\(\mathrm{H_3XO}_{(n+3)/2}\).</span> For example, periodic acid: iodine with <span class="nw">\(+7\),</span> <span class="nw">\(\ce{HIO4}\);</span> arsenic acid: arsenic with <span class="nw">\(+5\),</span> <span class="nw">\(\ce{H3AsO4}\).</span>

### Oxoanions and oxosalts

{{< margen error >}}Forgetting the brackets: iron(III) nitrate is <span class="nw">\(\ce{Fe(NO3)3}\),</span> not <span class="nw">\(\mathrm{FeNO_{33}}\).</span>{{< /margen >}}

When an oxoacid loses its hydrogens, an **oxoanion** is left, with as many negative charges as hydrogens it has lost. The ending changes: *-ous* becomes *-ite* and *-ic* becomes *-ate*. An **oxosalt** is a metal cation (or ammonium, <span class="nw">\(\ce{NH4+}\))</span> combined with an oxoanion, and it is named “metal oxoanion”: iron(III) sulfate.

{{< formula >}}\begin{aligned}\ce{HClO3} &\to \ce{ClO3-}\ \text{(chlorate)}\\ \ce{H2SO4} &\to \ce{SO4^2-}\ \text{(sulfate)}\\ \ce{H3PO4} &\to \ce{PO4^3-}\ \text{(phosphate)}\end{aligned}{{< /formula >}}

To write the formula, cross over the charges of the cation and the anion, as with binary compounds. If there is more than one oxoanion, it goes in brackets.

**Acid salts.** If the acid loses only some of its hydrogens, the anion keeps the rest and takes the prefix *hydrogen-*: <span class="nw">\(\ce{HCO3-}\),</span> hydrogencarbonate; <span class="nw">\(\ce{HSO4-}\),</span> hydrogensulfate; <span class="nw">\(\ce{H2PO4-}\),</span> dihydrogenphosphate.

{{< margen >}}In a salt, the charge of the oxoanion is the number of hydrogens the acid had: \(\ce{H2SO4}\) → <span class="nw">\(\ce{SO4^2-}\).</span>{{< /margen >}}

{{< resuelto "0.1" "From name to formula, and back" >}}
Write the formula or the name: *a)* iron(III) sulfate; *b)* aluminium bromate; *c)* sodium hydrogencarbonate; *d)* <span class="nw">\(\ce{Cu(BrO2)2}\);</span> *e)* <span class="nw">\(\ce{K2Cr2O7}\).</span>
<!-- resolucion -->
*a)* \(\ce{Fe^{3+}}\) and <span class="nw">\(\ce{SO4^2-}\):</span> crossing over the charges gives <span class="nw">\(\ce{Fe2(SO4)3}\).</span>

*b)* Bromine in bromate has <span class="nw">\(+5\):</span> bromic acid <span class="nw">\(\ce{HBrO3}\),</span> anion <span class="nw">\(\ce{BrO3-}\).</span> With <span class="nw">\(\ce{Al^{3+}}\):</span> <span class="nw">\(\ce{Al(BrO3)3}\).</span>

*c)* Carbonic acid <span class="nw">\(\ce{H2CO3}\);</span> if it loses one hydrogen, <span class="nw">\(\ce{HCO3-}\).</span> With <span class="nw">\(\ce{Na+}\):</span> <span class="nw">\(\ce{NaHCO3}\).</span>

*d)* The \(\ce{BrO2-}\) anion has charge <span class="nw">\(1-\);</span> there are two, so copper has <span class="nw">\(+2\).</span> Bromine has <span class="nw">\(+3\):</span> bromous acid, bromite anion. It is *copper(II) bromite*.

*e)* Chromium has \(+6\) in an anion with two chromium atoms, <span class="nw">\(\ce{Cr2O7^2-}\):</span> it is *potassium dichromate*.
{{< /resuelto >}}

## 0.2 Amount of substance: the mole

Atoms and molecules are so small that they cannot be counted one by one. In chemistry they are counted in batches: the **mole** is the amount of substance that contains \(6.022\times 10^{23}\) elementary entities (atoms, molecules, ions…). That number is the **Avogadro constant**:

{{< formula >}}N_A = 6.022\times 10^{23}\ \mathrm{mol^{-1}}{{< /formula >}}

### Atomic mass, molecular mass and molar mass

{{< margen >}}Since 2019 the mole has been defined by fixing the exact value of the Avogadro constant: <span class="nw">\(N_A = 6.022\,140\,76\times 10^{23}\ \mathrm{mol^{-1}}\).</span>{{< /margen >}}

The **relative atomic mass** of an element is the average mass of its atoms in atomic mass units (u). The **molecular mass** of a compound is the sum of the atomic masses of the atoms in its formula: for <span class="nw">\(\ce{H2SO4}\),</span> <span class="nw">\(2\times 1 + 32 + 4\times 16 = 98\ \mathrm{u}\).</span>

The **molar mass** \(M\) is the mass of one mole. It has the same number as the molecular mass, but in grams per mole: <span class="nw">\(M(\ce{H2SO4}) = 98\ \mathrm{g\,mol^{-1}}\).</span> With it you go from grams to moles and from moles to particles:

{{< formula >}}n = \frac{m}{M} \qquad\qquad N = n\cdot N_A{{< /formula >}}

{{< margen error >}}Mixing up molecules and atoms. A mole of \(\ce{H2O}\) has \(N_A\) molecules, but \(3\,N_A\) atoms and \(2\,N_A\) hydrogen atoms.{{< /margen >}}
{{< margen pau >}}Questions on moles, molecules and atoms: P7, P8 and P9.{{< /margen >}}

The subscripts in the formula tell you how many atoms of each element there are in each molecule, and therefore how many moles of atoms there are in each mole of compound.

{{< figura src="mol-en.svg" alt="The mole, in a circle in the middle, joined by two-way arrows to four boxes: mass (n = m/M), particles (n = N/NA), a gas with its pressure, volume and temperature (n = pV/RT) and the volume of a solution (n = c·V)." ancho="470" pie="The mole is at the centre of every calculation. Each arrow works both ways: multiplying or dividing." >}}

{{< margen nota "Example 0.2" >}}How many hydrogen atoms are there in 5 g of ammonia? With <span class="nw">\(M(\ce{NH3}) = 17\ \mathrm{g\,mol^{-1}}\),</span> that is 0.294 mol of molecules and, since each one has three hydrogen atoms, <span class="nw">\(N_{\mathrm{H}} = 3\times 0.294\times 6.022\times 10^{23} = 5.31\times 10^{23}\).</span>{{< /margen >}}

### Percentage composition and empirical formula

The **percentage composition** gives the percentage by mass of each element in a compound. It is found by dividing the mass of each element in one mole by the molar mass.

{{< margen >}}If the last step gives a number such as 1.5 or 2.5, multiply everything by 2; if it gives 1.33, by 3.{{< /margen >}}

The other way round, the composition gives the **empirical formula**, the simplest ratio of atoms:

1. Take 100 g of compound: the percentages become grams.
2. Divide by the atomic mass of each element: moles of atoms.
3. Divide them all by the smallest, to get whole numbers.

The **molecular formula** is a multiple of the empirical formula, <span class="nw">\((\text{empirical})_k\).</span> To find \(k\) you need the molar mass, which is divided by the mass of the empirical formula. For example (example 0.3 in the PDF), a hydrocarbon with 85.7 % carbon and 14.3 % hydrogen has \(7.14\) mol of C for every \(14.3\) mol of H: ratio <span class="nw">\(1 : 2\),</span> empirical formula \(\ce{CH2}\) (14 g/mol). If its molar mass is 56 g/mol, \(k = 56/14 = 4\) and the molecular formula is <span class="nw">\(\ce{C4H8}\).</span>

## 0.3 Gases

### The ideal gas equation

{{< margen pau >}}Almost every gas problem asks for a volume at a given pressure and temperature: P18 and P19. In topic 6 you will need it to go from \(K_c\) to <span class="nw">\(K_p\).</span>{{< /margen >}}

The state of a gas is fixed by its pressure, its volume, its temperature and the amount of substance. The four quantities are related by the **ideal gas equation of state**:

{{< formula >}}p\,V = n\,R\,T{{< /formula >}}

{{< margen >}}To convert mmHg to atm, divide by 760: 720 mmHg is 0.947 atm.{{< /margen >}}

With the pressure in atmospheres, the volume in litres and the temperature in kelvin, <span class="nw">\(R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span> In SI units, <span class="nw">\(R = 8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}\).</span>

{{< margen error >}}Leaving the temperature in degrees Celsius. In <span class="nw">\(pV = nRT\),</span> \(T\) is always in kelvin: <span class="nw">\(T = t + 273\).</span>{{< /margen >}}

At **standard conditions** (0 °C and 1 atm; in Spain, *condiciones normales*), one mole of any gas occupies 22.4 L. That figure is only valid under those conditions; at any other pressure or temperature you must use the equation.

**Density and molar mass.** Since <span class="nw">\(n = m/M\),</span> the equation can also be written with the density of the gas, <span class="nw">\(d = m/V\):</span>

\[
p\,V = \frac{m}{M}\,R\,T \quad\Longrightarrow\quad d = \frac{p\,M}{R\,T}
\]

At the same pressure and temperature, the densest gas is the one with the largest molar mass.

### Gas mixtures: Dalton’s law

{{< margen nota "In topic 6" >}}Partial pressures are the ones in the constant \(K_p\) of equilibria between gases.{{< /margen >}}

In a mixture, each gas behaves as if it were alone in the container. The **partial pressure** \(p_i\) of a gas is the pressure it would exert on its own in the same volume and at the same temperature. The total pressure is the sum of the partial pressures, and each one is proportional to the **mole fraction** \(x_i\) of that gas:

{{< formula >}}p_{\text{total}} = \sum p_i \qquad p_i = x_i\,p_{\text{total}} \qquad x_i = \frac{n_i}{n_{\text{total}}}{{< /formula >}}

{{< margen nota "Example 0.4" >}}1 mol of \(\ce{H2}\) and 1 mol of \(\ce{O2}\) in 10 L at 27 °C: <span class="nw">\(p_{\text{total}} = 2\times 0.082\times 300/10 = 4.92\ \mathrm{atm}\),</span> and each gas has half, 2.46 atm.{{< /margen >}}

In a gas mixture, the percentage by volume is the same as the percentage in moles: air, with 21 % \(\ce{O2}\) by volume, has <span class="nw">\(x_{\ce{O2}} = 0.21\).</span>

## 0.4 Solutions

A solution is a homogeneous mixture of a **solute** in a **solvent**, which in this course is almost always water. Its **concentration** tells you how much solute there is in a given amount of solution.

### Ways of expressing concentration

| Concentration | Definition | Unit |
| :--- | :--- | :--- |
| **Molarity** | \(c = \dfrac{n_{\text{solute}}}{V_{\text{solution}}}\) | \(\mathrm{mol\,L^{-1}}\) (M) |
| **Mass per volume** | \(\dfrac{m_{\text{solute}}}{V_{\text{solution}}}\) | \(\mathrm{g\,L^{-1}}\) |
| **Percentage by mass (purity)** | \(\dfrac{m_{\text{solute}}}{m_{\text{solution}}}\cdot 100\) | % |
| **Percentage by volume** | \(\dfrac{V_{\text{solute}}}{V_{\text{solution}}}\cdot 100\) | % |
| **Molality** | \(\dfrac{n_{\text{solute}}}{m_{\text{solvent}}\ (\text{kg})}\) | \(\mathrm{mol\,kg^{-1}}\) |
| **Mole fraction** | \(x_s = \dfrac{n_{\text{solute}}}{n_{\text{total}}}\) | no units |

{{< margen error >}}Mixing up the density of a solution and its concentration. Density (g/mL) relates the mass and the volume of the whole solution; concentration in g/L refers only to the solute.{{< /margen >}}

The **density** of the solution, <span class="nw">\(d = m_{\text{solution}}/V_{\text{solution}}\),</span> is not a concentration, but you need it to go from a concentration by mass (the percentage) to one by volume (the molarity).

### Commercial solutions

{{< margen pau >}}The most frequent problem in this section: working out what volume of commercial solution to measure. It comes up in P12, P14 and P15.{{< /margen >}}

Acids and bases are sold concentrated. The label on the bottle gives the **purity** (percentage by mass) and the **density**. To find how many moles there are in a volume of commercial solution, three steps are chained: volume and density give the mass of solution; purity, the mass of solute; and the molar mass, the moles.

{{< formula >}}V \xrightarrow{\ \times\, d\ } m_{\text{sol}} \xrightarrow{\ \times\,\text{purity}\ } m_{\text{solute}} \xrightarrow{\ \div\, M\ } n{{< /formula >}}

Taking 1 L of commercial solution gives its molarity directly.

### Making a dilute solution

When water is added to a solution, the amount of solute does not change. If a volume \(V_1\) of concentration \(c_1\) is diluted to a volume <span class="nw">\(V_2\):</span>

{{< formula >}}c_1\,V_1 = c_2\,V_2{{< /formula >}}

{{< margen pau >}}Since 2025, question 5 may ask about laboratory equipment: P13.{{< /margen >}}

To make a dilute solution from a commercial one:

1. Work out the volume of commercial solution that contains the moles you need.
2. Measure it with a **pipette** and pour it into a **volumetric flask** of the volume you want to make, which already has some water in it.
3. Add water until the meniscus touches the graduation mark (*making up to the mark*), with a wash bottle or a dropper, and shake.

{{< figura src="dilucion-en.svg" alt="Three steps: 1, a pipette takes solution from a commercial bottle; 2, the pipette pours the solution into a volumetric flask with some water; 3, the flask is made up to the mark with a wash bottle." ancho="440" pie="Making a dilute solution: measure with the pipette, pour into the volumetric flask and make up to the mark." >}}

{{< margen error >}}Pouring water onto concentrated acid. With sulfuric acid so much heat is given off that it can spit: always add the acid to the water.{{< /margen >}}

If the solute is a solid, it is weighed on a **watch glass** or in a beaker with a **spatula** and a balance, dissolved in a **beaker** with a little water and transferred to the volumetric flask. Burettes, round-bottomed flasks and separating funnels are not used to make solutions.

{{< resuelto "0.5" "From the commercial bottle to the solution" >}}
You want to make 250 mL of 0.5 M \(\ce{HCl}\) solution from commercial hydrochloric acid that is 37 % by mass and has a density of 1.19 g/mL. Work out the molarity of the commercial acid and the volume you need to take. Atomic masses: H = 1; Cl = 35.5.
<!-- resolucion -->
One litre of commercial acid has a mass of <span class="nw">\(1000\times 1.19 = 1190\ \mathrm{g}\),</span> of which 37 % is <span class="nw">\(\ce{HCl}\):</span>

\[
c_1 = \frac{1190\times 0.37/36.5}{1} = 12.1\ \mathrm{M}
\]

The solution you want contains \(n = c_2V_2 = 0.5\times 0.250 = 0.125\ \mathrm{mol}\) of <span class="nw">\(\ce{HCl}\),</span> and those moles are in

\[
\begin{aligned}
V_1 = \frac{c_2\,V_2}{c_1} &= \frac{0.125}{12.1} = 0.0104\ \mathrm{L}\\
&= 10.4\ \mathrm{mL}\ \text{of commercial acid}
\end{aligned}
\]

Measure it with a pipette, pour it into a 250 mL volumetric flask with water and make up to the mark.

Another way, without working out the molarity: 0.125 mol is 4.56 g of <span class="nw">\(\ce{HCl}\),</span> which is contained in \(4.56/0.37 = 12.3\ \mathrm{g}\) of commercial solution, that is, in <span class="nw">\(12.3/1.19 = 10.4\ \mathrm{mL}\).</span>
{{< /resuelto >}}

## 0.5 Calculations with chemical reactions

### The balanced equation

A balanced chemical equation has the same number of atoms of each element on both sides of the arrow. Its **coefficients** give the ratio in moles in which substances react and are formed:

\[
\ce{CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O}
\]

{{< margen >}}The coefficients are ratios of moles, not of masses: 100 g of \(\ce{CaCO3}\) do not react with 2 g of <span class="nw">\(\ce{HCl}\),</span> but with 73 g.{{< /margen >}}

One mole of calcium carbonate reacts with two moles of hydrochloric acid and forms one mole of carbon dioxide. To go from one substance to another you always go through moles, as in the route in the opening illustration: grams of A, moles of A, moles of B (with the coefficients) and whatever you are asked for B.

### Limiting reactant

{{< margen pau >}}Limiting reactant: P16 and P17.{{< /margen >}}

If amounts of reactants that are not in the ratio of the equation are mixed, one runs out first. That is the **limiting reactant**: it decides how much product is formed. The other is **in excess** and some of it is left over.

{{< figura src="limitante-en.svg" alt="On the left, a container with five hydrogen molecules and two oxygen molecules; an arrow; on the right, four water molecules and one hydrogen molecule left over." ancho="390" pie="Five \(\ce{H2}\) molecules and two \(\ce{O2}\) molecules. According to \(\ce{2 H2 + O2 -> 2 H2O}\), the two \(\ce{O2}\) molecules can only react with four \(\ce{H2}\): oxygen is the limiting reactant and one hydrogen molecule is left over." >}}

{{< margen error >}}Choosing as the limiting reactant the one there are fewer moles of. You must compare taking the coefficients into account: in the example there is less <span class="nw">\(\ce{O2}\),</span> but it would be the same even with more \(\ce{O2}\) than <span class="nw">\(\ce{H2}\).</span>{{< /margen >}}

To find it, work out the moles of each reactant and compare them with what the equation needs. A quick way: divide the number of moles of each reactant by its coefficient; the smallest quotient is the limiting reactant.

### Purity of reactants and yield

{{< margen pau >}}Impure samples and yield: P16 to P19. In redox problems (topic 8) it is part b) of almost all of them.{{< /margen >}}

Real reactants are not pure. If a sample has a **purity** of 80 %, only 80 % of its mass is the substance that reacts; the rest are impurities that take no part.

Nor do you always get all the product the equation predicts (the *theoretical yield*): there are incomplete reactions, side reactions or losses when collecting the product. The **percentage yield** compares what you get with what you should get:

{{< formula >}}\text{yield} = \frac{\text{amount obtained}}{\text{theoretical amount}}\cdot 100{{< /formula >}}

{{< margen error >}}Applying purity or yield twice, or the wrong way round. Purity is applied to the *reactants* at the start; yield, to the *products* at the end.{{< /margen >}}
{{< margen >}}If the question gives the actual moles of product and asks for the purity of the reactant, the yield is taken as 100 %.{{< /margen >}}

The other way round, if you know how much product was obtained, you can work out the purity of the sample (example 0.7 in the PDF): 2.5 g of impure zinc that give off 0.70 L of hydrogen at 20 °C and 1 atm is \(n = pV/RT = 0.0291\ \mathrm{mol}\) of <span class="nw">\(\ce{H2}\).</span> From <span class="nw">\(\ce{Zn + 2 HCl -> ZnCl2 + H2}\),</span> 0.0291 mol of zinc have reacted, that is, 1.91 g: the purity is 76.2 %.

{{< resuelto "0.6" "Limiting reactant and yield" >}}
10 g of calcium carbonate are reacted with 50 mL of 2 M hydrochloric acid. Work out the volume of <span class="nw">\(\ce{CO2}\),</span> at standard conditions, that is obtained if the yield is 90 %. Atomic masses: Ca = 40; C = 12; O = 16.
<!-- resolucion -->
\(n_{\ce{CaCO3}} = 10/100 = 0.10\ \mathrm{mol}\) and <span class="nw">\(n_{\ce{HCl}} = 2\times 0.050 = 0.10\ \mathrm{mol}\).</span> Dividing by the coefficients: \(0.10/1\) for \(\ce{CaCO3}\) and \(0.10/2 = 0.05\) for <span class="nw">\(\ce{HCl}\).</span> The limiting reactant is <span class="nw">\(\ce{HCl}\):</span>

\[
\begin{aligned}
n_{\ce{CO2}} &= \frac{0.10}{2}\times 0.90 = 0.045\ \mathrm{mol}\\
V &= 0.045\times 22.4 = 1.01\ \mathrm{L}
\end{aligned}
\]

The \(\ce{CaCO3}\) is in excess: only 0.05 mol of the 0.10 mol react, and 5 g are left over.
{{< /resuelto >}}

## 0.6 How to solve a calculation problem

The calculations in this topic come up in almost every PAU problem, even when the problem is about equilibrium, acids or redox. The marking criteria value the method as much as the result.

{{< margen nota "PAU marking criteria" >}}A result with no units or wrong units loses 25 % of the part; a calculation error, 10 %. If one part depends on the previous one, an error in the first only affects 25 % of the next ones.{{< /margen >}}
{{< margen error >}}Rounding too early. Carry three or four figures through the intermediate steps and round only the result.{{< /margen >}}

1. **Balanced equation.** Write it even if it is not asked for: the criteria ask you to write the reactions the calculations are based on.
2. **Data in moles.** Convert everything the question gives into moles: masses, gas volumes, solution volumes.
3. **Purity and limiting reactant.** Apply the purity to impure reactants and look for the limiting reactant if you are given amounts of two reactants.
4. **Ratio from the equation.** With the coefficients, go from the moles of the data to the moles of what is asked for.
5. **Result.** Apply the yield if there is one, convert to the unit asked for and write the result with its units.

### Reasoned questions

{{< margen pau >}}Questions P10 and P11 are of this kind.{{< /margen >}}

Some questions do not ask for a number but for a comparison: which container has more molecules, more atoms or more mass. They are answered with two ideas:

- At the same pressure and temperature, equal volumes of gases contain the same number of molecules (**Avogadro’s hypothesis**). The number of molecules is proportional to the volume.
- The number of atoms is the number of molecules times the atoms in each molecule; the mass, the number of moles times the molar mass.

{{< resuelto "0.8" "A reasoned question" >}}
Reason whether the following statement is true: “One litre of \(\ce{CO2}\) and one litre of <span class="nw">\(\ce{O2}\),</span> measured at the same pressure and temperature, have the same mass.”
<!-- resolucion -->
By Avogadro’s hypothesis, both containers hold the same number of molecules, that is, the same number of moles: \(n = pV/RT\) is the same for both. But the mass is <span class="nw">\(m = n\,M\),</span> and the molar masses are different: 44 g/mol for \(\ce{CO2}\) and 32 g/mol for <span class="nw">\(\ce{O2}\).</span> The litre of \(\ce{CO2}\) has more mass. **The statement is false.**
{{< /resuelto >}}

## How the PAU asks it {.pau}

Five of the 19 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The nomenclature and commercial-solution questions are from the papers since 2020; the questions on moles and some stoichiometry problems are from earlier sessions, when this topic had its own question. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="4" ref="July 2023 · Main exam" apartado="Question A2 a), b), d), e)" >}}
Write the formula or the name of the following compounds: *a)* rubidium peroxide; *b)* sodium hydrogencarbonate; *d)* <span class="nw">\(\ce{O3Cl2}\);</span> *e)* <span class="nw">\(\ce{H2SO3}\).</span>
<!-- solucion -->
*a)* <span class="nw">\(\ce{Rb2O2}\);</span> *b)* <span class="nw">\(\ce{NaHCO3}\);</span> *d)* trioxygen dichloride (an oxygen halide, not an oxide); *e)* sulfurous acid.
{{< /pau >}}

{{< pau n="10" ref="June 2013 · Reserve B" apartado="Option B, question 2" datos="\text{Atomic masses: O} = 16 | \text{C} = 12 | \text{H} = 1" >}}
Two containers of the same volume and at the same temperature hold 1 mol of \(\ce{O2}\) and 1 mol of <span class="nw">\(\ce{CH4}\),</span> respectively. Answer the following questions, giving reasons: *a)* In which of the two containers will the pressure be higher? *b)* In which container will the density of the gas be higher? *c)* Where will there be more atoms?
<!-- solucion -->
*a)* In neither: with the same <span class="nw">\(n\),</span> \(V\) and <span class="nw">\(T\),</span> \(p = nRT/V\) is the same. *b)* In the \(\ce{O2}\) container: in the same volume there are 32 g of \(\ce{O2}\) compared with 16 g of <span class="nw">\(\ce{CH4}\).</span> *c)* In the \(\ce{CH4}\) container: each molecule has 5 atoms, compared with 2 in <span class="nw">\(\ce{O2}\).</span>
{{< /pau >}}

{{< pau n="14" ref="July 2025 · Reserve 2" apartado="Question 3A a)" datos="\text{Relative atomic masses: N} = 14 | \text{H} = 1" >}}
You have commercial ammonia, 30 % by mass and with a density of 0.897 g mL⁻¹, to make 250 mL of a 0.1 M aqueous solution of ammonia <span class="nw">(\(\ce{NH3}\)).</span> *a)* Work out the volume of commercial ammonia needed to make this solution.
<!-- solucion -->
You need \(n = 0.1\times 0.250 = 0.025\ \mathrm{mol}\) of <span class="nw">\(\ce{NH3}\),</span> that is, 0.425 g, which is contained in \(0.425/0.30 = 1.42\ \mathrm{g}\) of commercial ammonia: <span class="nw">\(V = 1.42/0.897 = 1.58\ \mathrm{mL}\).</span>
{{< /pau >}}

{{< pau n="16" ref="July 2025 · Reserve 2" apartado="Question 5 b) and data in the text" datos="\text{Relative atomic masses: Sn} = 119 | \text{C} = 12 | \text{O} = 16" >}}
The main ore used to obtain tin is cassiterite, which is 76 % <span class="nw">\(\ce{SnO2}\).</span> Tin metal is obtained by heating cassiterite with carbon, according to the reaction <span class="nw">\(\ce{SnO2 + C -> Sn + CO2}\).</span> *b)* A mixture of 2500 kg of cassiterite and 90 kg of carbon is heated. Work out the mass of tin metal that will be obtained. Assume the reaction has a 100 % yield.
<!-- solucion -->
The cassiterite contains \(0.76\times 2500 = 1900\ \mathrm{kg}\) of <span class="nw">\(\ce{SnO2}\),</span> which is 12.6 kmol; there are \(90/12 = 7.5\ \mathrm{kmol}\) of carbon. The ratio is 1 : 1, so carbon is the limiting reactant: 7.5 kmol of tin are obtained, <span class="nw">\(7.5\times 119 = 892.5\ \mathrm{kg}\).</span>
{{< /pau >}}

{{< pau n="19" ref="2014 · Model paper 5" apartado="Option A, problem 6" datos="\text{Atomic masses: K} = 39 | \text{Cl} = 35.5 | \text{O} = 16 | R = 0.082\ \mathrm{atm\,L\,K^{-1}\,mol^{-1}}" >}}
The thermal decomposition of 5 g of <span class="nw">\(\ce{KClO3}\),</span> 95 % pure, gives \(\ce{KCl}\) and <span class="nw">\(\ce{O2(g)}\).</span> Given that the yield of the reaction is 83 %, work out: *a)* the grams of \(\ce{KCl}\) that will be formed; *b)* the volume of <span class="nw">\(\ce{O2(g)}\),</span> measured at a pressure of 720 mmHg and a temperature of 20 °C, that will be given off in the reaction.
<!-- solucion -->
<span class="nw">\(\ce{2 KClO3 -> 2 KCl + 3 O2}\).</span> There are \(0.95\times 5 = 4.75\ \mathrm{g}\) of <span class="nw">\(\ce{KClO3}\),</span> 0.0388 mol. *a)* \(0.0388\times 0.83 = 0.0322\ \mathrm{mol}\) of <span class="nw">\(\ce{KCl}\):</span> 2.40 g. *b)* \(\tfrac32\times 0.0388\times 0.83 = 0.0483\ \mathrm{mol}\) of <span class="nw">\(\ce{O2}\);</span> with \(p = 720/760 = 0.947\ \mathrm{atm}\) and <span class="nw">\(T = 293\ \mathrm{K}\),</span> <span class="nw">\(V = nRT/p = 1.22\ \mathrm{L}\).</span>
{{< /pau >}}

All 19 PAU questions, 18 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Nomenclature**

Formula: the less electronegative element first. In English the name follows the same order.

Three names for <span class="nw">\(\ce{Fe2O3}\):</span> diiron trioxide · iron(III) oxide · iron(3+) oxide.

Oxygen halides: <span class="nw">\(\ce{OF2}\),</span> \(\ce{O3Cl2}\) (trioxygen dichloride).

Peroxides: <span class="nw">\(\ce{O2^2-}\),</span> never simplified.

Oxoacids: \(n\) odd, <span class="nw">\(\mathrm{HXO}_{(n+1)/2}\);</span> \(n\) even, <span class="nw">\(\mathrm{H_2XO}_{(n+2)/2}\);</span> P, As and B, \(\mathrm{H_3XO}_{(n+3)/2}\)

-ous → -ite · -ic → -ate · hydrogen- in acid salts

**The mole**

\(n = m/M\)&emsp;\(N = n\,N_A\)&emsp;\(N_A = 6.022\times 10^{23}\ \mathrm{mol^{-1}}\)

Empirical formula: 100 g → moles → divide by the smallest.

**Gases**

\(pV = nRT\) <span class="nw">(\(T\)</span> in K, <span class="nw">\(R = 0.082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\))</span>

Standard conditions: 22.4 L/mol&emsp;\(d = pM/RT\)

Dalton: \(p_i = x_i\,p_{\text{total}}\)
<!-- columna -->
**Solutions**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">The three equations of the topic</p><p>\(n = \dfrac{m}{M}\)&emsp;\(p\,V = n\,R\,T\)&emsp;\(n = c\cdot V\)</p></div>

Commercial: \(V \xrightarrow{\times d} m_{\text{sol}} \xrightarrow{\times\text{purity}} m_{\text{solute}} \xrightarrow{\div M} n\)

Dilution: \(c_1V_1 = c_2V_2\) (pipette, volumetric flask, make up to the mark; acid into water)

**Stoichiometry**

Always through moles: grams of A → moles of A → moles of B → whatever is asked.

Limiting reactant: smallest <span class="nw">\(n/\text{coefficient}\).</span>

Purity, to the reactants; yield, to the products.

**Ideas that often come up**

- 22.4 L/mol only at standard conditions.
- Equal volumes of gases (same \(p\) and <span class="nw">\(T\)):</span> same number of molecules.
- Molecules are not the same as atoms.

**Strategy for problems**

Balanced equation → everything in moles → purity and limiting reactant → coefficients of the equation → yield → result with units.
{{< /resumen >}}
