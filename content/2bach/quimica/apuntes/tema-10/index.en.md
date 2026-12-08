---
title: "Topic 10: Organic reactions and polymers"
description: "Topic 10 of Chemistry in the 2nd year of Bachillerato: types of organic reactions, combustion, substitution, addition and Markovnikov's rule, elimination and Saytzeff's rule, esterification, oxidation of alcohols, addition and condensation polymers, plastics and the environment, and how it comes up in the PAU in Andalusia."
summary: "How each functional group reacts: combustion, substitution, addition, elimination, condensation and redox, and polymers, with PAU exam questions."
date: 2026-12-01
weight: 100
tema: 10
materia: ["quimica"]
pdf: "apuntes-reactividad-polimeros.pdf"
paginas: 14
tags: ["organic reactions", "Markovnikov", "esterification", "polymers", "plastics"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block C"
  pregunta: "How does a gas from petroleum become a plastic bag?"
  texto: "Ethene is a gas obtained from petroleum. Its double bond can open and join that of another molecule, and another, until chains of thousands of carbon atoms form: polyethene. Knowing how each functional group reacts lets you turn some families of compounds into others and make materials, medicines and fuels."
  figura: "apertura-en.svg"
  figura_alt: "Map of reactions between organic families: an alkyne gives an alkene and an alkene an alkane by adding hydrogen; an alkane gives a haloalkane with a halogen and light; alkene and haloalkane interconvert by addition of HX and elimination with KOH in ethanol; alkene and alcohol, by addition of water and dehydration; an alcohol is oxidised to an aldehyde or ketone and to a carboxylic acid, and acid and alcohol form an ester."
  cita:
    texto: "Chemistry creates its object. This creative faculty, like that of art itself, sets it essentially apart from the natural and historical sciences."
    autor: "Marcellin Berthelot"
    obra: "*La synthèse chimique*, 1876 (own translation)"
  pau:
    n: 35
    de: 42
    texto: "Andalusian PAU papers since 2020 ask you to complete or write organic reactions: addition, elimination, substitution, esterification or combustion."
---

{{< katex >}}

## 10.1 Types of organic reaction

{{< margen nota "No mechanisms" >}}The PAU does not ask for mechanisms (how bonds break and form step by step): you need to know which products form and what type of reaction it is.{{< /margen >}}

Organic reactions take place at the **functional groups**: the rest of the chain usually stays the same. That is why compounds of the same family react in the same way, and a few types of reaction are enough:

| Type | What happens |
| :--- | :--- |
| Combustion | the compound burns in \(\ce{O2}\) giving \(\ce{CO2}\) and \(\ce{H2O}\)<br><small>\(\ce{CH4 + 2 O2 -> CO2 + 2 H2O}\)</small> |
| Substitution | one atom or group is swapped for another<br><small>\(\ce{CH4 + Cl2 -> CH3Cl + HCl}\)</small> |
| Addition | a \(\pi\) bond breaks and atoms join both carbons<br><small>\(\ce{CH2=CH2 + H2 -> CH3CH3}\)</small> |
| Elimination | atoms are removed from two neighbouring carbons and a double bond forms<br><small>\(\ce{CH3CH2OH -> CH2=CH2 + H2O}\)</small> |
| Condensation | two molecules join and a small one (water) is released<br><small>acid + alcohol → ester + water</small> |
| Redox | the oxidation number of carbon changes<br><small>alcohol → aldehyde → acid</small> |

{{< margen error >}}Confusing addition and substitution. Addition gives *a single* product; substitution, two (the organic one and another such as \(\ce{HCl}\) or <span class="nw">\(\ce{H2O}\)).</span>{{< /margen >}}

Addition and elimination are opposites: adding water to an alkene gives an alcohol, and removing water from an alcohol gives an alkene. The map on the opening page sums up how to go from one family to another.

## 10.2 Combustion

{{< margen pau >}}Combustion: P4 d), P17 a), P18 a), P20 c), P25 and P26 c).{{< /margen >}}

