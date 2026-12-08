---
title: "Topic 7: Acids and bases"
description: "Topic 7 of Chemistry in the 2nd year of Bachillerato: Brønsted-Lowry theory, conjugate pairs, ionic product of water, pH, strong and weak acids and bases, Ka and Kb, degree of dissociation, salt hydrolysis, buffer solutions, neutralisation, titrations and how it comes up in the PAU in Andalusia."
summary: "Acids that donate protons and bases that accept them: pH, acidity constants, hydrolysis, buffers and titrations, with PAU exam problems."
date: 2026-12-01
weight: 70
tema: 7
materia: ["quimica"]
pdf: "apuntes-acido-base.pdf"
paginas: 16
tags: ["acids and bases", "Brønsted-Lowry", "pH", "hydrolysis", "titrations"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block B"
  pregunta: "How can you tell how much acid there is in a vinegar without seeing the molecules?"
  texto: "By adding to it, drop by drop, a base of known concentration until it neutralises it. An indicator changes colour at exactly that moment. Behind it lies a single idea: acids donate protons and bases accept them, and the concentration of those protons is measured with pH."
  figura: "apertura-en.svg"
  figura_alt: "Titration curve of a strong acid with NaOH: the pH rises slowly from 1, jumps almost vertically at the equivalence point, at pH 7, and then levels off above 12. A band between pH 8 and 10 marks the colour change of phenolphthalein."
  cita:
    texto: "I propose that the exponent of the hydrogen-ion concentration, with its sign changed, be called the hydrogen-ion exponent and be written pH."
    autor: "Søren Sørensen"
    obra: "1909 (own translation)"
  pau:
    n: 42
    de: 42
    texto: "Andalusian PAU papers since 2020 have an acid-base question or problem: nearly always the pH of a weak acid or base, a dilution or a neutralisation."
---

{{< katex >}}

## 7.1 The Brønsted-Lowry theory

{{< margen nota "Arrhenius, 1884" >}}He defined acids as substances that release \(\ce{H+}\) in water and bases as those that release <span class="nw">\(\ce{OH-}\).</span> It did not explain why ammonia, which has no <span class="nw">\(\ce{OH-}\),</span> is a base.{{< /margen >}}

Acids (sour taste, attack metals, turn litmus red) and bases or alkalis (bitter taste, soapy feel, turn litmus blue) have been known since antiquity, as has the fact that they neutralise each other. In 1923 Brønsted and Lowry, independently, proposed a definition based on proton transfer:

{{< clave "Brønsted-Lowry acids and bases" >}}
An **acid** is a species that can **donate a proton** <span class="nw">(\(\ce{H+}\)).</span> A **base** is a species that can **accept a proton**. An acid-base reaction is a proton transfer.
{{< /clave >}}

{{< margen >}}\(\ce{H+}\) does not exist free in water: it joins a water molecule and forms the oxonium ion, <span class="nw">\(\ce{H3O+}\).</span>{{< /margen >}}

When hydrogen chloride dissolves in water, it donates a proton to the water; water acts as a base:

\[
\ce{HCl + H2O -> Cl- + H3O+}
\]

Ammonia is a base because it accepts a proton from water; water acts as an acid:

\[
\ce{NH3 + H2O <=> NH4+ + OH-}
\]

### Conjugate pairs

{{< margen pau >}}Conjugate pairs: P1, P2 b), P3 b) and P7 a).{{< /margen >}}

When an acid donates a proton it becomes a base, its **conjugate base**; when a base accepts a proton it becomes its **conjugate acid**. Every acid-base reaction has two **conjugate pairs**:

\[
\underbrace{\ce{NH3}}_{\text{base 1}} + \underbrace{\ce{H2O}}_{\text{acid 2}} \ce{<=>} \underbrace{\ce{NH4+}}_{\text{acid 1}} + \underbrace{\ce{OH-}}_{\text{base 2}}
\]

The pairs are \(\ce{NH4+}/\ce{NH3}\) and <span class="nw">\(\ce{H2O}/\ce{OH-}\):</span> each acid and its conjugate base differ by just one proton.

{{< margen error >}}Saying that \(\ce{H3O+}\) and \(\ce{OH-}\) form a conjugate pair. They differ by two protons: the pairs are \(\ce{H3O+}/\ce{H2O}\) and <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span>{{< /margen >}}

**Amphoteric species.** Some species can act as an acid or as a base, depending on what they react with: they are **amphoteric** (or amphiprotic). Water is the most important one; so are anions that still have an acidic hydrogen, such as <span class="nw">\(\ce{HCO3-}\),</span> \(\ce{HSO4-}\) or <span class="nw">\(\ce{HPO4^{2-}}\).</span>

