---
title: "Topic 3: Chemical bonding"
description: "Topic 3 of Chemistry in the 2nd year of Bachillerato: ionic bonding and the Born–Haber cycle, Lewis structures, VSEPR geometry, hybridisation, polarity, intermolecular forces, metallic bonding, properties of substances and how it comes up in the PAU in Andalusia."
summary: "Ionic, covalent and metallic: Born–Haber, Lewis, VSEPR, hybridisation, polarity and intermolecular forces, with PAU exam questions."
date: 2026-12-01
weight: 30
tema: 3
materia: ["quimica"]
pdf: "apuntes-enlace.pdf"
paginas: 22
tags: ["ionic bonding", "covalent bonding", "molecular geometry", "hybridisation", "intermolecular forces"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block A"
  pregunta: "Why is water a liquid and CO₂ a gas, when water molecules weigh less than half as much as carbon dioxide molecules?"
  texto: "Because the properties of a substance depend not only on how its atoms are joined, but also on the shape of its molecules and how they attract each other. CO₂ is linear and non-polar; water is bent, polar, and its molecules are held together by hydrogen bonds."
  figura: "apertura.png"
  figura_alt: "Sodium chloride crystal in perspective: large violet spheres (chloride ions) and small orange ones (sodium ions) alternating in a cubic lattice."
  cita:
    texto: "…sufficient stability to make it convenient to consider it as an independent molecular species."
    autor: "Linus Pauling"
    obra: "*The Nature of the Chemical Bond*, 1939"
  pau:
    n: 37
    de: 42
    texto: "Andalusian PAU papers since 2020 have a question on bonding: geometry, hybridisation and polarity, or properties of substances. It is the most common option in question 1."
---

{{< katex >}}

## 3.1 Why do atoms bond?

Apart from the noble gases, atoms are almost never found on their own: they join together to form molecules or crystals. They bond because the combination has **less energy** than the separate atoms.

{{< margen >}}The bond energy of \(\ce{H2}\) is 436 kJ/mol: the energy needed to break a mole of bonds, and the energy released when they form.{{< /margen >}}

When two hydrogen atoms approach, each nucleus attracts the other’s electron and the energy falls; if they get too close, the repulsion between the nuclei takes over and the energy rises. Between the two there is a distance at which the energy is lowest: the **bond length**, and the energy released is the **bond energy**.

{{< figura src="curva-h-en.svg" alt="Graph of energy against the distance between the nuclei of two hydrogen atoms: at short distances the energy rises steeply (repulsion between the nuclei), it has a minimum of −436 kJ/mol at 74 pm (the H2 molecule) and tends to zero when the atoms are apart." ancho="340" pie="Energy of two hydrogen atoms against the distance between their nuclei. The minimum, at 74 pm, is the \(\ce{H2}\) molecule." >}}

### The octet rule

{{< margen nota "Lewis and Kossel, 1916" >}}They proposed that atoms bond to reach the configuration of a noble gas: Kossel for ionic compounds and Lewis for covalent ones.{{< /margen >}}

Noble gases, with a full valence shell <span class="nw">\((n\mathrm{s^2}\,n\mathrm{p^6})\),</span> hardly react. Other atoms tend to **gain, lose or share electrons** until they have eight in their valence shell (two for hydrogen). It is a rule, not a law: it has exceptions, which we will see in section 3.3.

### Three types of bond

{{< margen pau >}}Deciding the type of bond is the first step in the properties questions: P15 b), P16 a), P21, P24 a) and P26 a).{{< /margen >}}

The type of bond depends on the electronegativity of the atoms that join:

| Joining | Bond | What the electrons do |
| :--- | :--- | :--- |
| **Metal and non-metal** | Ionic | The metal gives them up and the non-metal takes them: ions form. |
| **Non-metal and non-metal** | Covalent | They are shared in pairs. |
| **Metal and metal** | Metallic | They are delocalised over the whole crystal. |

{{< margen >}}As a guide, if the electronegativity difference is above 1.7, the bond is mainly ionic. There is no sharp border: covalent bonds between different atoms have some ionic character.{{< /margen >}}

All three are strong bonds, holding atoms or ions together. Between molecules there are also **intermolecular forces**, much weaker, on which the state and solubility of molecular substances depend (section 3.7).

## 3.2 Ionic bonding

When a metal with a low ionisation energy meets a non-metal with a high electron affinity, the metal gives up its valence electrons and the non-metal takes them. Both are left with a noble-gas configuration:

\[
\begin{aligned}
&\ce{Na}\ \mathrm{([Ne]\,3s^1)} \longrightarrow \ce{Na+}\ \mathrm{([Ne])} + \ce{e-}\\
&\ce{Cl}\ \mathrm{([Ne]\,3s^2\,3p^5)} + \ce{e-} \longrightarrow \ce{Cl-}\ \mathrm{([Ar])}
\end{aligned}
\]

The **ionic bond** is the electrostatic attraction between the oppositely charged ions that form.

### Ionic lattices

{{< margen >}}That is why the formula of an ionic compound, \(\ce{NaCl}\) or <span class="nw">\(\ce{CaF2}\),</span> does not stand for a molecule: it gives the ratio of the ions.{{< /margen >}}

The attraction between ions has no preferred direction: each ion attracts all the oppositely charged ions around it. So no molecules form, but **crystal lattices**, in which the ions are arranged in three dimensions. The number of oppositely charged ions around each ion is the **coordination number**: 6 in sodium chloride, 8 in caesium chloride. It depends mainly on the ratio of the radii of the ions.

### Lattice energy

