---
title: "Topic 1: Atomic structure"
description: "Topic 1 of Chemistry in the 2nd year of Bachillerato: particles of the atom and isotopes, atomic spectra, the Bohr model, the quantum-mechanical model, quantum numbers and orbitals, electron configuration and how it comes up in the PAU in Andalusia."
summary: "From Dalton’s atom to orbitals: spectra, Bohr, quantum numbers and electron configurations, with PAU exam questions."
date: 2026-12-01
weight: 10
tema: 1
materia: ["quimica"]
pdf: "apuntes-estructura-atomica.pdf"
paginas: 18
tags: ["atomic models", "atomic spectra", "quantum numbers", "orbitals", "electron configuration"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block A"
  pregunta: "Why does hot hydrogen glow in only four colours, and not in all the colours of the rainbow?"
  texto: "Those four lines were the first clue that the energy of electrons in an atom cannot take just any value. Quantum mechanics came out of that, and with it the orbitals and electron configurations that explain all of chemistry."
  figura: "apertura-en.svg"
  figura_alt: "Bohr atom with the nucleus and orbits n = 1 to 4; an electron jumps from orbit 3 to orbit 2 and emits a photon of energy h f. On the right, the emission spectrum of hydrogen: four coloured lines, at 410, 434, 486 and 656 nm, on a dark background."
  cita:
    texto: "It was quite the most incredible event that has ever happened to me in my life. It was almost as incredible as if you fired a 15-inch shell at a piece of tissue paper and it came back and hit you."
    autor: "Ernest Rutherford"
    obra: "on the gold foil experiment; lecture, 1936"
  pau:
    n: 40
    de: 42
    texto: "Andalusian PAU papers since 2020 have a question on this topic: the first question (1A or 1B; before, B1)."
---

{{< katex >}}

## 1.1 The atom and its particles

The idea that matter is made of atoms goes back to ancient Greece, but the first scientific model is Dalton’s, from 1803: indivisible atoms, identical for each element. In little more than a century it was found that the atom has parts (electrons, nucleus, protons, neutrons) and that its electrons do not behave like little balls.

{{< figura src="tiempo-en.svg" alt="Timeline from 1803 to 1932: Dalton, indivisible atoms (1803); Thomson, the electron (1897); Planck, energy quanta (1900); Rutherford, the nucleus (1911); Bohr, quantised orbits (1913); De Broglie, matter waves (1924); Schrödinger, orbitals (1926); Heisenberg, uncertainty (1927); Chadwick, the neutron (1932)." clase="ancha" pie="From Dalton to Chadwick: the discoveries that led to today’s model of the atom." >}}

### Thomson’s and Rutherford’s models

{{< margen nota "Why Rutherford’s model failed" >}}According to classical electromagnetism, an orbiting charge radiates energy. The electron would lose energy and fall into the nucleus in a fraction of a second.{{< /margen >}}

In 1897, J. J. Thomson discovered the **electron** and proposed that the atom was a sphere of positive charge with the electrons embedded in it. In 1911, Rutherford fired alpha particles at a gold foil: almost all went through it, but a few bounced back. He concluded that the atom is almost empty and that its positive charge and almost all its mass are concentrated in a tiny **nucleus**, with the electrons orbiting around it.

Rutherford’s model explained the scattering, but it had two problems: it did not explain why the atom is stable or why atoms emit light of only certain frequencies. Bohr’s model (section 1.3) solved them, in part.

### Atomic number, mass number and isotopes

{{< margen pau >}}Particles, isotopes and ions: P1 to P5.{{< /margen >}}

The nucleus contains **protons** (charge <span class="nw">\(+e\))</span> and **neutrons** (no charge), each with a mass of about 1 u. **Electrons** (charge <span class="nw">\(-e\))</span> have a mass about 1840 times smaller.

| Quantity | What it tells you | In \({}^{35}_{17}\mathrm{Cl}\) |
| :--- | :--- | :--- |
| **Atomic number, \(Z\)** | Number of protons. It identifies the element | 17 protons |
| **Mass number, \(A\)** | Protons plus neutrons: \(A = Z + N\) | 18 neutrons |
| **Electrons** | In a neutral atom, <span class="nw">\(Z\);</span> in an ion, \(Z\) minus the charge | 17 (and 18 in <span class="nw">\(\ce{Cl-}\))</span> |

{{< margen error >}}Saying that isotopes have different numbers of electrons or a different <span class="nw">\(Z\).</span> They have the same \(Z\) (they are the same element) and different numbers of neutrons.{{< /margen >}}

**Isotopes** are atoms of the same element (same <span class="nw">\(Z\))</span> with different numbers of neutrons and, therefore, different <span class="nw">\(A\):</span> \({}^{35}_{17}\mathrm{Cl}\) and <span class="nw">\({}^{37}_{17}\mathrm{Cl}\).</span> They have the same chemical properties because they have the same electrons. Two species are **isoelectronic** if they have the same number of electrons, even if they are different elements: <span class="nw">\(\ce{Na+}\),</span> \(\ce{Ne}\) and \(\ce{F-}\) all have 10.

{{< margen >}}The atomic mass of chlorine, 35.45, is not a whole number because it is an average of \({}^{35}\mathrm{Cl}\) (75.8 %) and \({}^{37}\mathrm{Cl}\) (24.2 %).{{< /margen >}}
{{< margen nota "Example 1.1" >}}\({}^{56}_{26}\mathrm{Fe^{3+}}\) has 26 protons, \(56 - 26 = 30\) neutrons and, since it has lost three electrons, \(26 - 3 = 23\) electrons.{{< /margen >}}

The **atomic mass** of an element is the average of the masses of its isotopes, weighted by their natural abundance.

## 1.2 Light and atomic spectra

### Electromagnetic radiation

Light is an electromagnetic wave. It is described by its **wavelength** \(\lambda\) and its **frequency** \(f\) (also <span class="nw">\(\nu\)),</span> which are related by the speed of light in a vacuum, <span class="nw">\(c = 3.00\times 10^{8}\ \mathrm{m\,s^{-1}}\):</span>

{{< formula >}}c = \lambda\,f{{< /formula >}}

{{< margen >}}The visible spectrum goes from about 400 nm (violet) to 700 nm (red). Below it is the ultraviolet and above it the infrared.{{< /margen >}}

All radiations together, ordered by wavelength, form the **electromagnetic spectrum**: gamma rays, X-rays, ultraviolet, visible, infrared, microwaves and radio waves.

### Planck’s hypothesis

{{< margen pau >}}Qualitative only: since 2020 no question has asked you to calculate the energy of a photon. The calculations in this section and the next are there to understand the model.{{< /margen >}}
{{< margen nota "In Physics" >}}The photoelectric effect, which Einstein explained in 1905 with this same idea, is studied in topic 7 of Physics.{{< /margen >}}

In 1900, Planck explained the radiation emitted by hot bodies by assuming that energy is not emitted continuously, but in packets, called **quanta**. Each quantum of radiation of frequency \(f\) carries an energy

{{< formula >}}E = h\,f = \frac{h\,c}{\lambda}{{< /formula >}}

where \(h = 6.626\times 10^{-34}\ \mathrm{J\,s}\) is the **Planck constant**. Einstein went one step further: light itself is made of quanta, **photons**.

{{< margen error >}}Thinking that brighter light has more energetic photons. The energy of each photon depends only on its frequency; the intensity tells you how many photons there are.{{< /margen >}}

The higher the frequency (and the shorter the wavelength), the more energy each photon carries: an ultraviolet photon has more energy than a red one. For example (example 1.2 in the PDF), a green photon of 500 nm carries <span class="nw">\(E = hc/\lambda = 3.98\times 10^{-19}\ \mathrm{J}\);</span> a mole of those photons, <span class="nw">\(239\ \mathrm{kJ\,mol^{-1}}\),</span> the order of a bond energy.

### Atomic spectra

If a gas is heated or an electric discharge is passed through it, it emits light. When that light is split with a prism you do not get a continuous rainbow, but a few coloured **lines** on a black background: the **emission spectrum**. If the cold gas is lit with white light, it absorbs exactly those same wavelengths and black lines appear: the **absorption spectrum**.

{{< figura src="espectro.svg" alt="Dark strip with four coloured lines at 410, 434, 486 and 656 nanometres: the visible spectrum of hydrogen." ancho="370" pie="The four visible lines in the spectrum of hydrogen (the Balmer series), in nanometres." >}}

Each element has its own spectrum, like a fingerprint. The lines of hydrogen fall into series (Lyman in the ultraviolet, Balmer in the visible, Paschen in the infrared…), and their wavelengths follow a simple formula, Rydberg’s:

\[
\frac{1}{\lambda} = R_H\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right) \qquad n_2 > n_1
\]

