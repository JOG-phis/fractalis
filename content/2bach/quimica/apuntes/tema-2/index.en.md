---
title: "Topic 2: The periodic table"
description: "Topic 2 of Chemistry in the 2nd year of Bachillerato: history of the periodic table, blocks and groups, effective nuclear charge, atomic and ionic radius, ionisation energy, electron affinity, electronegativity and how it comes up in the PAU in Andalusia."
summary: "The table as a map: effective nuclear charge, radii, ionisation energy, electron affinity and electronegativity, with PAU exam questions."
date: 2026-12-01
weight: 20
tema: 2
materia: ["quimica"]
pdf: "apuntes-sistema-periodico.pdf"
paginas: 15
tags: ["periodic table", "periodic properties", "atomic radius", "ionisation energy", "electronegativity"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block A"
  pregunta: "How could Mendeleev describe an element nobody had seen, fifteen years before it was discovered?"
  texto: "Because the table is not a list: it is a map. The position of an element tells you what its valence shell is like, and its size, how easily it loses or gains electrons and what it bonds with all depend on that."
  figura: "apertura.svg"
  figura_alt: "Outline periodic table with 7 periods, the cells coloured by block: the s block (groups 1 and 2 and helium), the d block (groups 3 to 12), the p block (groups 13 to 18) and, separately below, the f block."
  cita:
    texto: "The elements, arranged according to their atomic weights, show a clear periodicity in their properties."
    autor: "Dmitri Mendeleev"
    obra: "first conclusion of his 1869 paper (own translation)"
  pau:
    n: 33
    de: 42
    texto: "Andalusian PAU papers since 2020 ask about a radius, an ionisation energy or an electronegativity, almost always together with the configurations of topic 1."
---

{{< katex >}}

## 2.1 History of the periodic table

At the start of the 19th century about fifty elements were known, and more were discovered every year. Chemists looked for a way of ordering them that would group together the ones that are alike.

- **Döbereiner (1829)** found *triads* of similar elements (chlorine, bromine and iodine; calcium, strontium and barium) in which the atomic mass of the middle one is the average of the other two.
- **Newlands (1864)** ordered the elements by atomic mass and saw that properties repeated every eight, like the notes of a scale: the *law of octaves*. It only worked for the lightest ones.
- **Mendeleev (1869)**, and at the same time Meyer, arranged the 63 known elements by atomic mass in a table of rows and columns, so that elements with similar properties were in the same column.

{{< margen nota "Moseley, 1913" >}}Using the X-ray spectra of the elements, he showed that what increases from one element to the next is the charge of the nucleus, the atomic number <span class="nw">\(Z\),</span> not the mass.{{< /margen >}}

Mendeleev’s stroke of genius was to leave **gaps** for elements not yet discovered and predict their properties, and to swap the order of some pairs (tellurium and iodine) when their properties did not fit their mass. Today elements are ordered by atomic number, and with that criterion those swaps disappear.

{{< ampliacion "Eka-silicon" >}}
In 1871, Mendeleev predicted an element below silicon, which he called eka-silicon: an atomic mass of about 72 and a density of about 5.5 g/cm³. In 1886, Winkler discovered germanium, with a mass of 72.6 and a density of 5.3 g/cm³. That success, and those of gallium and scandium, convinced chemists that the periodic table reflected something real.
{{< /ampliacion >}}

## 2.2 Today’s table

{{< margen pau >}}Placing an element from its configuration: P1 a), P4 a) and P6 b). Revise it in section 1.7.{{< /margen >}}

The table has 7 rows, the **periods**, and 18 columns, the **groups**. As seen in topic 1, its shape follows the filling order: the period is the highest principal quantum number, and the group depends on the electrons in the valence shell. Elements in a group have the same valence configuration and therefore similar chemical properties.

{{< figura src="apertura.svg" alt="Outline periodic table with the cells coloured by block: s in violet, d in orange, p in green and f in grey." ancho="400" pie="Blocks of the periodic table: the last electron goes into an s (violet), p (green), d (orange) or f (grey) orbital." >}}