{{< margen pau >}}Lattice energy and Born–Haber: P14; comparing lattice energies: P10 c), P16 c), P17 a) and c).{{< /margen >}}

The **lattice energy**, <span class="nw">\(U\),</span> is the energy released when a mole of ionic crystal forms from its ions in the gas phase:

\[
\ce{Na^+(g) + Cl^-(g) -> NaCl(s)} \qquad U = -786\ \mathrm{kJ\,mol^{-1}}
\]

{{< margen >}}Some books define it the other way round, as the energy needed to separate the crystal into its gaseous ions, and give it a positive sign. The absolute value is the same.{{< /margen >}}

It measures the stability of the crystal: the larger it is in absolute value, the more strongly the ions are held. Since the force between the ions is Coulomb’s, the lattice energy is larger the **greater the charge** on the ions and the **shorter the distance** between them, that is, the smaller they are:

{{< formula >}}|U| \propto \frac{z_+ \cdot z_-}{r_+ + r_-}{{< /formula >}}

where \(z_+\) and \(z_-\) are the charges on the ions (in absolute value) and \(r_+\) and <span class="nw">\(r_-\),</span> their radii. It also depends on the type of lattice.

{{< margen >}}From fluoride to iodide the radius of the anion grows and the lattice energy falls. <span class="nw">\(\ce{MgO}\),</span> with ions of charge \(2+\) and <span class="nw">\(2-\),</span> has a lattice energy about five times that of <span class="nw">\(\ce{NaCl}\).</span>{{< /margen >}}

|  | \(\ce{NaF}\) | \(\ce{NaCl}\) | \(\ce{NaBr}\) | \(\ce{NaI}\) | \(\ce{MgO}\) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **\(U\) (kJ/mol)** | −923 | −786 | −747 | −704 | ≈ −3800 |
| **Melting point (°C)** | 993 | 801 | 747 | 661 | 2852 |

So, ordering <span class="nw">\(\ce{NaCl}\),</span> \(\ce{NaF}\) and \(\ce{MgO}\) (example 3.1 in the PDF): \(\ce{NaF}\) beats \(\ce{NaCl}\) because <span class="nw">\(\ce{F-}\),</span> with one shell fewer, is smaller; \(\ce{MgO}\) has doubly charged ions (product of charges 4 instead of 1) that are also small. The larger the lattice energy, the harder it is to separate the ions and the higher the melting point: <span class="nw">\(\ce{NaCl} < \ce{NaF} < \ce{MgO}\).</span>

### The Born–Haber cycle

Lattice energy cannot be measured directly, because the gaseous ions cannot be obtained on their own. It is calculated with the **Born–Haber cycle**: forming the crystal from the elements is split into steps whose energies are known. Since energy does not depend on the path (Hess’s law, studied in topic 4), the enthalpy of formation is the sum of the steps:

{{< formula >}}\Delta H_f = \Delta H_{\text{sub}} + \tfrac{1}{2}\,\Delta H_{\text{dis}} + IE + EA + U{{< /formula >}}

{{< figura src="born-haber-en.svg" alt="Energy-level diagram of the Born–Haber cycle for KCl: from K(s) + ½ Cl2(g), steps up for sublimation (+89), half dissociation (+121) and ionisation (+419), a step down for electron affinity (−349) to K+(g) + Cl−(g) and the big drop of the lattice energy U to KCl(s); the enthalpy of formation, −437, goes straight from the elements to KCl(s)." ancho="360" pie="Born–Haber cycle for potassium chloride. Energies in kJ/mol. The enthalpy of formation (orange) equals the sum of the five steps." >}}

{{< margen >}}Forming one mole of \(\ce{KCl}\) needs only half a mole of <span class="nw">\(\ce{Cl2}\):</span> take half the dissociation energy.{{< /margen >}}

{{< resuelto "3.2" "Lattice energy of potassium chloride" >}}
Work out the lattice energy of \(\ce{KCl}\) from these data (in kJ/mol): enthalpy of sublimation of potassium, 89; dissociation energy of <span class="nw">\(\ce{Cl2}\),</span> 242; ionisation energy of potassium, 419; electron affinity of chlorine, −349; enthalpy of formation of <span class="nw">\(\ce{KCl(s)}\),</span> −437.
<!-- resolucion -->
The steps are: sublime the potassium, <span class="nw">\(\ce{K(s) -> K(g)}\);</span> dissociate half a mole of chlorine, <span class="nw">\(\ce{1/2 Cl2(g) -> Cl(g)}\);</span> ionise the potassium, <span class="nw">\(\ce{K(g) -> K^+(g) + e-}\);</span> form the anion, <span class="nw">\(\ce{Cl(g) + e- -> Cl^-(g)}\);</span> and bring the ions together, <span class="nw">\(\ce{K^+(g) + Cl^-(g) -> KCl(s)}\).</span> Solving for <span class="nw">\(U\):</span>

\[
\begin{aligned}
U &= \Delta H_f - \Delta H_{\text{sub}} - \tfrac{1}{2}\Delta H_{\text{dis}} - IE - EA\\
&= -437 - 89 - 121 - 419 + 349 = -717\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

### Properties of ionic compounds

{{< margen pau >}}Properties of ionic compounds: P20 a) and c), P21 a), P24, P25 b) and c), P30 and P31.{{< /margen >}}

- They are **solids** at room temperature, with **high melting and boiling points**: to melt them, the attraction between the ions of the whole lattice must be overcome.
- They are **hard** (difficult to scratch) but **brittle**: a blow shifts a plane of ions and brings ions of the same sign face to face, and they repel.
- Many are **soluble in water**: polar water molecules surround the ions and pull them out of the lattice (ion–dipole interaction). They do not dissolve in non-polar solvents.
- They **do not conduct electricity when solid**, because the ions are fixed in the lattice. **They conduct when molten or dissolved**, when the ions can move.