with <span class="nw">\(R_H = 1.097\times 10^{7}\ \mathrm{m^{-1}}\).</span> That only some frequencies appear means that the atom can only emit or absorb certain energies.

{{< ampliacion "Helium was discovered in the Sun" >}}
During the eclipse of 1868, astronomers studying the spectrum of the solar corona found a yellow line that did not match any known element. Lockyer put it down to a new element and called it *helium*, from the Greek *helios*, the Sun. It was not isolated on Earth until 1895. Spectroscopy is still the way we know what stars are made of.
{{< /ampliacion >}}

## 1.3 Bohr’s atomic model

In 1913, Bohr applied Planck’s idea to the hydrogen atom. He kept Rutherford’s nucleus, but added three postulates:

1. The electron moves round the nucleus in circular orbits without emitting energy (*stationary orbits*).
2. Only certain orbits are allowed, each with a fixed energy. They are numbered with the **principal quantum number** \(n = 1, 2, 3\ldots\)
3. The electron only emits or absorbs energy when it jumps from one orbit to another, as a photon whose energy is the difference between the two:

{{< formula >}}\Delta E = E_{\text{final}} - E_{\text{initial}} = \pm\,h\,f{{< /formula >}}

### The energy levels of hydrogen

{{< margen pau >}}Qualitative only: is energy absorbed or emitted in a jump? That is question P6 a). Calculations with \(E_n\) have not come up since 2020.{{< /margen >}}