{{< resuelto "7.1" "The hydrogen carbonate ion" >}}
Write the reactions that show that \(\ce{HCO3-}\) is amphoteric and identify the conjugate pairs.
<!-- resolucion -->
As an acid, it donates a proton to water: <span class="nw">\(\ce{HCO3- + H2O <=> CO3^{2-} + H3O+}\);</span> pairs \(\ce{HCO3-}/\ce{CO3^{2-}}\) and <span class="nw">\(\ce{H3O+}/\ce{H2O}\).</span>

As a base, it accepts a proton from water: <span class="nw">\(\ce{HCO3- + H2O <=> H2CO3 + OH-}\);</span> pairs \(\ce{H2CO3}/\ce{HCO3-}\) and <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span>
{{< /resuelto >}}

## 7.2 Water and pH

### The ionic product of water

Pure water conducts electricity slightly because a tiny fraction of its molecules transfer protons to each other (**self-ionisation**):

\[
\ce{2 H2O(l) <=> H3O^+(aq) + OH^-(aq)} \qquad K_w = [\ce{H3O+}][\ce{OH-}]
\]

{{< margen nota "K<sub>w</sub> and temperature" >}}Self-ionisation is endothermic: \(K_w\) increases with temperature. At 60 °C it is \(9.6\cdot 10^{-14}\) and neutral water has pH 6.5.{{< /margen >}}

\(K_w\) is the **ionic product of water**: at 25 °C it is <span class="nw">\(1.0\cdot 10^{-14}\).</span> It holds in any aqueous solution. In pure water, <span class="nw">\([\ce{H3O+}] = [\ce{OH-}] = 1.0\cdot 10^{-7}\ \mathrm{M}\).</span>

### pH

{{< margen nota "Sørensen, 1909" >}}The Danish chemist introduced it while working on beer quality control at the Carlsberg laboratory.{{< /margen >}}

Since \(\ce{H3O+}\) concentrations range over many orders of magnitude, a logarithmic scale is used:

{{< formula >}}\begin{gathered}\text{pH} = -\log[\ce{H3O+}] \qquad \text{pOH} = -\log[\ce{OH-}]\\ \text{pH} + \text{pOH} = 14\end{gathered}{{< /formula >}}

- **Neutral** solution: <span class="nw">\([\ce{H3O+}] = [\ce{OH-}]\),</span> pH = 7 (at 25 °C).
- **Acidic** solution: <span class="nw">\([\ce{H3O+}] > [\ce{OH-}]\),</span> pH < 7.
- **Basic** solution: <span class="nw">\([\ce{H3O+}] < [\ce{OH-}]\),</span> pH > 7.

{{< figura src="escalaph-en.svg" alt="pH scale from 0 to 14, shading from orange (acidic) to violet (basic), with everyday substances: gastric juice around 1.5, lemon 2.3, vinegar 2.9, coffee 5, pure water 7, blood 7.4, baking soda 8.3, ammonia cleaner 11.5 and bleach 12.8." ancho="520" pie="pH scale of some everyday substances. Each pH unit means a factor of 10 in the \(\ce{H3O+}\) concentration." clase="ancha" >}}

{{< margen error >}}Thinking that a basic solution contains no <span class="nw">\(\ce{H3O+}\).</span> There are always \(\ce{H3O+}\) and <span class="nw">\(\ce{OH-}\):</span> their product is <span class="nw">\(K_w\).</span>{{< /margen >}}

**pH in living things.** Blood pH is kept between 7.35 and 7.45; outside that range, enzymes stop working properly. Gastric juice has a pH of 1 to 2, which is needed to digest proteins.

{{< margen nota "Example 7.2" >}}In a fruit juice, <span class="nw">\([\ce{H3O+}] = 2.5\cdot 10^{-3}\ \mathrm{M}\):</span> pH = <span class="nw">\(-\log(2.5\cdot 10^{-3}) = 2.60\);</span> pOH = <span class="nw">\(14 - 2.60 = 11.40\);</span> <span class="nw">\([\ce{OH-}] = K_w/[\ce{H3O+}] = 4.0\cdot 10^{-12}\ \mathrm{M}\).</span>{{< /margen >}}

## 7.3 The strength of acids and bases

### Strong acids and bases

{{< margen pau >}}Strong acids and bases: P8 a) and c) and P12 to P15.{{< /margen >}}

A **strong** acid donates its proton to water completely: no undissociated molecules remain in the solution. A strong base dissociates completely.