{{< figura src="fragil-en.svg" alt="Top: two rows of alternating positive and negative ions; after one row is shifted, ions of the same sign face each other and repel. Bottom: two rows of metal cations in a cloud of electrons; after the shift, the cloud still holds them together." ancho="420" pie="A blow shifts the planes of ions. In an ionic crystal it brings ions of the same sign together and the crystal breaks; in a metal, the cations are still surrounded by electrons and the metal bends without breaking." >}}

## 3.3 Covalent bonding: Lewis structures

When two non-metals join, neither gives electrons to the other: both have high ionisation energies. Instead they **share pairs of electrons**, so that each completes its octet. In the chlorine molecule, each atom has seven valence electrons and shares one with the other:

{{< figura src="lewis-cl2.svg" alt="Lewis structure of chlorine: Cl–Cl, with three lone pairs on each atom." ancho="85" >}}

{{< margen >}}A shared pair is shown as a line. Pairs not involved in bonding are **lone pairs** (or non-bonding pairs).{{< /margen >}}

If two or three pairs are shared, the bond is **double** or **triple**: <span class="nw">\(\ce{O=O}\),</span> <span class="nw">\(\ce{N#N}\).</span>

### How to draw a Lewis structure

{{< margen pau >}}Lewis structures: P5 a) and P9 a). They are also the first step in applying VSEPR.{{< /margen >}}

1. Add up the valence electrons of all the atoms (add one for each negative charge on an ion and take one away for each positive one).
2. Choose the **central atom**: the least electronegative, not counting hydrogen, which is never central.
3. Join the outer atoms to the central one with single bonds.
4. Complete the octets of the outer atoms with lone pairs (hydrogen has only two electrons).
5. Put any electrons left over on the central atom.
6. If the central atom does not have eight electrons, turn lone pairs on neighbouring atoms into double or triple bonds.

{{< resuelto "3.3" "Lewis structures of CO₂ and HCN" >}}
Draw the Lewis structures of carbon dioxide and hydrogen cyanide.
<!-- resolucion -->
<span class="nw">\(\ce{CO2}\):</span> \(4 + 2 \times 6 = 16\) electrons, 8 pairs. Carbon is central. With two single bonds and three lone pairs on each oxygen all 8 pairs are used, but carbon is left with four electrons: each oxygen turns a lone pair into a second bond.

<span class="nw">\(\ce{HCN}\):</span> \(1 + 4 + 5 = 10\) electrons, 5 pairs. Carbon is central. With the H–C and C–N bonds and three pairs on nitrogen all 5 pairs are used; carbon has four electrons, so two of nitrogen’s pairs become part of a triple bond:

![Lewis structures: O=C=O with two lone pairs on each oxygen, and H–C≡N with one lone pair on nitrogen.](lewis-co2-hcn.svg)
{{< /resuelto >}}

### Exceptions to the octet rule

- **Incomplete octet.** Boron and beryllium form molecules in which the central atom has fewer than eight electrons: in <span class="nw">\(\ce{BF3}\),</span> boron has six; in <span class="nw">\(\ce{BeCl2}\),</span> beryllium has four.
- **Expanded octet.** Elements in period 3 and below can have more than eight electrons, because they have empty d orbitals: phosphorus in \(\ce{PCl5}\) has ten; sulfur in <span class="nw">\(\ce{SF6}\),</span> twelve.

{{< figura src="lewis-octeto.svg" alt="Lewis structures of BF3 (boron with three bonds and no lone pairs) and BeCl2 (Cl–Be–Cl, beryllium with no lone pairs)." ancho="240" >}}

{{< margen >}}In the ammonium ion, <span class="nw">\(\ce{NH4+}\),</span> nitrogen supplies both electrons of the fourth bond, to the <span class="nw">\(\ce{H+}\).</span> Once formed, it is the same as the other three.{{< /margen >}}

**Dative covalent bond.** Sometimes both electrons of the shared pair come from the same atom: it is a **dative (coordinate) covalent bond**, like the one ammonia forms with an \(\ce{H+}\) ion.

### Bond length and bond energy

{{< margen pau >}}Multiple bonds and bond length: P10 a) and P27 c).{{< /margen >}}

The more pairs two atoms share (the higher the **bond order**), the more tightly they are held: the bond is shorter and stronger.

| Bond | Example | Length (pm) | Energy (kJ/mol) |
| :--- | :--- | ---: | ---: |
| **Single, \(\ce{C-C}\)** | ethane, \(\ce{CH3-CH3}\) | 154 | 347 |
| **Double, \(\ce{C=C}\)** | ethene, \(\ce{CH2=CH2}\) | 134 | 614 |
| **Triple, \(\ce{C#C}\)** | ethyne, \(\ce{CH#CH}\) | 120 | 839 |

## 3.4 The shape of molecules: VSEPR

The Lewis structure says which atoms are joined, but not the shape of the molecule. To predict it, **valence shell electron pair repulsion theory** (VSEPR) is used:

{{< clave "The idea of VSEPR" >}}
The electron pairs in the valence shell of the central atom, **bonding and lone**, repel each other and get **as far apart as possible**. A double or triple bond counts as a single direction, like a single bond.
{{< /clave >}}

{{< margen pau >}}Geometry by VSEPR: P1 a), P2 b), P3 b), P5 b), P7 a), P9 b), P11 b) and P12 a). The Spanish PDF calls it TRPECV.{{< /margen >}}