The energy of the electron in orbit \(n\) is

{{< formula >}}E_n = -\frac{2.18\times 10^{-18}\ \mathrm{J}}{n^2}{{< /formula >}}

{{< margen >}}The energy is negative because the electron is bound to the nucleus. \(E = 0\) is the free electron, separated from the atom <span class="nw">\((n = \infty)\).</span>{{< /margen >}}

The lowest level, <span class="nw">\(n = 1\),</span> is the **ground state**; the others are **excited states**. When the electron moves up a level (to a higher <span class="nw">\(n\)),</span> its energy increases and it *absorbs* a photon; when it moves down, its energy decreases and it *emits* a photon. The energy needed to remove the electron from \(n = 1\) is the **ionisation energy**: <span class="nw">\(2.18\times 10^{-18}\ \mathrm{J}\),</span> or 1312 kJ/mol.

{{< figura src="niveles-en.svg" alt="Energy-level diagram of hydrogen, from n = 1 to n = 5 and n = infinity (E = 0). Arrows down to n = 1 (Lyman series, ultraviolet), to n = 2 (Balmer, visible, in red, teal and blue) and to n = 3 (Paschen, infrared)." ancho="440" pie="Energy levels of hydrogen. Jumps that end at \(n = 1\) form the Lyman series; at \(n = 2\), the Balmer series; at \(n = 3\), the Paschen series." >}}

{{< margen >}}It is the red 656 nm line of the spectrum: Bohr’s model reproduces the lines of hydrogen.{{< /margen >}}

{{< resuelto "1.3" "The red line of hydrogen" >}}
Work out the energy and the wavelength of the photon emitted by the electron in hydrogen when it goes from \(n = 3\) to <span class="nw">\(n = 2\).</span>
<!-- resolucion -->
\[
\begin{aligned}
\Delta E = E_2 - E_3 &= -2.18\times 10^{-18}\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\\
&= -3.03\times 10^{-19}\ \mathrm{J}
\end{aligned}
\]

The negative sign means the atom loses energy: it emits a photon of <span class="nw">\(3.03\times 10^{-19}\ \mathrm{J}\).</span>

\[
\begin{aligned}
\lambda = \frac{h\,c}{|\Delta E|} &= \frac{6.626\times 10^{-34}\times 3.00\times 10^{8}}{3.03\times 10^{-19}}\\
&= 6.56\times 10^{-7}\ \mathrm{m} = 656\ \mathrm{nm}
\end{aligned}
\]
{{< /resuelto >}}

### Limitations of Bohr’s model

The model explained hydrogen very well, but it failed for atoms with more than one electron and did not explain why some lines split into several very close ones. It also mixed classical ideas (orbits) with a quantisation imposed without justification. The explanation came with quantum mechanics.

## 1.4 The quantum-mechanical model

### Wave–particle duality

{{< margen pau >}}Qualitative only: what De Broglie and Heisenberg say and why there are no orbits. Calculations with \(\lambda = h/m\,v\) and \(\Delta x\,\Delta p\) have not come up since 2020.{{< /margen >}}
{{< margen nota "Confirmation" >}}In 1927, Davisson and Germer observed electron diffraction in a nickel crystal, as if electrons were waves: De Broglie was right.{{< /margen >}}

In 1924, De Broglie proposed that, if light sometimes behaves like a particle, particles also behave like waves. A particle of mass \(m\) and speed \(v\) has a wave of wavelength

{{< formula >}}\lambda = \frac{h}{m\,v}{{< /formula >}}

{{< margen nota "Example 1.4" >}}An electron at \(2.0\times 10^{6}\ \mathrm{m\,s^{-1}}\) has <span class="nw">\(\lambda = 3.6\times 10^{-10}\ \mathrm{m}\),</span> the size of an atom; a 150 g ball at 30 m/s, <span class="nw">\(1.5\times 10^{-34}\ \mathrm{m}\):</span> its wave nature does not show.{{< /margen >}}