- **Strong acids**: <span class="nw">\(\ce{HCl}\),</span> <span class="nw">\(\ce{HBr}\),</span> <span class="nw">\(\ce{HI}\),</span> <span class="nw">\(\ce{HNO3}\),</span> \(\ce{HClO4}\) and the first ionisation of <span class="nw">\(\ce{H2SO4}\).</span>
- **Strong bases**: the alkali metal hydroxides <span class="nw">(\(\ce{NaOH}\),</span> <span class="nw">\(\ce{KOH}\))</span> and the soluble alkaline earth hydroxides <span class="nw">(\(\ce{Ca(OH)2}\),</span> <span class="nw">\(\ce{Ba(OH)2}\)).</span>

### Weak acids and bases

A **weak** acid only partly donates its proton: an equilibrium is set up. Its strength is measured by the **acidity constant**, <span class="nw">\(K_a\):</span>

{{< formula >}}\ce{HA + H2O <=> A- + H3O+} \qquad K_a = \frac{[\ce{A-}][\ce{H3O+}]}{[\ce{HA}]}{{< /formula >}}

For a weak base the **basicity constant**, <span class="nw">\(K_b\),</span> is defined:

{{< formula >}}\ce{B + H2O <=> BH+ + OH-} \qquad K_b = \frac{[\ce{BH+}][\ce{OH-}]}{[\ce{B}]}{{< /formula >}}

{{< margen >}}As in all equilibria in solution, the concentration of water does not appear in the constant.{{< /margen >}}

The larger <span class="nw">\(K_a\),</span> the stronger the acid. Sometimes <span class="nw">\(\mathrm{p}K_a = -\log K_a\)</span> is used: the smaller the <span class="nw">\(\mathrm{p}K_a\),</span> the stronger the acid.

| Acid | Conjugate base | \(K_a\) (25 °C) |
| :--- | :--- | ---: |
| Hydrogen fluoride, \(\ce{HF}\) | \(\ce{F-}\) | \(6.8\cdot 10^{-4}\) |
| Nitrous acid, \(\ce{HNO2}\) | \(\ce{NO2-}\) | \(4.5\cdot 10^{-4}\) |
| Acetic acid, \(\ce{CH3COOH}\) | \(\ce{CH3COO-}\) | \(1.8\cdot 10^{-5}\) |
| Hypochlorous acid, \(\ce{HClO}\) | \(\ce{ClO-}\) | \(3.2\cdot 10^{-8}\) |
| Hydrocyanic acid, \(\ce{HCN}\) | \(\ce{CN-}\) | \(4.9\cdot 10^{-10}\) |
| Ammonium ion, \(\ce{NH4+}\) | \(\ce{NH3}\) <small><span class="nw">(\(K_b = 1.8\cdot 10^{-5}\))</span></small> | \(5.6\cdot 10^{-10}\) |

### Strength of conjugate pairs

{{< margen pau >}}\(K_a\,K_b = K_w\) and strength of conjugate bases: P3 a) and P5 c).{{< /margen >}}

Multiplying the constants of an acid and its conjugate base gives <span class="nw">\(K_w\):</span>

{{< formula >}}K_a \cdot K_b = K_w{{< /formula >}}

That is why **the stronger an acid, the weaker its conjugate base**. The conjugate base of a strong acid <span class="nw">(\(\ce{Cl-}\),</span> <span class="nw">\(\ce{NO3-}\))</span> is so weak that it does not react with water; that of a weak acid does, and it is a weak base.

### The degree of dissociation

{{< margen pau >}}Degree of dissociation: P5 b), P7 d) and P16 to P24.{{< /margen >}}

The **degree of dissociation**, <span class="nw">\(\alpha\),</span> is the fraction of the acid that has dissociated. If the initial concentration is <span class="nw">\(c\):</span> \([\ce{A-}] = [\ce{H3O+}] = c\alpha\) and <span class="nw">\([\ce{HA}] = c(1-\alpha)\),</span> so

{{< formula >}}K_a = \frac{c\,\alpha^2}{1 - \alpha}{{< /formula >}}

{{< margen >}}It is an application of Le Chatelier's principle: on dilution, the equilibrium shifts towards the side with more dissolved particles.{{< /margen >}}

For a given acid, \(\alpha\) **increases on dilution**: the lower the concentration, the larger the fraction that dissociates (although \([\ce{H3O+}]\) decreases and the pH rises).

## 7.4 Calculating pH

### Strong acids and bases

Since they dissociate completely, \([\ce{H3O+}]\) is the concentration of the acid (or \([\ce{OH-}]\) that of the base), multiplied by the number of \(\ce{H+}\) or \(\ce{OH-}\) each formula releases.