To apply it: *1)* draw the Lewis structure; *2)* count the directions around the central atom (lone pairs plus bonded atoms); *3)* the number of directions gives the arrangement of the pairs, and *4)* the molecular shape is described using only the positions of the atoms.

{{< margen >}}Pairs: bonding + lone pairs on the central atom. In the drawings, the wedge comes towards the reader and the dashed line goes back; the violet lobes are lone pairs.{{< /margen >}}

| Pairs (arrangement) | Shape | Angle | Examples |
| :--- | :--- | :---: | :--- |
| 2 + 0<br><small>linear</small> | **linear** | 180° | <span class="nw">\(\ce{BeCl2}\),</span> \(\ce{CO2}\)<br>{{< mini src="mol-becl2.svg" alt="Linear BeCl2" ancho="66" >}} |
| 3 + 0<br><small>trigonal planar</small> | **trigonal planar** | 120° | \(\ce{BF3}\)<br>{{< mini src="mol-bf3.svg" alt="Trigonal planar BF3" ancho="58" >}} |
| 2 + 1<br><small>trigonal planar</small> | **bent** | < 120° | \(\ce{SO2}\)<br>{{< mini src="mol-so2.svg" alt="Bent SO2, with a lone pair on sulfur" ancho="58" >}} |
| 4 + 0<br><small>tetrahedral</small> | **tetrahedral** | 109.5° | <span class="nw">\(\ce{CH4}\),</span> \(\ce{CCl4}\)<br>{{< mini src="mol-ch4.svg" alt="Tetrahedral CH4" ancho="60" >}} |
| 3 + 1<br><small>tetrahedral</small> | **trigonal pyramidal** | 107° | \(\ce{NH3}\)<br>{{< mini src="mol-nh3.svg" alt="Trigonal pyramidal NH3, with a lone pair on nitrogen" ancho="60" >}} |
| 2 + 2<br><small>tetrahedral</small> | **bent** | 104.5° | \(\ce{H2O}\)<br>{{< mini src="mol-h2o.svg" alt="Bent H2O, with two lone pairs on oxygen" ancho="55" >}} |

{{< margen error >}}Saying \(\ce{NH3}\) is “tetrahedral”. Its four pairs are arranged tetrahedrally, but the shape of the molecule, which counts only the atoms, is trigonal pyramidal.{{< /margen >}}

**Lone pairs close up the angles.** A lone pair is attracted by only one nucleus and takes up more room than a bonding pair. Repulsions are greater the more lone pairs are involved:

\[
\text{lone–lone} > \text{lone–bonding} > \text{bonding–bonding}
\]

That is why the angle goes from 109.5° in methane (no lone pairs) to 107° in ammonia (one) and 104.5° in water (two).

{{< margen nota "Example 3.4" >}}<span class="nw">\(\ce{AsH3}\):</span> arsenic (group 15, like nitrogen) forms three bonds and has one lone pair left: trigonal pyramidal. <span class="nw">\(\ce{CS2}\):</span> <span class="nw">\(\ce{S=C=S}\),</span> with no lone pairs on carbon: linear, 180°.{{< /margen >}}

{{< ampliacion "Five and six pairs" >}}
With an expanded octet there are more directions. Five bonding pairs, as in <span class="nw">\(\ce{PCl5}\),</span> form a trigonal bipyramid (angles of 90° and 120°); six, as in <span class="nw">\(\ce{SF6}\),</span> an octahedron (90°). They have not come up in the Andalusian PAU.
{{< /ampliacion >}}

## 3.5 Valence bond theory and hybridisation

Lewis theory does not explain what the shared pairs are. **Valence bond theory** says that a covalent bond forms when **two half-filled atomic orbitals overlap**, each with one electron of opposite spin. The shared pair occupies the overlap region, between the two nuclei.

### σ and π bonds

- A **\(\sigma\) bond** (sigma) forms by **end-on overlap**, along the axis joining the nuclei. Every single bond is <span class="nw">\(\sigma\).</span>
- A **\(\pi\) bond** (pi) forms by **side-on overlap** of two parallel p orbitals, above and below the axis. It is weaker than the \(\sigma\) bond and stops the molecule rotating about the bond.

{{< margen >}}The bond in \(\ce{N2}\) is triple: one \(\sigma\) bond and two \(\pi\) bonds, formed with the three half-filled 2p orbitals of each nitrogen.{{< /margen >}}

A double bond is made of one \(\sigma\) and one \(\pi\) bond; a triple bond, of one \(\sigma\) and two <span class="nw">\(\pi\).</span>

### Hybridisation

{{< margen nota "Promotion" >}}Carbon, <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^2}\),</span> has two unpaired electrons. A 2s electron moves to the empty 2p orbital, leaving four: carbon can form four bonds.{{< /margen >}}

Methane has four identical C–H bonds at 109.5°, but carbon’s orbitals (one 2s and three 2p, at 90° to each other) are neither identical nor pointing in those directions. Valence bond theory explains this with **hybridisation**: the valence orbitals of the central atom mix and form the same number of **hybrid orbitals**, identical to each other and oriented as VSEPR predicts.

{{< figura src="hibridos-en.svg" alt="Three drawings of hybrid orbitals: sp3, four lobes at 109.5°; sp2, three lobes at 120° in a plane and one perpendicular p orbital; sp, two opposite lobes at 180° and two perpendicular p orbitals." ancho="380" pie="Hybrid orbitals (violet) and unhybridised p orbitals (green). The remaining p orbitals form the \(\pi\) bonds." >}}

