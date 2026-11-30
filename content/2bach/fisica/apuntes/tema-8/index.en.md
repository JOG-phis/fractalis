---
title: "Topic 8: Nuclear and particle physics"
description: "Topic 8 of Physics in the 2nd year of Bachillerato: the atomic nucleus, mass defect and binding energy, the stability curve, radioactivity and the displacement laws, the decay law, dating, fission and fusion, the fundamental interactions and how it comes up in the PAU in Andalusia."
summary: "Binding energy, radioactivity, the decay law, fission and fusion and the fundamental interactions, with PAU exam questions."
date: 2026-11-30
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-nuclear.pdf"
paginas: 14
tags: ["nuclear physics", "radioactivity", "binding energy", "decay law", "fission", "fusion"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block D"
  pregunta: "Why does a kilo of uranium-235 give as much energy as thousands of tonnes of coal?"
  texto: "The nucleus is a hundred thousand times smaller than the atom, yet it holds almost all its mass and an energy millions of times greater than that of chemical reactions. Radioactivity, nuclear power stations, nuclear medicine and the stars all depend on it."
  figura: "apertura-en.svg"
  figura_alt: "A neutron strikes a uranium-235 nucleus, which splits into two smaller nuclei, releasing energy and three neutrons. Each of those neutrons splits another nucleus, which in turn releases energy and more neutrons."
  figura_pie: "Chain fission: each uranium nucleus that splits releases energy and neutrons that split other nuclei."
  cita:
    texto: "Anyone who expects a source of power from the transformation of these atoms is talking moonshine."
    autor: "Ernest Rutherford"
    obra: "1933, five years before fission was discovered"
  pau:
    n: 71
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic. The decay law and balancing nuclear reactions are the most common."
---

{{< katex >}}

## 8.1 The atomic nucleus

{{< margen >}}Becquerel discovered radioactivity by chance: some uranium salts kept in a drawer fogged a photographic plate without any light.{{< /margen >}}

In 1896 Becquerel discovered that uranium gives off an invisible, penetrating radiation. Marie and Pierre Curie found other elements that also emitted it, polonium and radium, and called the phenomenon *radioactivity*. In 1911 Rutherford showed that the atom has a tiny, very dense nucleus, and in 1932 Chadwick discovered the neutron, the missing piece needed to understand what it is made of.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 1896, Becquerel, uranium gives off radiation; 1898, Marie and Pierre Curie discover polonium and radium; 1911, Rutherford, the atom has a nucleus; 1932, Chadwick discovers the neutron; 1938, Hahn and Meitner, fission of uranium; 1942, Fermi, first nuclear reactor; 2012, CERN, Higgs boson." pie="From natural radioactivity to the Higgs boson." >}}

### What the nucleus is made of

{{< margen nota "Nuclide" >}}<span class="nw">\({}^{A}_{Z}\mathrm{X}\):</span> \(Z\) is the atomic number (protons) and \(A\) the mass number (protons + neutrons). The number of neutrons is <span class="nw">\(N = A - Z\).</span>{{< /margen >}}

The nucleus is made of **protons** (charge <span class="nw">\(+e\))</span> and **neutrons** (no charge), together called *nucleons*. Each nuclear species, defined by \(Z\) and <span class="nw">\(A\),</span> is a **nuclide**.

- **Isotopes:** nuclides with the same \(Z\) and different <span class="nw">\(A\).</span> They are the same chemical element: \({}^{12}_{6}\mathrm{C}\) and <span class="nw">\({}^{14}_{6}\mathrm{C}\),</span> or \({}^{235}_{92}\mathrm{U}\) and <span class="nw">\({}^{238}_{92}\mathrm{U}\).</span>
- The atomic mass unit is <span class="nw">\(1\ \mathrm{u} = 1.66\cdot 10^{-27}\ \mathrm{kg}\);</span> the masses of the proton and the neutron are almost 1 u.

### The nuclear world compared with the atomic world

{{< margen error >}}Putting the cohesion of the nucleus down to the weak nuclear interaction. It is the *strong* nuclear interaction that holds it together.{{< /margen >}}

Inside the nucleus, protons repel each other through the electromagnetic interaction. What holds them together is the **strong nuclear interaction**: very strong, attractive between nucleons and of very short range, only about \(10^{-15}\) m.

|  | Atom | Nucleus |
| :--- | :--- | :--- |
| **Size** | \(\sim 10^{-10}\) m | \(\sim 10^{-14}\)–\(10^{-15}\) m |
| **Dominant interaction** | Electromagnetic | Strong nuclear |
| **Typical energies** | eV (chemical reactions) | MeV (nuclear reactions) |

## 8.2 Binding energy and nuclear stability

### Mass defect and binding energy

{{< margen >}}1 MeV = <span class="nw">\(1.6\cdot 10^{-13}\)</span> J. With <span class="nw">\(1\ \mathrm{u} = 1.66\cdot 10^{-27}\ \mathrm{kg}\),</span> 1 u is equivalent to about 934 MeV.{{< /margen >}}

The mass of a nucleus is always **less** than the sum of the masses of its separate nucleons. The difference is the **mass defect**:

{{< margen error >}}Forgetting to convert the mass defect from u to kg before multiplying by <span class="nw">\(c^2\).</span>{{< /margen >}}
{{< margen pau >}}Mass defect and binding energy: P5, P9, P11, P13 and P15.{{< /margen >}}

{{< formula >}}\begin{gathered}
\Delta m = Z\,m_p + (A - Z)\,m_n - M_{\text{nucleus}}\\
E_e = \Delta m\,c^2
\end{gathered}{{< /formula >}}

By Einstein’s mass-energy equivalence, that “missing” mass corresponds to the **binding energy** <span class="nw">\(E_e\):</span> the energy released when the nucleus forms from its nucleons or, equivalently, the energy needed to pull them apart.

### The stability curve

What shows how stable a nucleus is, is the **binding energy per nucleon**, <span class="nw">\(E_e/A\):</span> the higher it is, the more stable the nucleus.

- It rises quickly for light nuclei, with a marked peak at <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span>
- It reaches its maximum, about 8.8 MeV per nucleon, near <span class="nw">\({}^{56}_{26}\mathrm{Fe}\):</span> the most stable nuclei.
- It falls slowly for heavy nuclei, because the electrical repulsion between so many protons becomes more important.

{{< margen pau >}}Stability curve, fission and fusion: P6, P8 and P9.{{< /margen >}}

{{< clave >}}
Nuclei tend to move towards iron. **Light** nuclei release energy by joining (**fusion**); **heavy** ones, by splitting (**fission**).
{{< /clave >}}

{{< figura src="curva-en.svg" clase="ancha" alt="Binding energy per nucleon against mass number: it rises very quickly for light nuclei, with a peak at helium-4, reaches its maximum near iron-56, at about 8.8 MeV, and falls slowly towards uranium-235. One arrow shows light nuclei gaining stability by fusing and another shows heavy ones gaining it by splitting." pie="Binding energy per nucleon against mass number. The maximum is near iron." >}}

{{< resuelto "8.1" "The binding energy of helium" >}}
Find the mass defect, the binding energy and the binding energy per nucleon of <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span> Data: <span class="nw">\(m({}^{4}_{2}\mathrm{He}) = 4.002603\)</span> u; <span class="nw">\(m_p = 1.007276\)</span> u; <span class="nw">\(m_n = 1.008665\)</span> u.
<!-- resolucion -->
\[
\begin{aligned}
\Delta m &= 2\cdot 1.007276 + 2\cdot 1.008665 - 4.002603\\
&= 0.029279\ \mathrm{u} = 4.860\cdot 10^{-29}\ \mathrm{kg}\\
E_e &= \Delta m\,c^2 = 4.37\cdot 10^{-12}\ \mathrm{J} = 27.3\ \mathrm{MeV}\\
\frac{E_e}{A} &= 6.83\ \text{MeV/nucleon}
\end{aligned}
\]
{{< /resuelto >}}

## 8.3 Radioactivity

{{< margen >}}Radioactivity is a nuclear process: it does not depend on temperature, pressure or whether the atom is part of a compound.{{< /margen >}}

Unstable nuclei change spontaneously into others, giving off radiation. This is **radioactivity**. There are three main types of emission.

### Emissions and the displacement laws

{{< margen error >}}Mixing up the numbers for alpha emission: the nucleus loses *four* units of mass number and *two* of atomic number.{{< /margen >}}
{{< margen pau >}}Emissions and displacement laws: P3.{{< /margen >}}

In every decay the mass number and the charge (the sum of the atomic numbers) are conserved. This gives the **displacement laws** of Soddy and Fajans:

- **Alpha** <span class="nw">(\(\alpha\)):</span> the nucleus emits a helium nucleus, <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span> \(A\) falls by 4 and \(Z\) by 2.
  \[{}^{A}_{Z}\mathrm{X} \longrightarrow {}^{A-4}_{Z-2}\mathrm{Y} + {}^{4}_{2}\mathrm{He}\]
- **Beta minus** <span class="nw">(\(\beta^-\)):</span> a neutron turns into a proton, emitting an electron and an antineutrino. \(A\) does not change and \(Z\) rises by 1.
  \[{}^{A}_{Z}\mathrm{X} \longrightarrow {}^{A}_{Z+1}\mathrm{Y} + {}^{\phantom{-}0}_{-1}\mathrm{e} + \bar\nu\]
- **Beta plus** <span class="nw">(\(\beta^+\)):</span> a proton turns into a neutron, emitting a positron and a neutrino. \(Z\) falls by 1.
- **Gamma** <span class="nw">(\(\gamma\)):</span> the nucleus, left in an excited state, emits a very energetic photon. Neither \(A\) nor \(Z\) changes.

### Features of the emissions

|  | Nature | Penetrating power | Ionising power |
| :--- | :--- | :--- | :--- |
| \(\alpha\) | <span class="nw">\({}^{4}_{2}\mathrm{He}\)</span> nuclei, charge \(+2e\) | Very low: stopped by a sheet of paper | Very high |
| \(\beta\) | Electrons (or positrons) | Medium: stopped by a sheet of aluminium | Medium |
| \(\gamma\) | Photons, no charge or mass | Very high: lead or concrete is needed | Low |

{{< figura src="penetracion-en.svg" alt="A source emits three beams: alpha is stopped by a sheet of paper, beta by a sheet of aluminium and gamma reaches a thick block of lead." ancho="305" pie="Penetrating power of the three emissions." >}}

{{< resuelto "8.2" "A radioactive series" >}}
\({}^{238}_{92}\mathrm{U}\) turns into \({}^{206}_{82}\mathrm{Pb}\) through \(\alpha\) and \(\beta^-\) emissions. How many of each?
<!-- resolucion -->
First the alphas, with the mass number (betas do not change it); then the betas, with the atomic number. Only \(\alpha\) changes <span class="nw">\(A\):</span> <span class="nw">\(x = (238 - 206)/4 = 8\)</span> \(\alpha\) emissions. With them, \(Z\) would drop to <span class="nw">\(92 - 16 = 76\);</span> to reach 82, 6 \(\beta^-\) emissions are needed:

\[{}^{238}_{92}\mathrm{U} \longrightarrow {}^{206}_{82}\mathrm{Pb} + 8\,{}^{4}_{2}\mathrm{He} + 6\,{}^{\phantom{-}0}_{-1}\mathrm{e}\]
{{< /resuelto >}}

## 8.4 The radioactive decay law

{{< margen >}}There is no way to know when a particular nucleus will decay: the law is statistical and holds for samples with huge numbers of nuclei.{{< /margen >}}

The number of nuclei decaying each second is proportional to the number of nuclei present. This gives an **exponential** decrease:

{{< margen error >}}Thinking that the whole sample has decayed after two half-lives. In each half-life half of what is left decays: after \(n\) half-lives <span class="nw">\(N_0/2^n\)</span> remains.{{< /margen >}}
{{< margen pau >}}Decay law and activity: P2, P7, P10, P12, P16 and P19.{{< /margen >}}

{{< formula >}}\begin{gathered}
N = N_0\,e^{-\lambda t} \qquad A = \lambda\,N = A_0\,e^{-\lambda t}\\
T_{1/2} = \frac{\ln 2}{\lambda} \qquad \tau = \frac{1}{\lambda}
\end{gathered}{{< /formula >}}

- **Decay constant** \(\lambda\) (s⁻¹): the probability that a nucleus decays per unit time. It is specific to each nuclide.
- **Activity** <span class="nw">\(A\):</span> decays per second. It is measured in becquerels (1 Bq = 1 decay/s). It decreases in the same way as <span class="nw">\(N\).</span>
- **Half-life** <span class="nw">\(T_{1/2}\):</span> the time for half the nuclei to decay. It is found by setting <span class="nw">\(N = N_0/2\).</span>
- **Mean lifetime** <span class="nw">\(\tau\):</span> the average time a nucleus lives before decaying.

{{< figura src="desintegracion-en.svg" alt="Number of nuclei against time: a decreasing exponential curve passing through N0 over two after one half-life, N0 over four after two and N0 over eight after three." ancho="380" pie="Radioactive decay: after each half-life, half the nuclei remain." >}}

**From mass to number of nuclei.** \(N = (m/M)\,N_A\) (with the molar mass) or \(N = m/m_{\text{nucleus}}\) (with the mass of one nucleus in kg). The mass of the sample also decreases exponentially: <span class="nw">\(m = m_0\,e^{-\lambda t}\).</span>

{{< resuelto "8.3" "Iodine-131 in medicine" >}}
A sample contains \(10^{20}\) nuclei of <span class="nw">\({}^{131}_{53}\mathrm{I}\),</span> with a half-life of 8 days. Find the decay constant, the initial activity and the activity after 24 days.
<!-- resolucion -->
To get the activity in Bq, \(\lambda\) must be in s⁻¹.

\[
\begin{aligned}
\lambda &= \frac{\ln 2}{T_{1/2}} = \frac{0.693}{8\cdot 86\,400} = 1.00\cdot 10^{-6}\ \mathrm{s^{-1}}\\
A_0 &= \lambda\,N_0 = 1.00\cdot 10^{14}\ \mathrm{Bq}
\end{aligned}
\]

24 days are 3 half-lives: <span class="nw">\(A = A_0/2^3 = 1.25\cdot 10^{13}\)</span> Bq.
{{< /resuelto >}}

### Radioactive dating

{{< margen >}}Carbon-14 works up to about 50 000 years. For rocks, isotopes with much longer half-lives are used, such as uranium-238 or potassium-40.{{< /margen >}}
{{< margen pau >}}Dating: P17 and P20.{{< /margen >}}

Living things exchange carbon with the atmosphere and keep a constant proportion of <span class="nw">\({}^{14}_{6}\mathrm{C}\),</span> which is radioactive <span class="nw">(\(T_{1/2} = 5730\)</span> years). When they die, the \({}^{14}_{6}\mathrm{C}\) is no longer topped up and it decreases. By measuring what is left, the time elapsed can be worked out:

\[
t = \frac{1}{\lambda}\,\ln\frac{N_0}{N}
\]

For example, a piece of wood that keeps 25 % of its original \({}^{14}_{6}\mathrm{C}\) <span class="nw">(\(N_0/4\))</span> is two half-lives old: <span class="nw">\(t = 2\cdot 5730 = 11\,460\)</span> years.

{{< ampliacion "Radiation in medicine and radiation protection" >}}
Radioactive isotopes are used for diagnosis (PET detects the positrons from a sugar labelled with fluorine-18) and to treat tumours (radiotherapy with cobalt-60, or iodine-131 for the thyroid). The biological effect of radiation is measured in sieverts (Sv): we naturally receive about 2 mSv a year. Protection is based on three rules: short exposure time, plenty of distance from the source and suitable shielding.
{{< /ampliacion >}}

## 8.5 Nuclear reactions: fission and fusion

### Nuclear reactions

{{< margen error >}}Balancing the masses instead of the mass numbers. \(A\) and \(Z\) are conserved; the mass in u is *not*: its difference is the energy released.{{< /margen >}}
{{< margen pau >}}Balancing reactions: P1, P4, P11, P14 and P18.{{< /margen >}}

In a nuclear reaction a nucleus is bombarded with a particle (neutron, proton, alpha…) and other nuclei are obtained. The following are conserved:

- the **number of nucleons** (the sum of the mass numbers);
- **charge** (the sum of the atomic numbers);
- **total energy**, including rest energy <span class="nw">\(mc^2\).</span>

The energy released is <span class="nw">\(E = \Delta m\,c^2\),</span> where \(\Delta m\) is the mass of the reactants minus that of the products. If <span class="nw">\(\Delta m > 0\),</span> the reaction releases energy.

**Particles worth knowing.** Neutron <span class="nw">\({}^{1}_{0}\mathrm{n}\);</span> proton \({}^{1}_{1}\mathrm{p}\) or <span class="nw">\({}^{1}_{1}\mathrm{H}\);</span> alpha <span class="nw">\({}^{4}_{2}\mathrm{He}\);</span> electron <span class="nw">\({}^{\phantom{-}0}_{-1}\mathrm{e}\);</span> positron <span class="nw">\({}^{0}_{1}\mathrm{e}\);</span> deuterium <span class="nw">\({}^{2}_{1}\mathrm{H}\);</span> tritium <span class="nw">\({}^{3}_{1}\mathrm{H}\).</span>

### Nuclear fission

{{< margen >}}Each fission of uranium-235 releases about 200 MeV; a chemical reaction, a few eV.{{< /margen >}}

A heavy nucleus, such as <span class="nw">\({}^{235}_{92}\mathrm{U}\),</span> absorbs a neutron and splits into two medium-sized nuclei, releasing two or three neutrons and a great deal of energy. Those neutrons can cause further fissions: a **chain reaction**.

- In a **nuclear power station** the chain reaction is controlled with rods that absorb neutrons; the heat produces steam that drives a turbine.
- In an **atomic bomb** the chain reaction is not controlled.
- Pros and cons: it emits no CO₂ and produces a lot of energy from little fuel, but it creates very long-lived radioactive waste and demands very strict safety.

{{< figura src="reacciones-en.svg" alt="Left: a neutron strikes a uranium-235 nucleus, which splits into barium and krypton and releases three neutrons. Right: a deuterium nucleus and a tritium nucleus join to form helium-4 and a neutron." ancho="470" pie="Chain fission of uranium-235 and fusion of deuterium and tritium." >}}

For example, if each fission releases about 200 MeV, 1 kg of \({}^{235}_{92}\mathrm{U}\) contains <span class="nw">\(N = 1/(235\cdot 1.66\cdot 10^{-27}) = 2.56\cdot 10^{24}\)</span> nuclei and releases <span class="nw">\(E = N\cdot 200\cdot 1.6\cdot 10^{-13} = 8.2\cdot 10^{13}\)</span> J. Getting it by burning coal would take about 2700 tonnes.

### Nuclear fusion

{{< margen pau >}}Energy released in fission and fusion: P11, P14 and P18.{{< /margen >}}

Two light nuclei join to form a heavier, more stable one. To overcome the electrical repulsion, the nuclei must collide at enormous speeds, which needs temperatures of millions of degrees. It is the energy source of the Sun and the stars, where hydrogen turns into helium.

- Advantages: plentiful fuel (deuterium from seawater), no long-lived waste.
- Drawback: no power station has yet managed to produce, in a sustained way, more energy than it uses.

{{< resuelto "8.5" "Fusion of two deuterons" >}}
Find the energy released in the reaction <span class="nw">\({}^{2}_{1}\mathrm{H} + {}^{2}_{1}\mathrm{H} \to {}^{3}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\).</span> Data: <span class="nw">\(m({}^{2}_{1}\mathrm{H}) = 2.014102\)</span> u; <span class="nw">\(m({}^{3}_{2}\mathrm{He}) = 3.016029\)</span> u; <span class="nw">\(m_n = 1.008665\)</span> u.
<!-- resolucion -->
Check: \(2 + 2 = 3 + 1\) and <span class="nw">\(1 + 1 = 2 + 0\).</span>

\[
\begin{aligned}
\Delta m &= 2\cdot 2.014102 - 3.016029 - 1.008665\\
&= 0.00351\ \mathrm{u}\\
E &= \Delta m\,c^2 = 0.00351\cdot 1.66\cdot 10^{-27}\cdot (3\cdot 10^8)^2\\
&= 5.24\cdot 10^{-13}\ \mathrm{J} = 3.28\ \mathrm{MeV}
\end{aligned}
\]
{{< /resuelto >}}

{{< ampliacion "ITER: fusion on Earth" >}}
ITER, under construction in the south of France with Spanish participation, is an experimental *tokamak* reactor: a deuterium-tritium plasma at 150 million degrees is held by extremely strong magnetic fields without touching the walls. Its aim is to produce ten times more energy than it uses to heat the plasma.
{{< /ampliacion >}}

## 8.6 Fundamental interactions and particles

{{< margen >}}Gravity dominates on large scales because it is always attractive and has infinite range; electric charges cancel out.{{< /margen >}}

Every phenomenon in nature can be explained with just four interactions:

| Interaction | Strength | Range | Acts in |
| :--- | :--- | :--- | :--- |
| Strong nuclear | 1 | \(10^{-15}\) m | Binds quarks, and nucleons in the nucleus |
| Electromagnetic | \(10^{-2}\) | Infinite | Atoms, molecules, chemistry, light |
| Weak nuclear | \(10^{-6}\) | \(10^{-18}\) m | Beta decay |
| Gravitational | \(10^{-38}\) | Infinite | Planets, stars, galaxies |

{{< ampliacion "The Standard Model" >}}
Protons and neutrons are not elementary: they are made of three *quarks* (the proton, of two *up* quarks and one *down*). The elementary particles of matter are six quarks and six *leptons* (among them the electron and the neutrinos). The interactions are carried by mediator particles: the photon (electromagnetic), gluons (strong) and the W and Z bosons (weak). The Higgs boson, detected at CERN in 2012, explains why particles have mass.
{{< /ampliacion >}}

## 8.7 How to solve a nuclear physics problem

{{< margen error >}}Working out the binding energy per nucleon by dividing by <span class="nw">\(Z\).</span> You divide by <span class="nw">\(A\),</span> the number of nucleons.{{< /margen >}}

**Reactions and energy.**

- Balance using conservation of \(A\) (top) and \(Z\) (bottom). Identify the unknown particle by its \(A\) and <span class="nw">\(Z\).</span>
- \(\Delta m\) in u → kg (× <span class="nw">\(1.66\cdot 10^{-27}\))</span> → \(E = \Delta m\,c^2\) in J → MeV (÷ <span class="nw">\(1.6\cdot 10^{-13}\)).</span>
- For several nuclei, multiply by their number. Binding energy per nucleon: <span class="nw">\(E_e/A\).</span>

**Decay.**

- <span class="nw">\(\lambda = \ln 2/T_{1/2}\).</span> For the activity in Bq, \(\lambda\) in s⁻¹.
- Simple fractions: 1/2, 1/4, 1/8… are 1, 2, 3… half-lives. Otherwise, use logarithms: <span class="nw">\(t = \ln(N_0/N)/\lambda\).</span>
- “80 % has decayed” means 20 % is left: <span class="nw">\(N = 0.2\,N_0\).</span>
- Mass to nuclei: \(N = m/m_{\text{nucleus}}\) or <span class="nw">\(N = (m/M)N_A\).</span>

## How the PAU asks it {.pau}

Five of the 20 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, <span class="nw">\(1\ \mathrm{u} = 1.66\cdot 10^{-27}\ \mathrm{kg}\),</span> <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\),</span> \(m_p = 1.007276\) u and <span class="nw">\(m_n = 1.008665\)</span> u. Try them before opening the answer.