{{< margen error >}}Forgetting that \(\ce{Ca(OH)2}\) and \(\ce{Ba(OH)2}\) release two \(\ce{OH-}\) per formula: <span class="nw">\([\ce{OH-}] = 2c\).</span>{{< /margen >}}

{{< resuelto "7.3" "Strong acid and base" >}}
Calculate the pH of: *a)* a 0.020 M \(\ce{HNO3}\) solution; *b)* the same solution diluted 10 times; *c)* a 0.0050 M \(\ce{Ba(OH)2}\) solution.
<!-- resolucion -->
*a)* <span class="nw">\([\ce{H3O+}] = 0.020\ \mathrm{M}\):</span> pH = 1.70.

*b)* After diluting 10 times, <span class="nw">\([\ce{H3O+}] = 0.0020\ \mathrm{M}\):</span> pH = 2.70. Diluting an acid raises its pH.

*c)* <span class="nw">\(\ce{Ba(OH)2 -> Ba^{2+} + 2 OH-}\):</span> <span class="nw">\([\ce{OH-}] = 2 \cdot 0.0050 = 0.010\ \mathrm{M}\);</span> pOH = 2 and pH = 12.
{{< /resuelto >}}

### Weak acids

{{< margen pau >}}pH of weak acids and bases: P16 to P25.{{< /margen >}}

The equilibrium is set up with the usual table. If the acid is only slightly dissociated (when \(c/K_a\) is large, <span class="nw">\(\alpha < 5\ \%\)),</span> \(x\) can be neglected compared with <span class="nw">\(c\):</span>

{{< formula >}}K_a = \frac{x^2}{c - x} \approx \frac{x^2}{c} \;\Rightarrow\; x = [\ce{H3O+}] \approx \sqrt{K_a\,c}{{< /formula >}}

{{< resuelto "7.4" "pH of acetic acid" >}}
Calculate the pH and the degree of dissociation of a 0.10 M acetic acid solution <span class="nw">(\(K_a = 1.8\cdot 10^{-5}\)).</span>
<!-- resolucion -->
|  | \(\ce{CH3COOH}\) | \(\ce{CH3COO-}\) | \(\ce{H3O+}\) |
| :--- | :---: | :---: | :---: |
| Initial (M) | 0.10 | 0 | 0 |
| Equilibrium (M) | \(0.10 - x\) | \(x\) | \(x\) |

\[
1.8\cdot 10^{-5} = \frac{x^2}{0.10 - x} \approx \frac{x^2}{0.10} \;\Rightarrow\; x = 1.34\cdot 10^{-3}\ \mathrm{M}
\]

pH = 2.87 and <span class="nw">\(\alpha = x/c = 0.0134\)</span> (1.34 %). The approximation is valid.
{{< /resuelto >}}

{{< margen >}}Check the approximation: if \(x\) is less than 5 % of <span class="nw">\(c\),</span> it is valid. If not, solve the quadratic equation.{{< /margen >}}

{{< margen nota "Example 7.5" >}}A 0.10 M \(\ce{HF}\) solution has pH = 2.10: <span class="nw">\([\ce{H3O+}] = [\ce{F-}] = 10^{-2.10} = 7.9\cdot 10^{-3}\ \mathrm{M}\)</span> and <span class="nw">\([\ce{HF}] = 0.092\ \mathrm{M}\).</span> So <span class="nw">\(K_a = (7.9\cdot 10^{-3})^2/0.092 = 6.9\cdot 10^{-4}\).</span>{{< /margen >}}

### Weak bases

They are solved the same way, with <span class="nw">\(K_b\):</span> you get <span class="nw">\([\ce{OH-}]\),</span> from it the pOH and then the pH.

{{< resuelto "7.6" "pH of ammonia" >}}
Calculate the pH of a 0.050 M \(\ce{NH3}\) solution <span class="nw">(\(K_b = 1.8\cdot 10^{-5}\)).</span>
<!-- resolucion -->
<span class="nw">\(\ce{NH3 + H2O <=> NH4+ + OH-}\):</span> <span class="nw">\(K_b = x^2/(0.050 - x)\),</span> so <span class="nw">\(x = [\ce{OH-}] = 9.4\cdot 10^{-4}\ \mathrm{M}\).</span>

pOH = 3.03 and pH = 14 − 3.03 = 10.97.
{{< /resuelto >}}

## 7.5 Salt hydrolysis

{{< margen pau >}}Character of salt solutions: P2 c), P3 c), P7 c), P8 b), P9 c), P10, P11 and P26.{{< /margen >}}