| Group | Name | Valence shell |
| :--- | :--- | :--- |
| **1** | Alkali metals (and H) | \(n\mathrm{s^1}\) |
| **2** | Alkaline earth metals | \(n\mathrm{s^2}\) |
| **3 to 12** | Transition metals | \(n\mathrm{s^2}\,(n-1)\mathrm{d}^{1\text{ to }10}\) |
| **13** | Boron group | \(n\mathrm{s^2}\,n\mathrm{p^1}\) |
| **14** | Carbon group | \(n\mathrm{s^2}\,n\mathrm{p^2}\) |
| **15** | Nitrogen group (pnictogens) | \(n\mathrm{s^2}\,n\mathrm{p^3}\) |
| **16** | Oxygen group (chalcogens) | \(n\mathrm{s^2}\,n\mathrm{p^4}\) |
| **17** | Halogens | \(n\mathrm{s^2}\,n\mathrm{p^5}\) |
| **18** | Noble gases | \(n\mathrm{s^2}\,n\mathrm{p^6}\) (He: <span class="nw">\(\mathrm{1s^2}\))</span> |

{{< margen >}}The lanthanides and actinides (f block) are called inner transition elements.{{< /margen >}}

By their properties, elements are classed as **metals** (on the left and in the centre: shiny, good conductors of heat and electricity, they tend to lose electrons), **non-metals** (top right: they tend to gain electrons) and **metalloids**, on the border between the two (B, Si, Ge, As, Sb, Te), with intermediate properties.

## 2.3 Effective nuclear charge

All periodic properties are explained with two ideas: **how far the valence electron is from the nucleus** and **how strongly the nucleus attracts it**.

### Shielding

{{< margen nota "A simple estimate" >}}If inner electrons shield completely and those in the same shell not at all: <span class="nw">\(Z_{\text{eff}} \approx Z - (\text{inner electrons})\).</span> Na: <span class="nw">\(11 - 10 = 1\);</span> Cl: <span class="nw">\(17 - 10 = 7\).</span>{{< /margen >}}

An electron in the valence shell does not feel the full charge of the nucleus, <span class="nw">\(Z\):</span> the electrons in the inner shells get in the way and *shield* it. The charge that actually attracts it is the **effective nuclear charge**:

{{< formula >}}Z_{\text{eff}} = Z - S{{< /formula >}}

where \(S\) is the shielding constant, which depends mainly on how many inner electrons there are.

### How it varies

{{< margen pau >}}Effective nuclear charge is asked about directly in P14 a), and it is the reason behind almost all the others.{{< /margen >}}

- **Across a period**, from left to right, \(Z\) goes up by one from each element to the next, but the new electron goes into the same shell, which shields little. The **effective nuclear charge increases**, while \(n\) does not change.
- **Down a group**, each element has one more shell: the valence electron is in a higher level <span class="nw">\(n\),</span> **further from the nucleus**, and the inner electrons shield almost all the increase in <span class="nw">\(Z\).</span> The effective nuclear charge changes little.

{{< clave "The two keys" >}}
Across a **period**, effective nuclear charge rules, and it increases to the right. Down a **group**, distance rules, and it increases downwards because \(n\) grows. These two ideas justify radius, ionisation energy, electron affinity and electronegativity.
{{< /clave >}}

## 2.4 Atomic radius and ionic radius

### Atomic radius

{{< margen pau >}}Comparing radii: P1 c), P3 a), P4 d), P6 c), P9 b), P17 c), P19 c) and P20 a).{{< /margen >}}

Since orbitals have no sharp edge, the **atomic radius** is defined as half the distance between the nuclei of two identical bonded atoms. It is measured in picometres (1 pm = \(10^{-12}\) m).

- **It increases down a group**: each period adds a shell, with a higher <span class="nw">\(n\),</span> and the valence electron is further from the nucleus.
- **It decreases across a period**: the electrons go into the same shell, but the effective nuclear charge increases and pulls them more strongly towards the nucleus.

{{< figura src="radios-en.svg" alt="Circles proportional to the atomic radii, in picometres, of periods 2, 3 and 4 and groups 1, 2 and 13 to 17: from Li 152 to F 72, from Na 186 to Cl 99 and from K 227 to Br 114." ancho="440" pie="Atomic radii in pm. The radius grows down a group and shrinks across a period; the largest in the figure is potassium and the smallest, fluorine." >}}

### Ionic radius