{{< pau n="1" ref="July 2026 · Main exam" apartado="Block D, part a1)" >}}
Balance the following nuclear reactions, giving reasons and stating the physical laws used: *i)* <span class="nw">\({}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{15}\mathrm{P} + {}^{A}_{Z}\mathrm{X}\);</span> *ii)* <span class="nw">\({}^{1}_{0}\mathrm{n} + {}^{235}_{92}\mathrm{U} \to {}^{A}_{56}\mathrm{Ba} + {}^{95}_{Z}\mathrm{Kr} + 2\,{}^{1}_{0}\mathrm{n}\).</span>
<!-- solucion -->
The number of nucleons (sum of <span class="nw">\(A\))</span> and the charge (sum of <span class="nw">\(Z\))</span> are conserved. *i)* <span class="nw">\(27 + 4 = 30 + A\),</span> <span class="nw">\(A = 1\);</span> <span class="nw">\(13 + 2 = 15 + Z\),</span> <span class="nw">\(Z = 0\):</span> X is a neutron, <span class="nw">\({}^{1}_{0}\mathrm{n}\).</span> *ii)* <span class="nw">\(1 + 235 = A + 95 + 2\),</span> <span class="nw">\(A = 139\);</span> <span class="nw">\(0 + 92 = 56 + Z\),</span> <span class="nw">\(Z = 36\).</span>
{{< /pau >}}