{{< margen pau >}}Hybridisation of the central atom: P1 b), P2 c), P3 d), P4 c), P6 a), P7 b), P9 c), P11 c), P12 b), P13 a) and P18 c).{{< /margen >}}

| Pairs on central atom | Hybridisation | Arrangement | Examples |
| :---: | :---: | :--- | :--- |
| 2 | sp | linear, 180° | <span class="nw">\(\ce{BeCl2}\);</span> carbon in \(\ce{CO2}\) and in ethyne |
| 3 | sp² | trigonal planar, 120° | <span class="nw">\(\ce{BF3}\);</span> carbon in ethene |
| 4 | sp³ | tetrahedral, 109.5° | <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{NH3}\),</span> \(\ce{H2O}\) |

{{< margen error >}}Counting \(\pi\) bonds when deciding the hybridisation. Only \(\sigma\) bonds and lone pairs count: the carbon in \(\ce{CO2}\) has two double bonds and is sp.{{< /margen >}}

The hybridisation follows from the number of pairs on the central atom, counting lone pairs and each bonded atom once. Lone pairs also occupy hybrid orbitals: the nitrogen in ammonia and the oxygen in water are sp³.

{{< margen nota "Example 3.5" >}}In propyne, <span class="nw">\(\ce{CH#C-CH3}\),</span> the two carbons of the triple bond are sp and the \(\ce{CH3}\) carbon, sp³. It has \(4 + 1 + 1 = 6\) \(\sigma\) bonds and 2 \(\pi\) bonds (those of the triple bond).{{< /margen >}}

## 3.6 Polarity of molecules

### Polar bonds

{{< margen >}}Pauling electronegativities: H 2.20; C 2.55; S 2.58; N 3.04; Cl 3.16; O 3.44; F 3.98.{{< /margen >}}

If the two atoms in a covalent bond are the same, the pair is shared equally: the bond is **non-polar** <span class="nw">(\(\ce{H2}\),</span> <span class="nw">\(\ce{Cl2}\)).</span> If they are different, the more electronegative one pulls the pair more and gets a partial negative charge, <span class="nw">\(\delta^-\);</span> the other is left with a partial positive charge, <span class="nw">\(\delta^+\).</span> The bond is **polar**, and more so the greater the difference in electronegativity.

{{< margen nota "Dipole moment" >}}<span class="nw">\(\vec\mu = q\,\vec d\).</span> It is measured in debyes: 1 D = \(3.34\times 10^{-30}\) C·m. Water’s is 1.85 D.{{< /margen >}}

The polarity of a bond is measured by its **dipole moment**, <span class="nw">\(\vec\mu\),</span> a vector along the bond. In the drawings we show it as an arrow pointing towards the more electronegative atom.

### Polar and non-polar molecules

{{< margen pau >}}Polarity of the molecule: P1 c), P2 d), P3 c), P4 a), P5 c), P6 b), P7 c), P8, P12 c), P13 b) and P15 c).{{< /margen >}}

The dipole moment of the molecule is the **vector sum** of the bond moments, so it depends on the shape:

- If the molecule is **symmetrical** and all the atoms joined to the central one are the same, the moments cancel: the molecule is **non-polar** even though its bonds are polar <span class="nw">(\(\ce{CO2}\),</span> <span class="nw">\(\ce{BF3}\),</span> <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{CCl4}\)).</span>
- If the central atom has **lone pairs** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{NH3}\))</span> or the bonded atoms are **different** <span class="nw">(\(\ce{CH3Cl}\)),</span> the moments do not cancel: the molecule is **polar**.

{{< figura src="polaridad-en.svg" alt="Four molecules with their bond moments: CO2, linear, the two opposite moments cancel (non-polar); H2O, bent, resultant moment upwards (polar); BF3, trigonal planar, they cancel (non-polar); NH3, trigonal pyramidal, resultant moment (polar)." ancho="440" pie="Bond dipole moments (thin arrows) and resultant moment of the molecule (thick arrow). The shape decides whether they cancel." >}}

{{< margen error >}}Thinking that a molecule with polar bonds must be polar, or that a tetrahedral molecule is always non-polar. \(\ce{CO2}\) has polar bonds and is non-polar; \(\ce{CH3Cl}\) is tetrahedral and polar.{{< /margen >}}

{{< resuelto "3.6" "Carbon tetrachloride and trichloromethane" >}}
Justify whether the molecules \(\ce{CCl4}\) and \(\ce{CHCl3}\) are polar.
<!-- resolucion -->
In both, carbon has four bonding pairs and no lone pairs: they are tetrahedral, with sp³ carbon. The \(\ce{C-Cl}\) bonds are polar (3.16 against 2.55).

In <span class="nw">\(\ce{CCl4}\),</span> the four moments are equal and point to the corners of a regular tetrahedron: they cancel and the molecule is **non-polar**. In <span class="nw">\(\ce{CHCl3}\),</span> one of the bonds is <span class="nw">\(\ce{C-H}\),</span> much less polar than the \(\ce{C-Cl}\) bonds: the moments do not balance and the molecule is **polar**.
{{< /resuelto >}}

## 3.7 Intermolecular forces

{{< margen >}}A covalent bond is between 150 and 1000 kJ/mol; a hydrogen bond, between 10 and 40; van der Waals forces, a few.{{< /margen >}}

Molecules attract each other with forces much weaker than bonds. When a molecular substance melts or boils, **covalent bonds are not broken**, but these **intermolecular forces**. That is why the melting and boiling points of molecular substances and their solubility depend on them.