{{< margen error >}}Saying that a cation is smaller “because it has fewer electrons”, and nothing more. You must add why: it loses its outermost shell and the remaining electrons are more strongly attracted.{{< /margen >}}

- A **cation** is smaller than its atom: when it loses its valence electrons it usually loses the outermost shell, and the remaining electrons, fewer in number, are pulled more strongly by the same nuclear charge. \(\ce{Na}\) (186 pm) > \(\ce{Na+}\) (102 pm).
- An **anion** is larger than its atom: when it gains electrons the repulsion between them increases with the same nuclear charge, and the electron cloud expands. \(\ce{Cl}\) (99 pm) < \(\ce{Cl-}\) (181 pm).

**Isoelectronic species.** If several species have the same number of electrons, the one with the highest \(Z\) is the smallest: with the same electrons, more protons pull them more strongly.

{{< figura src="isoelectronica.svg" alt="Five circles of decreasing size: O2− (Z = 8, 140 pm), F− (9, 133 pm), Na+ (11, 102 pm), Mg2+ (12, 72 pm) and Al3+ (13, 54 pm)." ancho="390" pie="An isoelectronic series: all five species have 10 electrons \((\mathrm{1s^2\,2s^2\,2p^6})\). The radius decreases as \(Z\) increases." >}}

{{< margen >}}All five species have the configuration of argon, <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^6}\).</span>{{< /margen >}}

{{< resuelto "2.1" "Ordering radii" >}}
Put in order of increasing radius: <span class="nw">\(\ce{K+}\),</span> <span class="nw">\(\ce{Cl-}\),</span> <span class="nw">\(\ce{S^{2-}}\),</span> \(\ce{Ca^{2+}}\) and <span class="nw">\(\ce{Ar}\).</span> Atomic numbers: S = 16; Cl = 17; Ar = 18; K = 19; Ca = 20.
<!-- resolucion -->
All five have 18 electrons: it is an isoelectronic series. With the same electrons, the higher <span class="nw">\(Z\),</span> the more the nucleus attracts and the smaller the radius:

\[
\ce{Ca^{2+}} < \ce{K+} < \ce{Ar} < \ce{Cl-} < \ce{S^{2-}}
\]

with \(Z\) = 20, 19, 18, 17 and 16.
{{< /resuelto >}}

## 2.5 Ionisation energy

The **first ionisation energy** is the minimum energy needed to remove the most loosely held electron from an atom in the gas phase and in its ground state:

\[
\ce{X(g) -> X^+(g) + e^-} \qquad \Delta E = IE_1 > 0
\]

{{< margen >}}It is always positive: energy must be supplied to separate the electron from the nucleus that attracts it. In the Spanish PDF it is written \(EI\) (*energía de ionización*).{{< /margen >}}

It is given in kJ/mol (for a mole of atoms) or in eV per atom. The lower it is, the easier it is to form the cation.

### How it varies

{{< margen pau >}}Comparing ionisation energies is the most frequent question in the topic: P2, P6 d), P7 c), P9 a), P10 b), P11 b), P13 a), P14 c), P15 a), P17 a), P18 and P19 a).{{< /margen >}}

- **It decreases down a group**: the electron is in a higher level, further from the nucleus, and takes less energy to remove.
- **It increases across a period**: the effective nuclear charge increases and the electron is more strongly attracted. Noble gases have the highest ionisation energies in their period, and alkali metals the lowest.

{{< figura src="ei.svg" alt="Graph of first ionisation energy, in kJ/mol, against atomic number, from Z = 1 to 20: peaks at He (2372), Ne (2081) and Ar (1521) and minima at Li (520), Na (496) and K (419)." ancho="440" pie="First ionisation energy of the first 20 elements. The peaks are the noble gases and the minima, the alkali metals." >}}

{{< ampliacion "Two small exceptions" >}}
In period 2, boron (801 kJ/mol) has a lower ionisation energy than beryllium (899), and oxygen (1314) lower than nitrogen (1402). Boron’s electron is the first to go into a 2p orbital, higher in energy than 2s. In oxygen, the electron removed is the first to share a 2p orbital with another, and the repulsion between the two makes it easier to remove. In period 3 the same thing happens with aluminium and sulfur.
{{< /ampliacion >}}

### Successive ionisation energies

{{< margen error >}}Thinking that the second ionisation energy can be lower than the first. It is always higher: the second electron is removed from a positive ion, which attracts it more.{{< /margen >}}