{{< pau n="8" ref="June 2023 · Main exam" apartado="Block D, question D2 a)" >}}
Using the graph of binding energy per nucleon against mass number, explain whether the following statements are true or false: *i)* \({}^{238}_{92}\mathrm{U}\) is more stable than <span class="nw">\({}^{56}_{26}\mathrm{Fe}\).</span> *ii)* \({}^{4}_{2}\mathrm{He}\) is more stable than <span class="nw">\({}^{2}_{1}\mathrm{H}\),</span> so energy is released when two \({}^{2}_{1}\mathrm{H}\) nuclei fuse.
<!-- solucion -->
*i)* False: iron is at the maximum of the curve (about 8.8 MeV per nucleon) and uranium, among the heavy nuclei, has less (about 7.6 MeV). *ii)* True: helium-4 has a much higher binding energy per nucleon than deuterium; when a more stable nucleus forms, the difference in binding energy is released.
{{< /pau >}}

{{< pau n="11" ref="July 2026 · Main exam" apartado="Block D, part b1)" datos="m({}^{4}_{2}\mathrm{He}) = 4.002603\ \mathrm{u} | m({}^{3}_{1}\mathrm{H}) = 3.016049\ \mathrm{u} | m({}^{2}_{1}\mathrm{H}) = 2.014102\ \mathrm{u}" >}}
In 1952 the United States detonated the first hydrogen bomb in history on a remote Pacific island. In that detonation helium \({}^{4}_{2}\mathrm{He}\) forms from deuterium \({}^{2}_{1}\mathrm{H}\) and tritium <span class="nw">\({}^{3}_{1}\mathrm{H}\).</span> *i)* Deduce, giving reasons, the nuclear reaction that takes place. *ii)* Calculate the energy released when one helium nucleus forms. *iii)* Calculate the binding energy per nucleon of <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span>
<!-- solucion -->
*i)* Conserving \(A\) <span class="nw">(\(2 + 3 = 4 + 1\))</span> and \(Z\) <span class="nw">(\(1 + 1 = 2 + 0\)),</span> a neutron is left over: <span class="nw">\({}^{2}_{1}\mathrm{H} + {}^{3}_{1}\mathrm{H} \to {}^{4}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\).</span> *ii)* <span class="nw">\(\Delta m = 2.014102 + 3.016049\)</span> <span class="nw">\(- 4.002603 - 1.008665\)</span> <span class="nw">\(= 0.018883\)</span> u, and <span class="nw">\(E = \Delta m\,c^2 = 2.82\cdot 10^{-12}\ \mathrm{J} = 17.6\)</span> MeV. *iii)* <span class="nw">\(\Delta m = 2m_p + 2m_n - m_{\text{He}} = 0.029279\)</span> u, <span class="nw">\(E_e = 4.37\cdot 10^{-12}\)</span> J and <span class="nw">\(E_e/A = 1.09\cdot 10^{-12}\ \mathrm{J} = 6.83\)</span> MeV per nucleon.
{{< /pau >}}