### Van der Waals forces

- **Dipole–dipole.** Between polar molecules: the \(\delta^+\) end of one attracts the \(\delta^-\) end of its neighbour <span class="nw">(\(\ce{HCl}\),</span> <span class="nw">\(\ce{CH3Cl}\)).</span>
- **Dispersion forces** (London forces). The movement of electrons creates small instantaneous dipoles, which induce others in neighbouring molecules. They act between **all molecules** and are the only ones between non-polar molecules. They are **stronger the larger the molecule**: it has more electrons and its cloud is more easily distorted.

{{< margen pau >}}Size and dispersion forces: P18 a), P20 d), P22 c) and P28 b) and c).{{< /margen >}}

That is why, at room temperature, fluorine and chlorine are gases, bromine is a liquid and iodine a solid; and in alkanes the boiling point rises with the number of carbons.

### Hydrogen bonding

{{< margen error >}}Thinking there is hydrogen bonding in any molecule with hydrogen. \(\ce{CH4}\) and \(\ce{H2S}\) do not form it: the hydrogen must be bonded to F, O or N.{{< /margen >}}

When hydrogen is bonded to a **very electronegative, small atom (F, O or N)**, it is left almost without electrons and strongly attracts a lone pair on an F, O or N atom of another molecule. This is the **hydrogen bond**, the strongest of the intermolecular forces.

{{< figura src="ebullicion-en.svg" alt="Graph of the boiling points of the hydrides of groups 14 to 17 in periods 2 to 5. In group 14 (CH4 to SnH4) they always rise; in groups 15, 16 and 17, the first (NH3, H2O and HF) is much higher than the next: H2O boils at 100 °C." ancho="300" pie="Boiling points of the hydrides of groups 14 to 17. In each group they rise with size, except \(\ce{NH3}\), \(\ce{H2O}\) and \(\ce{HF}\), which form hydrogen bonds." >}}

{{< margen pau >}}Hydrogen bonding: P17 b), P19 d), P20 b), P22 a) and b), P26, P27 b), P28 a) and P29 a) and b).{{< /margen >}}

It explains the anomalous behaviour of water: without hydrogen bonds it would boil at about −80 °C, as you would expect from its size; it boils at 100 °C. It is also essential in living things: it holds the two strands of DNA together (two bonds between adenine and thymine, three between guanine and cytosine) and gives proteins their shape.

{{< ampliacion "Why ice floats" >}}
In ice, each water molecule forms four hydrogen bonds pointing tetrahedrally, and the molecules are left in an open lattice, with gaps. On melting, some of those bonds break and the molecules move closer: liquid water (1.00 g/cm³) is denser than ice (0.92 g/cm³). That is why lakes freeze from the top and life goes on underneath.
{{< /ampliacion >}}

### How to compare boiling points

{{< clave "Comparing molecular substances" >}}
If the molecules are of **similar size**, the type of force decides:

\[
\text{hydrogen bond} > \text{dipole–dipole} > \text{dispersion only}
\]

If they have the **same type of forces**, size decides: the larger molecule has stronger dispersion forces.
{{< /clave >}}

{{< margen >}}Ethanol and dimethyl ether have the same molecular formula, <span class="nw">\(\ce{C2H6O}\):</span> they are isomers (topic 9).{{< /margen >}}

{{< resuelto "3.7" "Three substances of similar mass" >}}
Ethanol, <span class="nw">\(\ce{CH3CH2OH}\),</span> and dimethyl ether, <span class="nw">\(\ce{CH3OCH3}\),</span> have the same molar mass, 46 g/mol; propane, <span class="nw">\(\ce{CH3CH2CH3}\),</span> has 44 g/mol. Explain why their boiling points are 78 °C, −24 °C and −42 °C, respectively.
<!-- resolucion -->
Since their size is similar, their dispersion forces are similar, and the difference comes from the type of force. Propane is non-polar: it has only dispersion forces, and boils lowest. Dimethyl ether is polar (oxygen has two lone pairs and the molecule is bent around it): it adds dipole–dipole forces. Ethanol has a hydrogen bonded to oxygen and its molecules form **hydrogen bonds**: it has the highest boiling point, and is the only liquid at room temperature.
{{< /resuelto >}}

### Solubility

{{< margen pau >}}Solubility in water: P1 d), P4 b), P6 c), P13 c), P18 b), P19 c), P21 a) and d), P24 c), P26 c) and P30 a).{{< /margen >}}

A substance dissolves in a solvent when the new attractions between its particles and those of the solvent make up for the ones that are broken. In practice, **like dissolves like**:

- In **water**, which is polar, ionic compounds dissolve (ion–dipole), as do substances that form hydrogen bonds with it (methanol, ethanol, ammonia). Small polar molecules dissolve to some extent.
- **Non-polar** substances <span class="nw">(\(\ce{I2}\),</span> <span class="nw">\(\ce{CCl4}\),</span> oils) do not dissolve in water, but do in non-polar solvents such as hexane.

## 3.8 Metallic bonding

### The electron sea model

{{< margen pau >}}Metallic bonding and properties of metals: P20 c), P21 b), P23 b), P30 c) and P31 b).{{< /margen >}}

Metals have few valence electrons and low ionisation energies. In a metal crystal, each atom gives up its valence electrons, which become **delocalised**: they belong not to any atom, but to the whole crystal. The metal is a **lattice of cations** in a **sea** (or gas) **of electrons**, which holds them together.

{{< figura src="metal-en.svg" alt="Three rows of metal cations marked + inside a cloud of dots representing delocalised electrons." ancho="300" pie="Electron sea model. A metal has no anions: only cations and electrons." >}}