After the first electron, a second, a third… can be removed. Each one costs more, because it is removed from an increasingly positive ion. But the jump is huge when a full shell is broken into:

| Element | Configuration | \(IE_1\) | \(IE_2\) | \(IE_3\) |
| :--- | :--- | ---: | ---: | ---: |
| **Sodium** | \(\mathrm{[Ne]\,3s^1}\) | 496 | **4562** | 6910 |
| **Magnesium** | \(\mathrm{[Ne]\,3s^2}\) | 738 | 1451 | **7733** |

{{< margen >}}Values in kJ/mol.{{< /margen >}}

Sodium easily loses its single 3s electron and is left with the configuration of neon; the second has to be taken from a full shell, much closer to the nucleus. That is why the stable ion is \(\ce{Na+}\) and not <span class="nw">\(\ce{Na^{2+}}\).</span> In magnesium, the jump comes at the third electron: its ion is <span class="nw">\(\ce{Mg^{2+}}\).</span> Successive ionisation energies tell you how many valence electrons an element has.

{{< margen nota "Example 2.2" >}}If the first ionisation energies of Ne, Na and Mg are, in no order, 496, 738 and 2081 kJ/mol: 2081 is neon’s (full shell, electron in <span class="nw">\(n = 2\));</span> 738, magnesium’s, and 496, sodium’s (same period, lower <span class="nw">\(Z_{\text{eff}}\)).</span>{{< /margen >}}

## 2.6 Electron affinity

**Electron affinity** is the energy exchanged when an atom in the gas phase and in its ground state gains an electron:

\[
\ce{X(g) + e^- -> X^-(g)} \qquad \Delta E = EA
\]

{{< margen error >}}Getting the sign mixed up. Saying an element has a “greater electron affinity” means it releases more energy when it gains the electron, even though that value is more negative.{{< /margen >}}

For most elements energy is *released* and the affinity is negative: the anion is more stable than the atom. The more energy is released, the greater the tendency to form the anion. Halogens release the most energy (chlorine, −349 kJ/mol; fluorine, −328), because one more electron completes their octet.

**How it varies.** In general, electron affinity (the energy released) **increases across a period**, because the effective nuclear charge increases, and **decreases down a group**, because the electron goes in further from the nucleus. There are many irregularities: noble gases and alkaline earth metals, with full sublevels, have no tendency to gain electrons.

{{< margen >}}Fluorine releases a little less energy than chlorine: it is so small that the incoming electron is strongly repelled by those already there.{{< /margen >}}
{{< margen pau >}}Electron affinity: P13 b) and P17 b).{{< /margen >}}

Electron affinity and ionisation energy go the same way: elements that hold on tightly to their electrons (top right) are also the ones most inclined to gain others.

## 2.7 Electronegativity and metallic character

### Electronegativity

{{< margen pau >}}Electronegativity: P4 c), P10 a) and P20 b).{{< /margen >}}

**Electronegativity** is the tendency of an atom to attract the bonding electrons towards itself when it is bonded to another. Unlike ionisation energy and electron affinity, it is not an energy measured directly: it is given on relative scales. The most used is **Pauling’s**, which goes from 0.7 (caesium, francium) to 4.0 (fluorine).

- **It increases across a period** and **decreases down a group**, for the same reasons as ionisation energy.
- **Fluorine** is the most electronegative element (3.98), followed by oxygen (3.44) and chlorine (3.16). The most electropositive are the alkali metals at the bottom: caesium, 0.79.

{{< margen nota "In topic 3" >}}If two elements have very different electronegativities (a metal and a non-metal), they form an ionic bond; if they are similar and high (two non-metals), a covalent one.{{< /margen >}}

Electronegativity decides the type of bond and its polarity, and it sets the order in which elements are written in formulas.

### Metallic character

**Metallic character** is the tendency to lose electrons and form cations. It is the opposite of electronegativity: it increases down a group and to the left across a period. That is why the most reactive metals are the alkali metals at the bottom (caesium, francium) and the most reactive non-metals, the halogens at the top (fluorine, chlorine).