When a salt dissolves in water, it splits into its ions. If one of them is the conjugate of a **weak** acid or base, it reacts with water (**hydrolysis**) and the solution is no longer neutral. The conjugate ions of strong acids and bases <span class="nw">(\(\ce{Na+}\),</span> <span class="nw">\(\ce{K+}\),</span> <span class="nw">\(\ce{Cl-}\),</span> <span class="nw">\(\ce{NO3-}\))</span> do not react with water.

| The salt comes from | Ion that hydrolyses | pH |
| :--- | :--- | :---: |
| strong acid and strong base<br><small><span class="nw">\(\ce{NaCl}\),</span> \(\ce{KNO3}\)</small> | none | 7 |
| strong acid and weak base<br><small>\(\ce{NH4Cl}\)</small> | \(\ce{NH4+ + H2O <=> NH3 + H3O+}\) | < 7 |
| weak acid and strong base<br><small>\(\ce{CH3COONa}\)</small> | \(\ce{CH3COO- + H2O <=> CH3COOH + OH-}\) | > 7 |
| weak acid and strong base<br><small>\(\ce{Na2CO3}\)</small> | \(\ce{CO3^{2-} + H2O <=> HCO3- + OH-}\) | > 7 |
| weak acid and strong base<br><small>\(\ce{NaClO}\)</small> | \(\ce{ClO- + H2O <=> HClO + OH-}\) | > 7 |

{{< margen error >}}Saying that a salt is always neutral because "it comes from a neutralisation". Sodium acetate is basic and ammonium chloride, acidic.{{< /margen >}}

{{< resuelto "7.7" "Character of three solutions" >}}
Explain whether solutions of <span class="nw">\(\ce{KCl}\),</span> \(\ce{NH4NO3}\) and \(\ce{NaCN}\) are acidic, basic or neutral.
<!-- resolucion -->
<span class="nw">\(\ce{KCl}\):</span> \(\ce{K+}\) and \(\ce{Cl-}\) come from a strong base and a strong acid; they do not hydrolyse: **neutral**.

<span class="nw">\(\ce{NH4NO3}\):</span> \(\ce{NO3-}\) does not hydrolyse, but <span class="nw">\(\ce{NH4+}\),</span> the conjugate acid of ammonia, does: <span class="nw">\(\ce{NH4+ + H2O <=> NH3 + H3O+}\):</span> **acidic**.

<span class="nw">\(\ce{NaCN}\):</span> <span class="nw">\(\ce{CN-}\),</span> the conjugate base of \(\ce{HCN}\) (a weak acid), hydrolyses: <span class="nw">\(\ce{CN- + H2O <=> HCN + OH-}\):</span> **basic**.
{{< /resuelto >}}

## 7.6 Buffer solutions

{{< margen pau >}}Common-ion effect on pH: P9 a).{{< /margen >}}

**Common-ion effect.** If sodium acetate is added to an acetic acid solution, the concentration of \(\ce{CH3COO-}\) rises and the equilibrium \(\ce{CH3COOH + H2O <=> CH3COO- + H3O+}\) shifts to the left: \([\ce{H3O+}]\) falls and the pH **rises**.

{{< margen nota "Buffer" >}}Buffer solutions are also called regulating or buffering solutions.{{< /margen >}}

A **buffer solution** contains a weak acid and its conjugate base (for example, acetic acid and sodium acetate) or a weak base and its conjugate acid (ammonia and ammonium chloride) in similar amounts. Its pH hardly changes when small amounts of acid or base are added, or on dilution:

- If an acid is added, the conjugate base neutralises it: <span class="nw">\(\ce{CH3COO- + H3O+ -> CH3COOH + H2O}\).</span>
- If a base is added, the weak acid neutralises it: <span class="nw">\(\ce{CH3COOH + OH- -> CH3COO- + H2O}\).</span>

Blood is buffered mainly by the <span class="nw">\(\ce{H2CO3}/\ce{HCO3-}\)</span> pair, which keeps its pH close to 7.4.

## 7.7 Neutralisation and titrations

### Neutralisation

An acid and a base react to form a salt and water. Between a strong acid and a strong base, the reaction is really <span class="nw">\(\ce{H3O+ + OH- -> 2 H2O}\):</span>

\[
\ce{HCl + NaOH -> NaCl + H2O} \qquad \ce{H2SO4 + 2 NaOH -> Na2SO4 + 2 H2O}
\]

Neutralisation is complete when the moles of \(\ce{H3O+}\) the acid can donate equal the moles of \(\ce{OH-}\) the base supplies:

{{< formula >}}n_{\ce{H+}} = n_{\ce{OH-}} \qquad a \cdot c_a\,V_a = b \cdot c_b\,V_b{{< /formula >}}