All organic compounds burn. In **complete combustion**, with enough oxygen, carbon becomes \(\ce{CO2}\) and hydrogen <span class="nw">\(\ce{H2O}\).</span> If oxygen is short, combustion is incomplete and <span class="nw">\(\ce{CO}\),</span> which is very toxic, and carbon (soot) also form.

{{< margen >}}Combustion is a redox reaction: carbon is oxidised (in methane it goes from −4 to +4) and oxygen is reduced.{{< /margen >}}

It is balanced in this order: carbon first, then hydrogen and finally oxygen. If \(\ce{O2}\) comes out with a fractional coefficient, everything is multiplied by 2.

{{< resuelto "10.1" "Balancing combustions" >}}
Write and balance the combustion of ethanol and of benzene.
<!-- resolucion -->
Ethanol: 2 C give 2 <span class="nw">\(\ce{CO2}\);</span> 6 H give 3 <span class="nw">\(\ce{H2O}\).</span> On the right there are 7 O; ethanol supplies 1, so 6 O are needed, 3 <span class="nw">\(\ce{O2}\):</span>

\[
\ce{CH3CH2OH + 3 O2 -> 2 CO2 + 3 H2O}
\]

Benzene: <span class="nw">\(\ce{C6H6 + 15/2 O2 -> 6 CO2 + 3 H2O}\);</span> multiplying by 2:

\[
\ce{2 C6H6 + 15 O2 -> 12 CO2 + 6 H2O}
\]
{{< /resuelto >}}

{{< margen error >}}Forgetting the oxygen the molecule already has (one, in ethanol) when counting O atoms.{{< /margen >}}

## 10.3 Substitution reactions

{{< margen pau >}}Substitution: P13 a), P14 b), P15 b), P17 c), P18 c) and P19.{{< /margen >}}

**Halogenation of alkanes.** Alkanes are not very reactive, but with ultraviolet light or heat they react with chlorine or bromine: a hydrogen is replaced by a halogen.

\[
\ce{CH3CH3 + Cl2 ->[\text{light}] CH3CH2Cl + HCl}
\]

{{< margen >}}In the PAU it is enough to write one of the products and say that a mixture forms.{{< /margen >}}

If there are different hydrogens, a mixture forms: propane gives 1-chloropropane and 2-chloropropane.

**Aromatic substitution.** The benzene ring is very stable: it does not undergo addition but substitution, in which an H is swapped for another group and the ring is kept.

- **Halogenation**, with a catalyst <span class="nw">(\(\ce{FeCl3}\),</span> \(\ce{FeBr3}\) or <span class="nw">\(\ce{AlCl3}\)):</span> <span class="nw">\(\ce{C6H6 + Cl2 ->[FeCl3] C6H5Cl + HCl}\)</span> (chlorobenzene).
- **Nitration**, with concentrated nitric and sulfuric acids: <span class="nw">\(\ce{C6H6 + HNO3 ->[H2SO4] C6H5NO2 + H2O}\)</span> (nitrobenzene).

**Substitution in alcohols and haloalkanes.** An alcohol reacts with a hydrogen halide to give a haloalkane: <span class="nw">\(\ce{CH3CH2OH + HBr -> CH3CH2Br + H2O}\).</span> The other way round, a haloalkane with a base **in aqueous solution** gives an alcohol:

\[
\ce{CH3CH2Br + KOH ->[\text{water}] CH3CH2OH + KBr}
\]

## 10.4 Addition reactions

{{< margen pau >}}Addition: P1 to P12, P13 c), P14 a), P15 a), P16 c), P24 b) and P26 a).{{< /margen >}}

These are the typical reactions of **alkenes and alkynes**: the \(\pi\) bond breaks and an atom or group joins each of the two carbons.