### Band theory

{{< margen >}}The orbitals of \(N\) atoms form \(N\) crystal orbitals, so close in energy that they form a continuous band.{{< /margen >}}

In a crystal, the orbitals of all the atoms combine into **energy bands**. The valence electrons occupy the **valence band**; above it is the **conduction band**. A solid conducts electricity if there are electrons that can move into nearby empty levels and travel through the crystal:

- In **conductors** (metals), the valence band is half full or overlaps the conduction band.
- In **insulators**, they are separated by a very wide forbidden gap.
- In **semiconductors** (silicon, germanium), the gap is small: with heat or light some electrons jump to the conduction band, and their conductivity increases on heating, the opposite of metals.

{{< figura src="bandas-en.svg" alt="Three pairs of energy bands: in the conductor, the valence and conduction bands overlap; in the semiconductor they are separated by a small gap; in the insulator, by a large gap." ancho="340" pie="Valence bands (violet) and conduction bands (light). What distinguishes a conductor, a semiconductor and an insulator is the gap between them." >}}

{{< margen nota "Doping" >}}Adding a little phosphorus (five valence electrons) to silicon leaves extra electrons: an n-type semiconductor. With boron (three) there are electrons missing: p-type.{{< /margen >}}

**Semiconductors and superconductors.** Semiconductors are the basis of electronics: transistors and chips, LEDs and solar cells. **Superconductors** are materials that, below a critical temperature, conduct current with no resistance at all; they are used in the magnets of MRI scanners and in magnetic levitation trains.

### Properties of metals

- They are **good conductors** of electricity and heat, when solid and when molten: the delocalised electrons move freely.
- They are **ductile** (they can be drawn into wires) and **malleable** (into sheets): when planes of cations shift, the electron sea keeps holding them together (figure in section 3.2).
- They have a metallic **lustre**: the free electrons absorb and re-emit light.
- Their melting points vary widely: mercury melts at −39 °C, sodium at 98 °C and tungsten at 3422 °C. They do not dissolve in water.

## 3.9 Properties and type of substance

### Covalent molecular substances and covalent networks

Covalent substances are of two very different kinds:

- **Molecular** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{CO2}\),</span> <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{I2}\)):</span> the atoms form molecules, and the molecules are held together by weak intermolecular forces. They have low melting points (many are gases or liquids) and do not conduct electricity.
- **Covalent networks** (diamond, graphite, silica <span class="nw">\(\ce{SiO2}\)):</span> every atom in the crystal is held by covalent bonds; the whole crystal is a “giant molecule”. To melt them, covalent bonds must be broken: their melting points are extremely high (over 3500 °C for diamond), and they are very hard and insoluble.

{{< margen >}}Graphite, unlike diamond, conducts electricity: each carbon is sp² and the electrons in its p orbitals are delocalised along each layer.{{< /margen >}}

That is why (example 3.8 in the PDF) \(\ce{CO2}\) is a gas and \(\ce{SiO2}\) melts at about 1700 °C, even though silicon and carbon are in the same group: carbon forms complete \(\ce{O=C=O}\) molecules, linear and non-polar, held together only by dispersion forces; silicon, which is larger, does not form double bonds with oxygen and bonds with single bonds to four oxygens, forming a three-dimensional covalent network.

| | Ionic | Molecular | Covalent networks | Metallic |
| :--- | :--- | :--- | :--- | :--- |
| **Particles** | ions | molecules | atoms | cations and electrons |
| **Broken on melting** | ionic bonds | intermolecular forces | covalent bonds | metallic bond |
| **At 25 °C** | solid | gases, liquids or soft solids | solid | solid (except Hg) |
| **Melting point** | high | low | very high | variable |
| **In water** | many soluble | polar ones somewhat; non-polar no | insoluble | insoluble |
| **Conductivity** | molten or dissolved | no | no (except graphite) | yes, solid |
| **Mechanical** | hard and brittle | soft | very hard | ductile and malleable |
| **Examples** | <span class="nw">\(\ce{NaCl}\),</span> \(\ce{CaO}\) | <span class="nw">\(\ce{H2O}\),</span> <span class="nw">\(\ce{I2}\),</span> \(\ce{CH4}\) | diamond, \(\ce{SiO2}\) | Fe, Cu, Na |

### How to justify a property

{{< margen nota "In the PAU" >}}Properties questions always say “according to the type of bond” or “justify”. Saying “it is ionic” is not enough: you must say what is broken or what moves.{{< /margen >}}

The table summarises the properties of the four types of substance. To justify a property: *1)* identify the type of substance from the elements it contains; *2)* say what particles it is made of and what holds them together (what must be overcome to melt or dissolve it, or what moves to conduct), and *3)* link that to the property and conclude.

## How the PAU asks it {.pau}

Five of the 31 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="4" ref="July 2024 · Main exam" apartado="Question B3" >}}
Given the molecules \(\ce{NCl3}\) and <span class="nw">\(\ce{BCl3}\):</span> *a)* Explain why \(\ce{NCl3}\) is polar while \(\ce{BCl3}\) is non-polar. *b)* Justify the solubility of both substances in water. *c)* Give the hybridisation of the central atom in each molecule.
<!-- solucion -->
*a)* Nitrogen has three bonding pairs and one lone pair: \(\ce{NCl3}\) is trigonal pyramidal and the \(\ce{N-Cl}\) moments do not cancel. Boron has three bonding pairs and no lone pair: \(\ce{BCl3}\) is trigonal planar and the three equal moments cancel. *b)* <span class="nw">\(\ce{NCl3}\),</span> polar, is somewhat soluble; <span class="nw">\(\ce{BCl3}\),</span> non-polar, is not. *c)* N: sp³; B: sp².
{{< /pau >}}