{{< pau n="12" ref="July 2025 · Main exam" apartado="Block D, part b2)" >}}
The mass of a plutonium-239 nucleus is 239.05 u and its half-life is 24 200 years. Find: *i)* the decay constant; *ii)* the activity of a 1 mg sample of plutonium-239; *iii)* the time needed for 25 % of the nuclei in that sample to remain.
<!-- solucion -->
*i)* <span class="nw">\(T_{1/2} = 24\,200\cdot 3.156\cdot 10^7 = 7.64\cdot 10^{11}\)</span> s and <span class="nw">\(\lambda = \ln 2/T_{1/2} = 9.08\cdot 10^{-13}\ \mathrm{s^{-1}}\).</span> *ii)* <span class="nw">\(N = 10^{-6}/(239.05\cdot 1.66\cdot 10^{-27}) = 2.52\cdot 10^{18}\)</span> nuclei and <span class="nw">\(A = \lambda N = 2.29\cdot 10^{6}\)</span> Bq. *iii)* 25 % remaining is <span class="nw">\(N_0/4\):</span> two half-lives, 48 400 years.
{{< /pau >}}

{{< pau n="17" ref="June 2025 · Reserve 1" apartado="Block D, part b2)" >}}
Cosmic rays bombard \({}^{14}_{7}\mathrm{N}\) in the atmosphere which, through a nuclear reaction, produces the radioactive isotope <span class="nw">\({}^{14}_{6}\mathrm{C}\).</span> This isotope has a half-life of 5730 years. It mixes evenly through the atmosphere and is taken up by plants as they grow. After a plant dies, the C-14 decays over the following years. How old is a piece of wood found at an archaeological site that has 9 % of its original C-14 content?
<!-- solucion -->
<span class="nw">\(\lambda = \ln 2/5730 = 1.21\cdot 10^{-4}\)</span> years⁻¹. With <span class="nw">\(N = 0.09\,N_0\):</span> <span class="nw">\(t = \ln(N_0/N)/\lambda\)</span> <span class="nw">\(= \ln(1/0.09)/1.21\cdot 10^{-4}\)</span> <span class="nw">\(= 1.99\cdot 10^{4}\)</span> years, about 20 000 years.
{{< /pau >}}