| Reagent | Product and example |
| :--- | :--- |
| \(\ce{H2}\) (Ni, Pt or Pd) | alkane<br><small>\(\ce{CH3CH=CH2 + H2 -> CH3CH2CH3}\)</small> |
| \(\ce{X2}\) <span class="nw">(\(\ce{Cl2}\),</span> <span class="nw">\(\ce{Br2}\))</span> | vicinal dihalide<br><small>\(\ce{CH3CH=CH2 + Br2 -> CH3CHBrCH2Br}\)</small> |
| \(\ce{HX}\) <span class="nw">(\(\ce{HCl}\),</span> <span class="nw">\(\ce{HBr}\))</span> | haloalkane<br><small>\(\ce{CH3CH=CH2 + HBr -> CH3CHBrCH3}\)</small> |
| \(\ce{H2O}\) (acidic) | alcohol<br><small>\(\ce{CH3CH=CH2 + H2O ->[H+] CH3CH(OH)CH3}\)</small> |

### Markovnikov's rule

{{< margen error >}}Applying the rule the wrong way round and giving 1-bromopropane as the main product of propene with HBr.{{< /margen >}}

When \(\ce{HX}\) or \(\ce{H2O}\) adds to an unsymmetrical alkene, two products can form. One forms mainly, according to Markovnikov's rule:

{{< clave "Markovnikov's rule" >}}
When \(\ce{HX}\) or \(\ce{H2O}\) adds to a double bond, **the hydrogen joins the carbon that already had more hydrogens** and the halogen or <span class="nw">\(\ce{-OH}\),</span> the one that had fewer.
{{< /clave >}}

So propene with \(\ce{HBr}\) gives 2-bromopropane and with water, propan-2-ol. If the alkene is symmetrical (but-2-ene), both carbons are equivalent and there is only one product.

{{< margen >}}Link with topic 9: adding HBr to but-1-ene gives 2-bromobutane, which has a chiral carbon; adding it to propene gives 2-bromopropane, which does not.{{< /margen >}}

{{< resuelto "10.2" "Additions to but-1-ene" >}}
Write the main product of the reaction of but-1-ene with: *a)* <span class="nw">\(\ce{H2}\);</span> *b)* <span class="nw">\(\ce{Cl2}\);</span> *c)* <span class="nw">\(\ce{HCl}\);</span> *d)* \(\ce{H2O}\) in acidic solution.
<!-- resolucion -->
*a)* Butane and *b)* 1,2-dichlorobutane:

\[
\begin{aligned}
&\ce{CH2=CHCH2CH3 + H2 -> CH3CH2CH2CH3}\\
&\ce{CH2=CHCH2CH3 + Cl2 -> CH2ClCHClCH2CH3}
\end{aligned}
\]

*c)* The H goes to C1 <span class="nw">(\(\ce{CH2=}\),</span> with two H): <span class="nw">\(\ce{CH3CHClCH2CH3}\),</span> 2-chlorobutane.

*d)* <span class="nw">\(\ce{CH3CH(OH)CH2CH3}\),</span> butan-2-ol.
{{< /resuelto >}}

### Addition to alkynes

Alkynes have two <span class="nw">\(\pi\)</span> bonds, so they can add **one or two moles** of reagent. With one mole an alkene forms; with two, a saturated compound: ethyne with one mole of \(\ce{H2}\) gives ethene and with two, ethane. Markovnikov's rule also applies:

\[
\begin{aligned}
\text{1 mol of HCl:}\quad & \ce{CH#CCH2CH3 + HCl -> CH2=CClCH2CH3}\\
\text{2 mol of HCl:}\quad & \ce{CH#CCH2CH3 + 2 HCl -> CH3CCl2CH2CH3}
\end{aligned}
\]

## 10.5 Elimination reactions

{{< margen pau >}}Elimination: P13 b), P15 c), P16 b), P17 b), P18 b), P20 b), P21, P23, P24 a) and P28.{{< /margen >}}

In an elimination, atoms are removed from two neighbouring carbons and a double bond forms between them. It is the opposite of addition.

**Dehydration of alcohols.** When an alcohol is heated with concentrated sulfuric acid, it loses a water molecule and gives an alkene:

\[
\ce{CH3CH2OH ->[\ce{H2SO4}\text{, heat}] CH2=CH2 + H2O}
\]

**Dehydrohalogenation.** A haloalkane heated with a strong base **dissolved in ethanol** loses \(\ce{HX}\) and gives an alkene:

\[
\ce{CH3CHBrCH3 + KOH ->[\text{ethanol}] CH2=CHCH3 + KBr + H2O}
\]

{{< margen error >}}Forgetting that the solvent changes the product. With \(\ce{KOH}\) in water, substitution (alcohol); with \(\ce{KOH}\) in ethanol and heat, elimination (alkene).{{< /margen >}}

{{< clave "Saytzeff's rule" >}}
If the double bond can form towards either side, the main product is the **more substituted alkene**: the hydrogen is removed from the neighbouring carbon that has fewer hydrogens.
{{< /clave >}}

{{< resuelto "10.3" "Dehydration of butan-2-ol" >}}
Which products are obtained when butan-2-ol is dehydrated? Which is the main one?
<!-- resolucion -->
The \(\ce{-OH}\) is on C2. The H can be removed from C1 (but-1-ene) or from C3 (but-2-ene). By Saytzeff's rule, the main product is **but-2-ene**, the more substituted one:

\[
\ce{CH3CH(OH)CH2CH3 ->[\ce{H2SO4}\text{, heat}] CH3CH=CHCH3 + H2O}
\]
{{< /resuelto >}}

{{< margen >}}But-2-ene has geometric isomerism: in fact a mixture of cis- and trans-but-2-ene is obtained.{{< /margen >}}

## 10.6 Condensation reactions

{{< margen pau >}}Esterification: P14 c), P16 a), P22 and P24 c).{{< /margen >}}

In a condensation two molecules join and a smaller one, usually water, is released.

**Esterification.** A carboxylic acid and an alcohol, heated with an acid catalyst, give an ester and water. It is an **equilibrium** (topic 6):

\[
\ce{CH3COOH + CH3CH2OH <=> CH3COOCH2CH3 + H2O}
\]

{{< margen >}}The reverse reaction, hydrolysis of the ester, is called **saponification** in basic solution: oils and fats, which are esters, give soaps with caustic soda.{{< /margen >}}

The \(\ce{-OH}\) of the acid and the H of the alcohol form the water; the rest joins through the ester group <span class="nw">\(\ce{-COO-}\).</span>

**Forming amides.** A carboxylic acid and an amine give an amide and water:

\[
\ce{CH3COOH + CH3NH2 -> CH3CONHCH3 + H2O}
\]

It is the bond that links amino acids in proteins (the **peptide bond**) and the one that makes nylon.

{{< resuelto "10.4" "Esters" >}}
*a)* Write the reaction of ethanoic acid with propan-1-ol. *b)* Which acid and which alcohol form ethyl methanoate?
<!-- resolucion -->
*a)* Propyl ethanoate forms:

\[
\ce{CH3COOH + CH3CH2CH2OH <=> CH3COOCH2CH2CH3 + H2O}
\]

*b)* "Methanoate" comes from methanoic acid and "ethyl", from ethanol:

\[
\ce{HCOOH + CH3CH2OH <=> HCOOCH2CH3 + H2O}
\]
{{< /resuelto >}}

## 10.7 Redox reactions

{{< margen pau >}}Oxidation of alcohols: P27.{{< /margen >}}

In organic chemistry, **oxidising** a compound usually means adding oxygen or removing hydrogen; **reducing** it, the opposite. The usual oxidising agents are \(\ce{KMnO4}\) or \(\ce{K2Cr2O7}\) in acidic solution (topic 8).

{{< clave "Oxidation of alcohols" >}}
**Primary** alcohol → aldehyde → carboxylic acid.

**Secondary** alcohol → ketone.

**Tertiary** alcohol: not oxidised (its carbon has no H).
{{< /clave >}}

{{< margen >}}The oxidation of ethanol to ethanoic acid is what turns wine into vinegar.{{< /margen >}}

\[
\begin{aligned}
\text{primary:}\quad & \ce{CH3CH2OH ->[\text{oxidation}] CH3CHO ->[\text{oxidation}] CH3COOH}\\
\text{secondary:}\quad & \ce{CH3CH(OH)CH3 ->[\text{oxidation}] CH3COCH3}
\end{aligned}
\]