For an electron, \(\lambda\) is of the order of the size of an atom and wave effects are important; for an everyday object, \(\lambda\) is so small that it cannot be observed.

### The uncertainty principle

{{< margen error >}}Blaming the uncertainty on imperfect measuring instruments. It is a property of nature: an exact position and an exact velocity do not exist at the same time.{{< /margen >}}

In 1927, Heisenberg showed that the position and the momentum \((p = m\,v)\) of a particle cannot both be known with unlimited precision at the same time:

{{< formula >}}\Delta x\cdot\Delta p \geq \frac{h}{4\pi}{{< /formula >}}

For the electron in an atom, the consequence is huge: if its position is known to the precision of the size of the atom, its velocity becomes very uncertain. It makes no sense to talk about an *orbit*, a definite path like Bohr’s.

### Orbitals

{{< margen pau >}}The difference between orbit and orbital, and between Bohr’s model and today’s, is theory that often comes up in true-or-false questions.{{< /margen >}}

In 1926, Schrödinger described the electron with a wave equation. Its solutions, the **wave functions**, do not give the path of the electron, but the probability of finding it at each point.

{{< clave >}}
An **orbit** (Bohr) is a definite path. An **orbital** (quantum mechanics) is the region of space in which the probability of finding the electron is high (usually 90 %). Each orbital has an energy, a shape and an orientation, and it holds at most two electrons.
{{< /clave >}}

## 1.5 Quantum numbers and orbitals

### The four quantum numbers

{{< margen pau >}}Possible and impossible combinations, and how many electrons fit: P7 to P14. It is the most frequent question in the topic.{{< /margen >}}

Each orbital is defined by three quantum numbers, which come out of the Schrödinger equation. The electron also has a fourth number, the spin quantum number:

| Quantum number | Values | What it determines |
| :--- | :--- | :--- |
| **Principal, \(n\)** | \(1, 2, 3, \ldots\) | The level: size and, above all, energy of the orbital |
| **Secondary or azimuthal, \(l\)** | \(0, 1, \ldots, n - 1\) | The sublevel and the shape: \(l = 0\) (s), 1 (p), 2 (d), 3 (f) |
| **Magnetic, \(m_l\)** | \(-l, \ldots, 0, \ldots, +l\) | The orientation of the orbital in space |
| **Spin, \(m_s\)** | \(+\tfrac12\) or \(-\tfrac12\) | The spin of the electron (it belongs to the electron, not the orbital) |

{{< margen error >}}Writing \(l = n\) or <span class="nw">\(|m_l| > l\).</span> The combinations \((2, 2, 0)\) and \((2, 0, 3)\) are impossible.{{< /margen >}}

An orbital is described by three numbers, <span class="nw">\((n, l, m_l)\),</span> and an electron by four, <span class="nw">\((n, l, m_l, m_s)\).</span> The rules that limit the values tell you whether a combination is possible: \(l\) goes from 0 to \(n - 1\) and \(m_l\) goes from \(-l\) to <span class="nw">\(+l\).</span>

### How many orbitals and how many electrons

For each value of \(l\) there are \(2l + 1\) values of <span class="nw">\(m_l\),</span> that is, \(2l + 1\) orbitals: one s orbital, three p, five d and seven f. Since each orbital holds two electrons (with opposite spins), a sublevel holds \(2(2l + 1)\) electrons and a level, <span class="nw">\(2n^2\):</span>

| \(n\) | \(l\) | Sublevels | Orbitals | Electrons |
| :---: | :---: | :--- | :---: | :---: |
| 1 | 0 | 1s | 1 | 2 |
| 2 | 0, 1 | 2s, 2p | \(1 + 3 = 4\) | 8 |
| 3 | 0, 1, 2 | 3s, 3p, 3d | \(1 + 3 + 5 = 9\) | 18 |
| 4 | 0, 1, 2, 3 | 4s, 4p, 4d, 4f | \(1 + 3 + 5 + 7 = 16\) | 32 |

{{< figura src="orbitales-en.svg" alt="Shapes of orbitals: the s orbital, a sphere; the three p orbitals, two lobes along each axis; a d orbital, four lobes like a clover leaf." ancho="420" pie="Shapes of orbitals: s is spherical; the three p orbitals have two lobes along the axes; most d orbitals have four lobes." >}}

{{< margen >}}To count electrons with some numbers fixed, count the compatible orbitals and multiply by 2 (or by 1 if \(m_s\) is also fixed).{{< /margen >}}