All 20 PAU questions, 14 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Nucleus**

<span class="nw">\({}^{A}_{Z}\mathrm{X}\):</span> \(Z\) protons, \(A - Z\) neutrons

Isotopes: same <span class="nw">\(Z\),</span> different \(A\)

Nucleus \(\sim 10^{-15}\) m, MeV, strong interaction

**Binding energy**

\(\Delta m = Zm_p + (A-Z)m_n - M\)

\(E_e = \Delta m\,c^2\)&emsp;Stability: \(E_e/A\)

Maximum at Fe; light nuclei fuse, heavy ones split

**Emissions**

<span class="nw">\(\alpha\):</span> <span class="nw">\(A - 4\),</span> \(Z - 2\)&emsp;<span class="nw">\(\beta^-\):</span> \(Z + 1\)&emsp;<span class="nw">\(\gamma\):</span> no change

Penetration: \(\alpha < \beta < \gamma\)
<!-- columna -->
**Decay**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Exponential law</p><p>\(N = N_0e^{-\lambda t}\)&emsp;\(A = \lambda N\)</p><p>\(T_{1/2} = \ln 2/\lambda\)&emsp;\(\tau = 1/\lambda\)</p></div>

After \(n\) half-lives: \(N_0/2^n\)

Dating: \(t = \ln(N_0/N)/\lambda\)

**Nuclear reactions**

<span class="nw">\(A\),</span> \(Z\) and total energy are conserved

<span class="nw">\(E = \Delta m\,c^2\),</span> \(\Delta m = m_{\text{reactants}} - m_{\text{products}}\)

1 u ≈ 934 MeV&emsp;1 MeV = \(1.6\cdot 10^{-13}\) J

**Interactions**

Strong > electromagnetic > weak > gravitational
{{< /resumen >}}