**Reduction** is the reverse process: with \(\ce{H2}\) and a catalyst, an aldehyde gives a primary alcohol and a ketone, a secondary alcohol. Combustion is also a redox reaction.

{{< margen nota "Example 10.5" >}}To get propanal, the primary alcohol propan-1-ol, <span class="nw">\(\ce{CH3CH2CH2OH}\),</span> is oxidised with a mild oxidising agent so that it does not go on to propanoic acid; for propanone, the secondary alcohol propan-2-ol. Methylpropan-2-ol is tertiary: it is not oxidised.{{< /margen >}}

## 10.8 Polymers

A **polymer** is a macromolecule made by joining many small molecules, the **monomers**. The number of monomers joined is the **degree of polymerisation**, <span class="nw">\(n\);</span> the molar mass of the polymer is roughly \(n\) times that of the monomer.

{{< margen nota "Natural and synthetic" >}}Cellulose and starch (from glucose), proteins (from amino acids), DNA (from nucleotides) and natural rubber are natural polymers.{{< /margen >}}

Polymers can be **natural** or **synthetic**. Synthetic ones, plastics, are made mainly from petroleum and are obtained by two types of reaction.

### Addition polymerisation

The monomers have a **double bond**. When it opens, each monomer joins its neighbours and the chain grows without losing any atom:

{{< figura src="polietileno-en.svg" alt="Three ethene molecules, CH2=CH2, join by addition into a long chain of CH2 groups, polyethene, written as [–CH2–CH2–] repeated n times." ancho="460" pie="Polymerisation of ethene. The repeating unit has the same atoms as the monomer, but without the double bond." >}}

| Polymer | Monomer and repeating unit |
| :--- | :--- |
| Polyethene (PE)<br><small>bags, packaging, film</small> | ethene, \(\ce{CH2=CH2}\)<br><small>\(\ce{-CH2-CH2-}\)</small> |
| Polypropene (PP)<br><small>bottle caps, packaging, fibres</small> | propene, \(\ce{CH2=CHCH3}\)<br><small>\(\ce{-CH2-CH(CH3)-}\)</small> |
| Polyvinyl chloride (PVC)<br><small>pipes, windows, cables</small> | chloroethene, \(\ce{CH2=CHCl}\)<br><small>\(\ce{-CH2-CHCl-}\)</small> |
| Polystyrene (PS)<br><small>cups, packaging</small> | phenylethene, \(\ce{CH2=CHC6H5}\)<br><small>\(\ce{-CH2-CH(C6H5)-}\)</small> |
| Teflon (PTFE)<br><small>non-stick pans</small> | tetrafluoroethene, \(\ce{CF2=CF2}\)<br><small>\(\ce{-CF2-CF2-}\)</small> |

### Condensation polymerisation

{{< margen nota "Nylon" >}}It was the first fully synthetic fibre. It was presented in 1938 and its first uses were toothbrushes and stockings.{{< /margen >}}

Each monomer has **two functional groups** and, when they join, a small molecule is released, almost always water. They are esterifications or amide formations repeated thousands of times:

- **Polyesters**: a diacid and a diol. The best known is **PET** (water bottles and many textile fibres), from terephthalic acid and ethane-1,2-diol.
- **Polyamides**: a diacid and a diamine. **Nylon 6,6** is obtained from hexanedioic acid and hexane-1,6-diamine:

\[
\begin{aligned}
&n\,\ce{HOOC(CH2)4COOH} + n\,\ce{H2N(CH2)6NH2} \longrightarrow\\
&\quad \Big[\ce{-CO(CH2)4CO-NH(CH2)6NH-}\Big]_n + 2n\,\ce{H2O}
\end{aligned}
\]

### Properties and environmental problems

{{< margen >}}Recycling codes: 1 PET, 2 HDPE (high-density polyethene), 3 PVC, 4 LDPE (low-density), 5 PP, 6 PS, 7 others.{{< /margen >}}