where \(a\) and \(b\) are the \(\ce{H+}\) and \(\ce{OH-}\) per formula (2 for \(\ce{H2SO4}\) or <span class="nw">\(\ce{Ba(OH)2}\)).</span>

{{< resuelto "7.8" "Mixture with an excess" >}}
50 mL of 0.10 M \(\ce{HCl}\) are mixed with 30 mL of 0.10 M <span class="nw">\(\ce{NaOH}\).</span> What is the pH of the mixture?
<!-- resolucion -->
Moles of <span class="nw">\(\ce{H3O+}\):</span> <span class="nw">\(0.050 \cdot 0.10 = 5.0\cdot 10^{-3}\);</span> of <span class="nw">\(\ce{OH-}\):</span> <span class="nw">\(0.030 \cdot 0.10 = 3.0\cdot 10^{-3}\).</span> There are \(2.0\cdot 10^{-3}\) mol of \(\ce{H3O+}\) left over in 80 mL:

\[
[\ce{H3O+}] = \frac{2.0\cdot 10^{-3}}{0.080} = 0.025\ \mathrm{M} \qquad \text{pH} = 1.60
\]
{{< /resuelto >}}

{{< margen >}}In mixtures, always work in moles: what is left over, divided by the total volume.{{< /margen >}}

### Acid-base titrations

{{< margen pau >}}Neutralisations: P10 c), P12 b), P13 b) and P15 b).{{< /margen >}}

A **titration** is used to find the concentration of an acid or a base. A known volume of the solution being analysed, measured with a pipette, is put in an Erlenmeyer flask with a few drops of indicator, and the titrant, of known concentration, is added from a burette until the indicator changes colour: this is the **end point**, which should coincide with the **equivalence point**.

{{< figura src="volumetria-en.svg" alt="Titration set-up: a burette held on a stand, with its tap at the bottom, above an Erlenmeyer flask containing the solution being analysed with indicator." ancho="300" pie="Titration set-up. The flask is swirled while the solution from the burette is added, drop by drop near the end." >}}

{{< margen nota "Indicators" >}}Phenolphthalein: colourless → pink between pH 8.2 and 10. Methyl orange: red → yellow between 3.1 and 4.4. Bromothymol blue: yellow → blue between 6.0 and 7.6.{{< /margen >}}

An **indicator** is a weak acid whose acid form and conjugate base have different colours. You choose one that changes colour near the pH of the equivalence point: 7 when titrating a strong acid with a strong base; above 7 when titrating a weak acid with a strong base (because its conjugate base forms), and below 7 when titrating a weak base with a strong acid.

{{< margen nota "Example 7.9" >}}To neutralise 25.0 mL of <span class="nw">\(\ce{HCl}\),</span> 18.4 mL of 0.100 M \(\ce{NaOH}\) are used: <span class="nw">\(n = 0.0184 \cdot 0.100 = 1.84\cdot 10^{-3}\) mol</span> of each, so <span class="nw">\(c = 1.84\cdot 10^{-3}/0.0250 = 0.0736\ \mathrm{M}\).</span>{{< /margen >}}

## 7.8 Acids and bases in everyday life

- **Common acids**: hydrochloric acid (spirits of salt) for unblocking drains and cleaning, acetic acid in vinegar, citric acid in citrus fruit, sulfuric acid in batteries and industry, acetylsalicylic acid in aspirin.
- **Common bases**: ammonia in cleaners, sodium hydroxide (caustic soda) in drain cleaners and soap making, bleach (sodium hypochlorite), sodium hydrogen carbonate and the magnesium and aluminium hydroxides in antacids, which neutralise excess stomach acid.

{{< margen nota "Danger" >}}Never mix bleach with spirits of salt or with ammonia: chlorine or chloramines, which are toxic gases, are given off.{{< /margen >}}

**Acid rain.** Burning coal and diesel releases \(\ce{SO2}\) and nitrogen oxides, which are oxidised in the atmosphere and react with water to form \(\ce{H2SO4}\) and <span class="nw">\(\ce{HNO3}\).</span> Rain, which normally has a pH of 5.6 because of dissolved <span class="nw">\(\ce{CO2}\),</span> can fall to pH 4 or less: it acidifies lakes and soils, damages forests and attacks limestone and marble monuments. \(\ce{CO2}\) dissolved in the sea is also **acidifying the oceans**, which makes it harder for corals and molluscs to build their calcium carbonate shells.

## How the PAU asks it {.pau}