{{< resuelto "1.5" "Possible and impossible combinations" >}}
Reason whether these combinations of quantum numbers are possible and, if so, give the orbital: <span class="nw">\((3, 2, -2, +\tfrac12)\);</span> <span class="nw">\((2, 2, 0, -\tfrac12)\);</span> <span class="nw">\((4, 1, 2, +\tfrac12)\).</span> How many electrons can have \(n = 3\) and \(m_l = 0\)?
<!-- resolucion -->
<span class="nw">\((3, 2, -2, +\tfrac12)\):</span> possible; \(l = 2\) is d and \(m_l = -2\) is between \(-2\) and <span class="nw">\(+2\):</span> a 3d electron. <span class="nw">\((2, 2, 0, -\tfrac12)\):</span> impossible, because with <span class="nw">\(n = 2\),</span> \(l\) can only be 0 or 1. <span class="nw">\((4, 1, 2, +\tfrac12)\):</span> impossible, because with <span class="nw">\(l = 1\),</span> \(m_l\) can only be <span class="nw">\(-1\),</span> 0 or <span class="nw">\(+1\).</span>

With <span class="nw">\(n = 3\),</span> \(m_l = 0\) appears for <span class="nw">\(l = 0\),</span> 1 and 2: three orbitals (3s, one of the 3p and one of the 3d), with at most 6 electrons.
{{< /resuelto >}}

## 1.6 Electron configuration

The **electron configuration** shows how the electrons of an atom are distributed among its orbitals. In the **ground state** (the lowest-energy state) three rules apply.

### The filling order

{{< margen nota "The n + l rule" >}}The sublevel with the lower \(n + l\) fills first; if they tie, the one with the lower <span class="nw">\(n\).</span> 4s \((n + l = 4)\) comes before 3d <span class="nw">\((n + l = 5)\).</span>{{< /margen >}}

**Aufbau (building-up) principle.** Electrons occupy the lowest-energy orbitals first. In atoms with several electrons the energy depends on \(n\) and <span class="nw">\(l\),</span> and the resulting order is given by the **Moeller diagram**:

{{< figura src="moeller.svg" alt="Moeller diagram: the sublevels 1s; 2s 2p; 3s 3p 3d; 4s 4p 4d 4f; 5s 5p 5d 5f; 6s 6p 6d; 7s 7p in rows, crossed by diagonal arrows that give the filling order." ancho="170" pie="Moeller diagram: follow each diagonal from top to bottom, starting with 1s. Order: 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s…" >}}

### Pauli and Hund

{{< margen pau >}}Unpaired electrons: P7 b), P10 d), P11 c), P15 d), P17 a) and P19 b).{{< /margen >}}

**Pauli exclusion principle.** No two electrons in an atom can have all four quantum numbers the same. That is why an orbital holds at most two electrons, with opposite spins.

{{< margen error >}}Pairing electrons too early: nitrogen does not have one full 2p orbital and another with one electron, but three 2p orbitals with one electron each.{{< /margen >}}

**Hund’s rule of maximum multiplicity.** When there are several orbitals of the same energy (the three p, the five d), electrons spread out among them with the same spin before pairing up. This leaves **unpaired electrons**:

{{< figura src="cajas.svg" alt="Orbital box diagram: nitrogen, Z = 7, has full 1s and 2s and one electron in each of the three 2p orbitals; oxygen, Z = 8, has full 1s and 2s, one 2p with two electrons and two 2p with one." ancho="200" >}}

Nitrogen has three unpaired electrons and oxygen, two. A d sublevel with 6 electrons has 4 unpaired: five with the same spin and the sixth already paired.

### How to write it

{{< margen >}}Short form: the previous noble gas is written in square brackets. Iron: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^6}\).</span>{{< /margen >}}

The sublevels are written in filling order, with the number of electrons as a superscript: iron \((Z = 26)\) is <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^6}\).</span> The **valence shell** is the last level (the highest <span class="nw">\(n\)):</span> in iron, <span class="nw">\(\mathrm{4s^2}\).</span>

The **differentiating electron** is the last one to go in, the one that distinguishes an atom from the previous one in the table. Its quantum numbers are often asked for: in iron it is in a 3d orbital, so <span class="nw">\(n = 3\),</span> <span class="nw">\(l = 2\),</span> any \(m_l\) between \(-2\) and \(+2\) and <span class="nw">\(m_s = \pm\tfrac12\);</span> for example, <span class="nw">\((3, 2, -2, -\tfrac12)\).</span>

### Ions and excited states

{{< margen error >}}Removing electrons from the last sublevel written. Transition metals lose the 4s first: \(\ce{Fe^{2+}}\) is <span class="nw">\(\mathrm{[Ar]\,3d^6}\),</span> not <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^4}\).</span>{{< /margen >}}