{{< clave "Summary of the trends" >}}
| | Across a period (→) | Down a group (↓) |
| :--- | :---: | :---: |
| **Atomic radius** | decreases | increases |
| **Ionisation energy** | increases | decreases |
| **Electron affinity\*** | increases | decreases |
| **Electronegativity** | increases | decreases |
| **Metallic character** | decreases | increases |

\* Taken as the energy released when the electron is gained.
{{< /clave >}}

## 2.8 How to justify a periodic property

{{< margen nota "PAU guidelines" >}}“Arrows showing the order in which these properties vary will not be accepted as a justification.” Saying “the radius increases downwards” is not enough: you have to say why.{{< /margen >}}

The questions in this topic always say “justify” or “reason”. The table of trends helps you know the answer, but not justify it. A complete justification has three steps:

1. **Configuration and position.** Write the configuration of each element and give its period and group.
2. **The cause.** If they are in the same period, compare the effective nuclear charge; if they are in the same group, compare the level \(n\) of the valence electron (the distance from the nucleus). If they are isoelectronic ions, compare <span class="nw">\(Z\).</span>
3. **The consequence.** Link the cause to the property and conclude: “so sodium has the larger radius”.

{{< margen error >}}Comparing two elements that are in neither the same period nor the same group without thinking. If one is top right and the other bottom left, both trends go the same way; if not, compare them through a third element or with data.{{< /margen >}}
{{< margen >}}Notice there are no arrows and no “because it is further left”: the cause is always the effective nuclear charge or the distance.{{< /margen >}}

{{< resuelto "2.3" "A complete question" >}}
Consider the elements with atomic numbers 11 and 17. *a)* Justify which has the larger atomic radius. *b)* Reason which has the higher ionisation energy. *c)* What will be their most stable ion?
<!-- resolucion -->
Na <span class="nw">\((Z = 11)\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^1}\),</span> period 3, group 1. Cl <span class="nw">\((Z = 17)\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^5}\),</span> period 3, group 17. They are in the same period: their valence electrons are in the same level, <span class="nw">\(n = 3\),</span> but chlorine has six more protons and the electrons added to the same shell shield little, so its effective nuclear charge is much higher.

*a)* In chlorine the valence electrons are pulled closer to the nucleus: sodium has the larger radius.

*b)* For the same reason, removing an electron from chlorine costs more: chlorine has the higher ionisation energy.

*c)* Sodium loses its 3s electron and is left like neon: <span class="nw">\(\ce{Na+}\).</span> Chlorine gains an electron and is left like argon: <span class="nw">\(\ce{Cl-}\).</span>
{{< /resuelto >}}

## How the PAU asks it {.pau}

Five of the 21 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. Some mix this topic with the previous one: revise section 1.7. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="2" ref="July 2026 · Main exam" apartado="Question 1B" >}}
Answer the following: *a)* Reason which species has the larger radius: \(\ce{Cl-}\) or <span class="nw">\(\ce{K+}\).</span> *b)* Reason which element in period 3 has the lowest ionisation energy. *c)* Why is the first ionisation energy of Be higher than that of Ca? *d)* Why does lithium have no 4th ionisation energy?
<!-- solucion -->
*a)* <span class="nw">\(\ce{Cl-}\):</span> both have 18 electrons, and <span class="nw">\(\ce{K+}\),</span> with 19 protons against 17, pulls them more strongly. *b)* Sodium: it has the lowest effective nuclear charge in the period. *c)* Be’s electron is in <span class="nw">\(n = 2\),</span> closer to the nucleus than Ca’s <span class="nw">\((n = 4)\).</span> *d)* Because it only has 3 electrons.
{{< /pau >}}

{{< pau n="7" ref="July 2025 · Reserve 2" apartado="Question 1B" >}}
Considering the species <span class="nw">\(\ce{N^{3-}}\),</span> \(\ce{Mg^{2+}}\) and Ar, explain whether the following statements are true or false: *a)* The three species are isoelectronic. *b)* The three species have the same number of unpaired electrons. *c)* Ar has a higher ionisation energy than <span class="nw">\(\ce{Mg^{2+}}\).</span> *d)* The ionic radius of \(\ce{N^{3-}}\) is larger than that of <span class="nw">\(\ce{Mg^{2+}}\).</span>
<!-- solucion -->
*a)* False: \(\ce{N^{3-}}\) and \(\ce{Mg^{2+}}\) have 10 electrons and Ar, 18. *b)* True: none, all three have full shells. *c)* False: removing an electron from \(\ce{Mg^{2+}}\) (full \(n = 2\) shell and charge +2) costs much more. *d)* True: they are isoelectronic and nitrogen has the lower <span class="nw">\(Z\).</span>
{{< /pau >}}