Six of the 26 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="2" ref="July 2024 · Reserve" apartado="Question B4" >}}
Explain: *a)* Which of the following species is amphoteric: <span class="nw">\(\ce{CO3^{2-}}\),</span> <span class="nw">\(\ce{HCO3-}\),</span> <span class="nw">\(\ce{H2CO3}\).</span> *b)* What the conjugate acid of \(\ce{HPO4^{2-}}\) is. *c)* Which 0.5 M solution, of KCl or of <span class="nw">\(\ce{NH4Cl}\),</span> will have the lower pH.
<!-- solucion -->
*a)* <span class="nw">\(\ce{HCO3-}\):</span> it can donate a proton (giving <span class="nw">\(\ce{CO3^{2-}}\))</span> or accept one (giving <span class="nw">\(\ce{H2CO3}\)).</span> \(\ce{CO3^{2-}}\) can only accept one and \(\ce{H2CO3}\) can only donate one. *b)* <span class="nw">\(\ce{H2PO4-}\),</span> which has one more proton. *c)* The \(\ce{NH4Cl}\) one: <span class="nw">\(\ce{NH4+ + H2O <=> NH3 + H3O+}\),</span> acidic; the KCl one is neutral.
{{< /pau >}}

{{< pau n="7" ref="June 2026 · Reserve 1" apartado="Question 2A" >}}
State whether the following statements are true or false, with reasons: *a)* \(\ce{H3O+}/\ce{OH-}\) is a conjugate acid/base pair. *b)* Diluting an aqueous solution of a strong acid with water does not change the pH. *c)* The neutral pH of an aqueous NaCl solution does not change when KCl is added. *d)* The degree of dissociation of a weak acid increases when its concentration in the solution decreases.
<!-- solucion -->
*a)* False: they differ by two protons; the pairs are \(\ce{H3O+}/\ce{H2O}\) and <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span> *b)* False: \([\ce{H3O+}]\) falls and the pH rises. *c)* True: neither \(\ce{K+}\) nor \(\ce{Cl-}\) hydrolyses. *d)* True: on dilution, the equilibrium shifts towards the ions (Le Chatelier).
{{< /pau >}}

{{< pau n="10" ref="June 2024 · Reserve" apartado="Question B5" >}}
Explain, writing the corresponding chemical reactions, whether the pH of the following aqueous solutions is acidic, basic or neutral: *a)* A solution of <span class="nw">\(\ce{NH3}\),</span> whose equilibrium constant is <span class="nw">\(K_b = 1.8\cdot 10^{-5}\).</span> *b)* A solution of NaBrO, given that the equilibrium constant of HBrO is <span class="nw">\(K_a = 2.3\cdot 10^{-9}\).</span> *c)* The solution obtained by mixing 100 mL of 0.2 M HCl and 150 mL of 0.2 M NaOH.
<!-- solucion -->
*a)* Basic: <span class="nw">\(\ce{NH3 + H2O <=> NH4+ + OH-}\).</span> *b)* Basic: \(\ce{BrO-}\) is the conjugate base of a weak acid, <span class="nw">\(\ce{BrO- + H2O <=> HBrO + OH-}\).</span> *c)* There are 0.020 mol of \(\ce{H3O+}\) and 0.030 mol of <span class="nw">\(\ce{OH-}\):</span> 0.010 mol of \(\ce{OH-}\) are left over in 250 mL, <span class="nw">\([\ce{OH-}] = 0.040\ \mathrm{M}\).</span> Basic, pH = 12.6.
{{< /pau >}}

{{< pau n="12" ref="June 2025 · Main exam" apartado="Question 3B" >}}
250 mL of an aqueous \(\ce{HNO3}\) solution are prepared from 2 mL of a commercial solution of density 1.12 g·mL⁻¹ and 20 % purity by mass. *a)* What will the molarity and pH of the prepared solution be? *b)* What volume of 0.02 M NaOH will have to be added to neutralise 100 mL of the prepared solution? Data: relative atomic masses: O = 16; N = 14; H = 1.
<!-- solucion -->
*a)* <span class="nw">\(2 \cdot 1.12 \cdot 0.20 = 0.448\) g</span> of <span class="nw">\(\ce{HNO3}\),</span> which is <span class="nw">\(0.448/63 = 7.11\cdot 10^{-3}\) mol</span> in 0.250 L: 0.0284 M. It is a strong acid: pH = <span class="nw">\(-\log 0.0284 = 1.55\).</span>

*b)* 100 mL contain \(2.84\cdot 10^{-3}\) mol of <span class="nw">\(\ce{H3O+}\):</span> <span class="nw">\(V = 2.84\cdot 10^{-3}/0.02 = 0.142\ \mathrm{L} = 142\ \mathrm{mL}\).</span>
{{< /pau >}}