An **anion** has more electrons: they are added in filling order <span class="nw">(\(\ce{S^{2-}}\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^6}\)).</span> A **cation** has fewer: those in the outermost level, the highest <span class="nw">\(n\),</span> are removed first.

A configuration is **excited** if it obeys Pauli but some electron is in a higher-energy orbital while a lower one is left empty <span class="nw">(\(\mathrm{1s^2\,2s^1\,2p^1}\)</span> is excited beryllium). It is **impossible** if it breaks Pauli: \(\mathrm{1s^3}\) or <span class="nw">\(\mathrm{2p^7}\).</span> An excited atom is still the same element, because it has the same <span class="nw">\(Z\).</span>

{{< margen >}}<span class="nw">\(\ce{Fe^{3+}}\),</span> with a half-full 3d sublevel, is especially stable; that is why iron easily forms iron(III) compounds.{{< /margen >}}

{{< resuelto "1.6" "Iron and its ions" >}}
Write the configuration of iron \((Z = 26)\) and of the ions \(\ce{Fe^{2+}}\) and <span class="nw">\(\ce{Fe^{3+}}\),</span> and say how many unpaired electrons each has.
<!-- resolucion -->
<span class="nw">\(\ce{Fe}\):</span> <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^6}\).</span> The five 3d orbitals hold 6 electrons: four unpaired.

<span class="nw">\(\ce{Fe^{2+}}\):</span> loses the two 4s, <span class="nw">\(\mathrm{[Ar]\,3d^6}\):</span> four unpaired.

<span class="nw">\(\ce{Fe^{3+}}\):</span> also loses one 3d, <span class="nw">\(\mathrm{[Ar]\,3d^5}\):</span> five unpaired.
{{< /resuelto >}}

{{< ampliacion "Chromium and copper: two exceptions" >}}
The Moeller diagram predicts \(\mathrm{[Ar]\,4s^2\,3d^4}\) for chromium and \(\mathrm{[Ar]\,4s^2\,3d^9}\) for copper. The real configurations are \(\mathrm{[Ar]\,4s^1\,3d^5}\) and <span class="nw">\(\mathrm{[Ar]\,4s^1\,3d^{10}}\):</span> a 4s electron moves to 3d to leave the d sublevel half full or full, which is more stable. Silver and gold behave like copper.
{{< /ampliacion >}}

## 1.7 Configuration and the periodic table

{{< margen nota "In topic 2" >}}Here an element is only placed in the table from its configuration. How radius, ionisation energy or electronegativity vary is studied in topic 2.{{< /margen >}}

The periodic table orders the elements by atomic number, and its shape follows the filling order: each row starts when a new level opens and each block corresponds to a type of sublevel.

### Period and group

{{< margen pau >}}Placing an element in the table from its configuration: P1 c), P13 b), P14 a), P17 b) and P22 b).{{< /margen >}}

- The **period** is the highest principal quantum number in the configuration: \(\mathrm{[Ar]\,4s^2\,3d^6}\) is in period 4.
- The **group** comes from the electrons in the last level and, in transition metals, from the d sublevel being filled:

| Ends in | Group | Example |
| :--- | :--- | :--- |
| <span class="nw">\(n\mathrm{s^1}\),</span> \(n\mathrm{s^2}\) | 1, 2 (s block) | Na: <span class="nw">\(\mathrm{[Ne]\,3s^1}\),</span> group 1 |
| \(n\mathrm{s^2}\,(n-1)\mathrm{d}^x\) | <span class="nw">\(2 + x\):</span> 3 to 12 (d block) | Mn: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\),</span> group 7 |
| \(n\mathrm{s^2}\,n\mathrm{p}^x\) | <span class="nw">\(12 + x\):</span> 13 to 18 (p block) | Br: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}\,4p^5}\),</span> group 17 |

{{< margen error >}}Counting the d electrons of the previous shell in groups 13 to 18. Bromine has 7 valence electrons <span class="nw">\((\mathrm{4s^2\,4p^5})\),</span> not 17.{{< /margen >}}

Elements in the same group have the same configuration in their valence shell and therefore similar chemical properties. Helium, <span class="nw">\(\mathrm{1s^2}\),</span> is the exception: it is in group 18 because its shell is full, like the other noble gases.

### The most stable ion

{{< margen pau >}}Most stable ion: P5 c), P12 a), P21 c) and P22.{{< /margen >}}

Atoms of the main groups tend to gain or lose electrons until they reach the configuration of the nearest noble gas, with a full valence shell <span class="nw">\((n\mathrm{s^2}\,n\mathrm{p^6})\):</span> the **octet**.