{{< pau n="14" ref="July 2021 · Reserve" apartado="Question B3" >}}
*a)* What is lattice energy? Say what factors it depends on. *b)* Draw a diagram of the Born–Haber cycle for NaCl. *c)* Work out the lattice energy of NaCl from the following data: enthalpy of sublimation of Na(s) = 109 kJ/mol; enthalpy of dissociation of \(\ce{Cl2(g)}\) = 242 kJ/mol; ionisation energy of Na(g) = 496 kJ/mol; electron affinity of Cl(g) = −348 kJ/mol; enthalpy of formation of NaCl(s) = −411 kJ/mol.
<!-- solucion -->
*a)* It is the energy released when a mole of crystal forms from its gaseous ions; it is larger the greater the charge on the ions and the smaller their size. *b)* As in the figure in section 3.2, with sodium instead of potassium. *c)* <span class="nw">\(U = -411 - 109 - 121 - 496 + 348\)</span> <span class="nw">\(= -789\ \mathrm{kJ\,mol^{-1}}\).</span>
{{< /pau >}}

{{< pau n="16" ref="July 2023 · Main exam" apartado="Question B3" >}}
Answer the following, giving reasons: *a)* For the compounds \(\ce{CaF2}\) and <span class="nw">\(\ce{CO2}\),</span> identify the main type of bond in each. *b)* Put <span class="nw">\(\ce{CaF2}\),</span> \(\ce{CO2}\) and \(\ce{H2O}\) in order of increasing boiling point. *c)* Of the compounds <span class="nw">\(\ce{NaF}\),</span> \(\ce{KF}\) and <span class="nw">\(\ce{LiF}\),</span> which has the largest lattice energy?
<!-- solucion -->
*a)* <span class="nw">\(\ce{CaF2}\):</span> ionic (metal and non-metal); <span class="nw">\(\ce{CO2}\):</span> covalent (two non-metals). *b)* <span class="nw">\(\ce{CO2} < \ce{H2O} < \ce{CaF2}\):</span> \(\ce{CO2}\) is non-polar (dispersion only), water forms hydrogen bonds and \(\ce{CaF2}\) is an ionic lattice. *c)* <span class="nw">\(\ce{LiF}\):</span> the charges are the same and \(\ce{Li+}\) is the smallest cation.
{{< /pau >}}

{{< pau n="18" ref="June 2026 · Main exam" apartado="Question 1B" >}}
Justify whether the following statements are true or false: *a)* \(\ce{CH4}\) has a lower melting point than <span class="nw">\(\ce{CCl4}\).</span> *b)* \(\ce{CCl4}\) is not soluble in water. *c)* The central atom in \(\ce{BF3}\) is sp³ hybridised. *d)* \(\ce{BF3}\) is a good conductor of electricity.
<!-- solucion -->
*a)* True: both are non-polar, and <span class="nw">\(\ce{CCl4}\),</span> being larger, has stronger dispersion forces. *b)* True: it is non-polar. *c)* False: three bonding pairs and no lone pair, sp². *d)* False: it is a molecular substance, with no charges that can move.
{{< /pau >}}

{{< pau n="23" ref="June 2024 · Reserve" apartado="Question B3" >}}
Justify whether the following statements are true or false: *a)* If a molecule is non-polar it cannot contain polar bonds. *b)* In a metallic solid the cations and anions occupy fixed positions in the metal lattice. *c)* The \(\ce{BCl3}\) molecule is trigonal planar.
<!-- solucion -->
*a)* False: \(\ce{CO2}\) and \(\ce{CCl4}\) have polar bonds and are non-polar, because the moments cancel by symmetry. *b)* False: a metal has no anions, only cations and delocalised electrons. *c)* True: three bonding pairs, no lone pairs, at 120°.
{{< /pau >}}

All 31 PAU questions, 16 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Types of bond**

Metal + non-metal: ionic · non-metal + non-metal: covalent · metal + metal: metallic

**Ionic bonding**

<span class="nw">\(|U| \propto z_+ z_-/(r_+ + r_-)\):</span> more charge and smaller size, larger \(U\) and higher melting point.

Born–Haber: \(\Delta H_f = \Delta H_{\text{sub}} + \tfrac12\Delta H_{\text{dis}} + IE + EA + U\)

**Lewis and VSEPR**

Pairs on the central atom (bonding + lone): 2 linear · 3 trigonal · 4 tetrahedral. Shape: atoms only.

Lone pairs close up angles: 109.5° (CH₄), 107° (NH₃), 104.5° (H₂O).

**Hybridisation**

2 pairs sp · 3 sp² · 4 sp³. Double: σ + π; triple: σ + 2π.
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Polarity</p><p>Polar bonds + symmetrical shape = non-polar molecule. Lone pairs or different atoms = polar.</p></div>

**Intermolecular forces**

Hydrogen bond (H bonded to F, O or N) > dipole–dipole > dispersion. Same type: size decides.

Like dissolves like.

**Metallic**

Cations in a sea of electrons: conductors, ductile and malleable. Bands: conductor, semiconductor, insulator.

**Ideas that often come up**

- Boiling a molecular substance does not break covalent bonds.
- Ionic compounds conduct molten or dissolved, not solid.
- <span class="nw">\(\ce{NH3}\):</span> trigonal pyramidal, not “tetrahedral”.
- Covalent networks: extremely high melting points.
{{< /resumen >}}