Depending on how they behave when heated, plastics are:

- **Thermoplastics**: they soften when heated and can be moulded again. They are the majority (PE, PP, PVC, PS, PET) and are easily recycled.
- **Thermosets**: when heated they do not melt but decompose (Bakelite, epoxy resins).
- **Elastomers**: they deform and recover their shape (rubber, neoprene).

{{< margen error >}}Thinking that all plastics can be recycled in the same way. Thermosets cannot be melted and moulded again.{{< /margen >}}

Plastics are cheap, light and durable, but that very durability is their problem: most **are not biodegradable**, they build up in landfills and in the sea and break down into **microplastics**, which enter food chains. The solutions are to reduce their use, reuse them, recycle them (mechanically or chemically) or recover their energy, and to develop **bioplastics** such as polylactic acid (PLA), made from renewable resources.

**Other compounds of interest.** Many medicines are organic compounds with several functional groups made with the reactions in this topic. For example, acetylsalicylic acid (aspirin) is an ester made from the \(\ce{-OH}\) group of salicylic acid.

## How the PAU asks it {.pau}

Six of the 28 Andalusian PAU questions on organic reactions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Question 4A b)" >}}
Complete the reaction and state its type: <span class="nw">\(\ce{CH3CH2CH=CH2 + HBr ->}\)</span>
<!-- solucion -->
Addition. By Markovnikov's rule, the H goes to C1, which has two H:

\[
\ce{CH3CH2CH=CH2 + HBr -> CH3CH2CHBrCH3}
\]

2-Bromobutane forms.
{{< /pau >}}

{{< pau n="6" ref="July 2024 · Main exam" apartado="Question B6" >}}
Write the following reactions: *a)* \(\ce{CH3CH=CH2}\) with \(\ce{Cl2}\) *b)* \(\ce{CH#CH}\) with 1 mol of \(\ce{HBr}\) *c)* \(\ce{CH3CH=CHCH3}\) with <span class="nw">\(\ce{H2}\).</span>
<!-- solucion -->
*a)* 1,2-Dichloropropane; *b)* bromoethene; *c)* butane:

\[
\begin{aligned}
\textit{a)}\ \ & \ce{CH3CH=CH2 + Cl2 -> CH3CHClCH2Cl}\\
\textit{b)}\ \ & \ce{CH#CH + HBr -> CH2=CHBr}\\
\textit{c)}\ \ & \ce{CH3CH=CHCH3 + H2 -> CH3CH2CH2CH3}
\end{aligned}
\]
{{< /pau >}}

{{< pau n="9" ref="September 2020 · Main exam" apartado="Question B6" >}}
For the compound <span class="nw">\(\ce{CH3CH=CHCH3}\),</span> explain, using the corresponding reactions, whether the following statements are true or false: *a)* The compound reacts with \(\ce{H2O}\) in acidic solution to give two geometric isomers. *b)* The compound reacts with \(\ce{HBr}\) to give a compound that shows optical isomerism. *c)* The compound reacts with \(\ce{H2}\) to give an alkyne.
<!-- solucion -->
*a)* False: it gives a single compound, butan-2-ol, with no double bond and no geometric isomerism:

\[
\ce{CH3CH=CHCH3 + H2O ->[H+] CH3CH(OH)CH2CH3}
\]

*b)* True: it gives 2-bromobutane, <span class="nw">\(\ce{CH3}\mathrm{C}^{*}\ce{HBrCH2CH3}\),</span> with a chiral carbon. *c)* False: adding \(\ce{H2}\) gives butane, an alkane.
{{< /pau >}}