- Groups 1, 2 and 13: lose their 1, 2 or 3 valence electrons: <span class="nw">\(\ce{Na+}\),</span> <span class="nw">\(\ce{Ca^{2+}}\),</span> <span class="nw">\(\ce{Al^{3+}}\).</span>
- Groups 15, 16 and 17: gain 3, 2 or 1 electrons: <span class="nw">\(\ce{N^{3-}}\),</span> <span class="nw">\(\ce{S^{2-}}\),</span> <span class="nw">\(\ce{Cl-}\).</span>
- Group 12: loses the two \(n\)s electrons and is left with a full d sublevel: <span class="nw">\(\ce{Zn^{2+}}\),</span> <span class="nw">\(\ce{Cd^{2+}}\).</span>

### How to answer the questions in this topic

{{< margen nota "PAU marking criteria" >}}Questions are marked on “the clarity and coherence of the explanations”. An answer without reasons scores nothing, even if it is right.{{< /margen >}}

The questions in this topic are almost always true or false, or ask you to write configurations and give reasons. For full marks:

1. **Write the configuration** of every element or ion that appears, even if it is not asked for: almost everything follows from it.
2. **Name the rule** that decides each part: Pauli, Hund, the allowed values of \(l\) and <span class="nw">\(m_l\),</span> the definition of isotope…
3. **State the conclusion**: “the statement is false”, “the combination is not possible”.

{{< margen >}}Any \(m_l\) <span class="nw">(\(-1\),</span> 0, <span class="nw">\(+1\))</span> and any \(m_s\) are valid for the differentiating electron if justified: the PAU asks for “a possible combination”.{{< /margen >}}

{{< resuelto "1.7" "A complete question" >}}
For the element with atomic number 35: *a)* write its configuration and place it in the table; *b)* give a combination of quantum numbers for its differentiating electron; *c)* reason which is its most stable ion.
<!-- resolucion -->
*a)* <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^{10}\,4p^5}\).</span> The highest level is <span class="nw">\(n = 4\):</span> period 4. It ends in <span class="nw">\(n\mathrm{s^2}\,n\mathrm{p^5}\):</span> group <span class="nw">\(12 + 5 = 17\),</span> the halogens. It is bromine.

*b)* The last electron goes into a 4p orbital: <span class="nw">\(n = 4\),</span> <span class="nw">\(l = 1\);</span> for example, <span class="nw">\((4, 1, 0, -\tfrac12)\).</span>

*c)* It needs one electron to complete <span class="nw">\(\mathrm{4s^2\,4p^6}\),</span> the configuration of krypton. Its most stable ion is <span class="nw">\(\ce{Br-}\).</span>
{{< /resuelto >}}

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. When a question mixes this topic with the next one, only the parts on this topic are included. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="2" ref="July 2024 · Reserve" apartado="Question B2" >}}
He comes before Li in the periodic table. Reason whether the following statements are true or false: *a)* The atomic number of the \(\ce{Li+}\) ion is the same as that of the He atom. *b)* The \(\ce{Li+}\) ion and the He atom are isotopes. *c)* The number of electrons in the \(\ce{Li+}\) ion is the same as in the He atom.
<!-- solucion -->
*a)* False: \(Z = 3\) for lithium (and its ion) and \(Z = 2\) for helium. *b)* False: isotopes have the same <span class="nw">\(Z\),</span> and these do not. *c)* True: \(\ce{Li+}\) has lost one electron and has 2, like helium <span class="nw">(\(\mathrm{1s^2}\)):</span> they are isoelectronic.
{{< /pau >}}

{{< pau n="6" ref="June 2022 · Reserve" apartado="Question B1" >}}
*a)* According to the postulates of Bohr’s atomic model, reason whether energy is absorbed or emitted when an electron moves from orbit \(n\) to orbit <span class="nw">\(n+1\).</span> *b)* Justify which group element X belongs to if the species \(\ce{X^{2-}}\) has 8 outer electrons. *c)* In the atom with <span class="nw">\(Z = 25\),</span> can there be an electron described as \((3, 1, 0, -1/2)\)? Justify your answer.
<!-- solucion -->
*a)* It is absorbed: <span class="nw">\(E_{n+1} > E_n\),</span> so <span class="nw">\(\Delta E = h\,f > 0\).</span> *b)* If \(\ce{X^{2-}}\) has 8 outer electrons, X has 6: <span class="nw">\(n\mathrm{s^2}\,n\mathrm{p^4}\),</span> group 16. *c)* Yes: manganese is <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\),</span> with a full 3p, and the combination is valid (a 3p orbital).
{{< /pau >}}