{{< pau n="9" ref="June 2024 · Reserve" apartado="Question B2" >}}
Reason whether the following statements are true or false: *a)* The first ionisation energy of Zn is higher than that of Br. *b)* The atomic radius of Ni is smaller than that of Ca. *c)* It is harder to remove an electron from the \(\ce{Na+}\) ion than from the Ne atom.
<!-- solucion -->
*a)* False: they are in the same period and Br has the higher effective nuclear charge. *b)* True: same period, Ni has the higher <span class="nw">\(Z_{\text{eff}}\).</span> *c)* True: they are isoelectronic, and \(\ce{Na+}\) has the higher \(Z\) and a positive charge as well.
{{< /pau >}}

{{< pau n="19" ref="2020 · Reserve 2" apartado="Question B4" >}}
Given elements A, B and C with atomic numbers 10, 11 and 12, respectively: *a)* Assign, with reasons, the following first ionisation energies to each of the three elements: 496 kJ/mol, 738 kJ/mol, 2070 kJ/mol. *b)* Give, with reasons, the most likely ion formed by elements B and C. *c)* Justify which of the three elements will have the largest radius.
<!-- solucion -->
*a)* A (neon, full shell and electron in <span class="nw">\(n = 2\)):</span> 2070; B (sodium): 496; C (magnesium, higher \(Z_{\text{eff}}\) than sodium in the same period): 738. *b)* \(\ce{Na+}\) and <span class="nw">\(\ce{Mg^{2+}}\):</span> they are left with the configuration of neon. *c)* Sodium: it is in period 3, with the electron in <span class="nw">\(n = 3\),</span> and has a lower \(Z_{\text{eff}}\) than magnesium.
{{< /pau >}}

{{< pau n="20" ref="June 2023 · Reserve" apartado="Question B5" >}}
Consider two elements A and B with atomic numbers 12 and 17, respectively. Answer the following, giving reasons: *a)* Which has the smaller radius? *b)* Which element is more electronegative? *c)* What type of bond does the compound they can form have? Give the formula of the most likely compound.
<!-- solucion -->
A is magnesium \((\mathrm{[Ne]\,3s^2})\) and B chlorine <span class="nw">\((\mathrm{[Ne]\,3s^2\,3p^5})\),</span> both in period 3. *a)* Chlorine: higher effective nuclear charge. *b)* Chlorine, for the same reason. *c)* Ionic, between a metal and a non-metal with very different electronegativities: <span class="nw">\(\ce{MgCl2}\).</span>
{{< /pau >}}

All 21 PAU questions, 14 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**The table**

Period = highest \(n\) · group = valence electrons

Blocks s (1–2), d (3–12), p (13–18), f (inner transition)

**Effective nuclear charge**

\(Z_{\text{eff}} = Z - S\)

Across a period, it increases to the right; down a group, it hardly changes, but \(n\) increases.

**Radii**

Cation < atom < anion. Isoelectronic: smaller radius the higher <span class="nw">\(Z\).</span>

**Ionisation energy**

<span class="nw">\(\ce{X(g) -> X^+(g) + e^-}\),</span> always positive. Successive ones grow; huge jump when a full shell is broken into.
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">The two keys</p><p>Across a period, effective nuclear charge rules. Down a group, distance \((n)\) rules.</p></div>

**Electron affinity**

<span class="nw">\(\ce{X(g) + e^- -> X^-(g)}\).</span> Greater affinity = more energy released. Halogens, the most.

**Electronegativity**

Pauling: F (4.0) the most electronegative; Cs and Fr, the least. It increases upwards and to the right. Metallic character, the other way round.

**Ideas that often come up**

- Arrows are not a justification: give the cause.
- <span class="nw">\(IE_2 > IE_1\),</span> always.
- Halogens gain only one electron; alkaline earth metals form <span class="nw">\(\mathrm{M^{2+}}\).</span>
- A cation loses its outer shell: it is smaller than its atom.
{{< /resumen >}}