{{< pau n="16" ref="June 2024 · Main exam" apartado="Question C3" >}}
10 L of a methanoic acid (HCOOH) solution are prepared by dissolving 23 g in water. Given that the pH of the solution is 3, calculate: *a)* The degree of dissociation of the acid. *b)* The value of the dissociation constant. Data: relative atomic masses: C = 12; O = 16; H = 1.
<!-- solucion -->
*a)* <span class="nw">\(c = (23/46)/10 = 0.050\ \mathrm{M}\);</span> <span class="nw">\([\ce{H3O+}] = 10^{-3}\ \mathrm{M} = c\alpha\):</span> <span class="nw">\(\alpha = 10^{-3}/0.050 = 0.020\)</span> (2 %).

*b)* <span class="nw">\(K_a = (10^{-3})^2/(0.050 - 0.001) = 2.0\cdot 10^{-5}\).</span>
{{< /pau >}}

{{< pau n="24" ref="July 2025 · Reserve 2" apartado="Question 3A" >}}
Commercial ammonia of 30 % purity by mass and density 0.897 g·mL⁻¹ is available to prepare 250 mL of a 0.1 M aqueous ammonia <span class="nw">(\(\ce{NH3}\))</span> solution. *a)* Find the volume of commercial ammonia needed to prepare that solution. *b)* Calculate the pH of the prepared solution and the degree of dissociation. Data: <span class="nw">\(K_b(\ce{NH3}) = 1.8\cdot 10^{-5}\);</span> relative atomic masses: N = 14; H = 1.
<!-- solucion -->
*a)* You need <span class="nw">\(0.250 \cdot 0.1 = 0.025\) mol,</span> 0.425 g of <span class="nw">\(\ce{NH3}\).</span> Of commercial solution: <span class="nw">\(0.425/0.30 = 1.42\) g,</span> which take up <span class="nw">\(1.42/0.897 = 1.58\) mL.</span>

*b)* <span class="nw">\(1.8\cdot 10^{-5} = x^2/(0.1 - x)\):</span> <span class="nw">\(x = [\ce{OH-}] = 1.33\cdot 10^{-3}\ \mathrm{M}\).</span> pOH = 2.88 and pH = 11.12; <span class="nw">\(\alpha = 1.33\cdot 10^{-3}/0.1 = 0.013\)</span> (1.3 %).
{{< /pau >}}

All 26 PAU questions, 17 more exercises and the solutions to all of them are in the topic PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Brønsted-Lowry**

Acid: donates <span class="nw">\(\ce{H+}\).</span> Base: accepts it. Conjugate pairs differ by one proton. Amphoteric: <span class="nw">\(\ce{H2O}\),</span> <span class="nw">\(\ce{HCO3-}\),</span> \(\ce{HSO4-}\)…

**Water and pH**

<span class="nw">\(K_w = [\ce{H3O+}][\ce{OH-}] = 10^{-14}\)</span> (25 °C).

pH = \(-\log[\ce{H3O+}]\) · pH + pOH = 14 · neutral, pH 7.

**Strength**

Strong: complete dissociation. Weak: equilibrium, \(K_a\) or <span class="nw">\(K_b\).</span>

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Conjugate pairs</p><p><span class="nw">\(K_a \cdot K_b = K_w\):</span> the stronger the acid, the weaker its conjugate base.</p></div>

**Weak acid**

<span class="nw">\(K_a = \frac{c\,\alpha^2}{1-\alpha}\)</span> · <span class="nw">\([\ce{H3O+}] \approx \sqrt{K_a\,c}\)</span> if <span class="nw">\(\alpha < 5\ \%\).</span> On dilution, \(\alpha\) increases.
<!-- columna -->
**Hydrolysis**

Only the conjugate ions of weak acids or bases hydrolyse. <span class="nw">\(\ce{NH4+}\):</span> acidic · <span class="nw">\(\ce{CH3COO-}\),</span> <span class="nw">\(\ce{CO3^{2-}}\),</span> <span class="nw">\(\ce{CN-}\),</span> <span class="nw">\(\ce{ClO-}\):</span> basic · <span class="nw">\(\ce{NaCl}\):</span> neutral.

**Buffers**

Weak acid + its conjugate base (or the other way round): the pH hardly changes when a little acid or base is added.

**Neutralisation**

<span class="nw">\(a\,c_a V_a = b\,c_b V_b\).</span> In a mixture, what is left over divided by the total volume.

Indicator: one that changes colour near the pH of the equivalence point.

**Ideas that often come up**

- \(\ce{H3O+}\) and \(\ce{OH-}\) are not a conjugate pair.
- Diluting an acid raises the pH.
- A salt need not be neutral.
- A base never gives pH < 7.
{{< /resumen >}}