{{< pau n="16" ref="June 2024 · Reserve" apartado="Question B4" >}}
Give the products of each of the following reactions, stating the type of reaction: *a)* <span class="nw">\(\ce{CH3CH2COOH + CH3OH ->[H+]}\)</span> *b)* <span class="nw">\(\ce{CH3CH2CHClCH3 ->[\ce{KOH}\text{/ethanol}]}\)</span> *c)* <span class="nw">\(\ce{CH3CH=CH2 + H2O ->[H+]}\)</span>
<!-- solucion -->
*a)* <span class="nw">\(\ce{CH3CH2COOCH3 + H2O}\),</span> methyl propanoate: condensation (esterification). *b)* <span class="nw">\(\ce{CH3CH=CHCH3 + KCl + H2O}\),</span> but-2-ene (Saytzeff): elimination. *c)* <span class="nw">\(\ce{CH3CH(OH)CH3}\),</span> propan-2-ol (Markovnikov): addition.
{{< /pau >}}

{{< pau n="17" ref="June 2022 · Reserve" apartado="Question B6" >}}
Complete the following reactions and state their type: *a)* <span class="nw">\(\ce{CH3-CH2-CH2-CH3 + O2 ->}\)</span> *b)* <span class="nw">\(\ce{CH3-CH2OH + H2SO4 ->[\text{heat}]}\)</span> *c)* \(\ce{C6H6}\) (benzene) + <span class="nw">\(\ce{HNO3 ->[H2SO4]}\)</span>
<!-- solucion -->
*a)* Combustion: <span class="nw">\(\ce{2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O}\).</span> *b)* Elimination (dehydration): <span class="nw">\(\ce{CH3CH2OH -> CH2=CH2 + H2O}\).</span> *c)* Substitution (nitration): <span class="nw">\(\ce{C6H6 + HNO3 -> C6H5NO2 + H2O}\).</span>
{{< /pau >}}

{{< pau n="23" ref="July 2025 · Main exam" apartado="Question 4B b)" >}}
Given the compounds (1) \(\ce{CH3CH(OH)CH2CH2CH3}\) and (2) <span class="nw">\(\ce{CH3CH2CH2CH2CH2OH}\).</span> […] *b)* Identify which compound is dehydrated by \(\ce{H2SO4}\) and heat to form a product with geometric isomerism. Draw the geometric isomers.
<!-- solucion -->
Compound (1): by Saytzeff's rule it gives pent-2-ene, <span class="nw">\(\ce{CH3CH=CHCH2CH3}\),</span> in which each carbon of the double bond has two different substituents. In cis-pent-2-ene the \(\ce{CH3}\) and the \(\ce{CH2CH3}\) are on the same side of the double bond; in trans, on opposite sides. Compound (2) can only give pent-1-ene, with a terminal double bond.
{{< /pau >}}

All 28 PAU questions, 18 more exercises and the solutions to all of them are in the topic PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Combustion**

Compound + \(\ce{O2}\) → \(\ce{CO2}\) + <span class="nw">\(\ce{H2O}\).</span> Balance C, then H, then O.

**Substitution**

Alkane + \(\ce{X2}\) (light) → haloalkane + HX. Benzene: halogenation \(\ce{(FeCl3)}\) and nitration <span class="nw">\(\ce{(HNO3/H2SO4)}\).</span> R–X + KOH in water → alcohol.

**Addition**

Alkenes and alkynes: \(\ce{H2}\) → alkane; \(\ce{X2}\) → dihalide; HX → haloalkane; \(\ce{H2O}\) <span class="nw">(\(\ce{H+}\))</span> → alcohol.

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Markovnikov</p><p>The H joins the carbon that already had more H.</p></div>
<!-- columna -->
**Elimination**

Alcohol + <span class="nw">\(\ce{H2SO4}\),</span> heat → alkene + <span class="nw">\(\ce{H2O}\).</span> R–X + KOH in ethanol → alkene. Saytzeff: the more substituted alkene.

**Condensation**

Acid + alcohol ⇌ ester + water. Acid + amine → amide + water.

**Redox**

Primary alcohol → aldehyde → acid. Secondary → ketone. Tertiary: not oxidised.

**Polymers**

Addition: monomers with a double bond (PE, PP, PVC, PS, Teflon). Condensation: two functional groups, water released (PET, nylon).

**Ideas that often come up**

- Addition gives a single product.
- KOH in water: substitution; in ethanol: elimination.
- Benzene undergoes substitution, not addition.
{{< /resumen >}}