{{< pau n="7" ref="July 2026 · Main exam" apartado="Question 1A" >}}
Reason whether the following statements are true or false: *a)* A 2p orbital can hold only 2 electrons. *b)* If 6 electrons are placed in the 3d orbitals, none is unpaired. *c)* The maximum number of electrons with the quantum numbers \(n = 4\) and \(m = -2\) is 6. *d)* A possible combination of quantum numbers for a 2p orbital would be <span class="nw">\((2,1,0)\).</span>
<!-- solucion -->
*a)* True, by the Pauli principle. *b)* False: by Hund’s rule, five with the same spin and the sixth paired; 4 are unpaired. *c)* False: \(m = -2\) only exists with \(l = 2\) and <span class="nw">\(l = 3\):</span> two orbitals, 4 electrons. *d)* True: \(l = 1\) is p and \(m_l = 0\) is valid.
{{< /pau >}}

{{< pau n="14" ref="June 2024 · Reserve" apartado="Question B1 a), b)" >}}
Given the elements A \((Z = 19)\) and B <span class="nw">\((Z = 36)\):</span> *a)* Write the electron configurations of the atoms in their ground state, giving the group and period they belong to in the periodic table. *b)* Justify whether the following quantum numbers could belong to the differentiating electron of either of them, and say which: <span class="nw">\((5, 1, -1, +1/2)\);</span> \((4, 0, 0, -1/2)\) and <span class="nw">\((4, 1, 3, +1/2)\).</span>
<!-- solucion -->
*a)* A: <span class="nw">\(\mathrm{[Ar]\,4s^1}\),</span> period 4, group 1 (potassium); B: <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}\,4p^6}\),</span> period 4, group 18 (krypton). *b)* <span class="nw">\((5, 1, -1, +\tfrac12)\):</span> possible, but it is a 5p, of neither; <span class="nw">\((4, 0, 0, -\tfrac12)\):</span> A’s (4s); <span class="nw">\((4, 1, 3, +\tfrac12)\):</span> impossible, because <span class="nw">\(|m_l| > l\).</span>
{{< /pau >}}

{{< pau n="17" ref="July 2021 · Main exam" apartado="Question B1" >}}
Given the elements with atomic numbers 19, 25, 30 and 48, state with reasons: *a)* Which of them have any unpaired electrons? *b)* Which belong to the same group? *c)* Which could form a stable ion of charge \(+1\)?
<!-- solucion -->
Configurations: 19, <span class="nw">\(\mathrm{[Ar]\,4s^1}\);</span> 25, <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^5}\);</span> 30, <span class="nw">\(\mathrm{[Ar]\,4s^2\,3d^{10}}\);</span> 48, <span class="nw">\(\mathrm{[Kr]\,5s^2\,4d^{10}}\).</span> *a)* 19 (one) and 25 (five). *b)* 30 and 48, in group 12: <span class="nw">\((n-1)\mathrm{d^{10}}\,n\mathrm{s^2}\).</span> *c)* 19: losing the 4s electron leaves it like argon, <span class="nw">\(\ce{K+}\).</span>
{{< /pau >}}

All 22 PAU questions, 16 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**The atom**

\(Z\) = protons · \(A = Z + N\) · electrons = \(Z\) − charge

Isotopes: same <span class="nw">\(Z\),</span> different <span class="nw">\(A\).</span> Isoelectronic: same number of electrons.

**Light and Bohr**

\(c = \lambda f\)&emsp;\(E = hf = hc/\lambda\)&emsp;\(E_n = -2.18\times 10^{-18}/n^2\) J

Moving up a level: absorbs; moving down: emits. Lyman (UV, to <span class="nw">\(n = 1\))</span> · Balmer (visible, to <span class="nw">\(n = 2\))</span> · Paschen (IR, to <span class="nw">\(n = 3\))</span>

**Quantum mechanics**

\(\lambda = h/mv\)&emsp;\(\Delta x\,\Delta p \geq h/4\pi\)

Orbit (path, Bohr) ≠ orbital (region of probability)
<!-- columna -->
**Quantum numbers**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Allowed values</p><p>\(n \geq 1\)&emsp;\(0 \leq l \leq n - 1\)&emsp;\(-l \leq m_l \leq +l\)&emsp;\(m_s = \pm\tfrac12\)</p></div>

Orbitals per sublevel: \(2l + 1\) · electrons per level: \(2n^2\)

**Configuration**

Moeller <span class="nw">(\(n + l\))</span> · Pauli: at most 2 per orbital · Hund: unpaired before pairing

Transition-metal cations: lose the \(n\)s electrons first.

Period = highest <span class="nw">\(n\).</span> Group: s (1–2), d <span class="nw">(\(2 + x\)),</span> p <span class="nw">(\(12 + x\)).</span>

**Ideas that often come up**

- An orbital is defined by three quantum numbers; an electron, by four.
- 4s before 3d; 5d higher in energy than 4s.
- Isotopes: different numbers of neutrons, not of electrons.
- Always write the configuration and state the conclusion.
{{< /resumen >}}
