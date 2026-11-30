---
title: "Topic 7: Relativistic and quantum physics"
description: "Topic 7 of Physics in the 2nd year of Bachillerato: the crisis of classical physics, black-body radiation, special relativity, Planck’s hypothesis and the photon, the photoelectric effect, de Broglie’s wave-particle duality, the uncertainty principle and how it comes up in the PAU in Andalusia."
summary: "Special relativity, photons, the photoelectric effect, the de Broglie wavelength and uncertainty, with PAU exam questions."
date: 2026-11-30
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-cuantica.pdf"
paginas: 14
tags: ["quantum physics", "special relativity", "photoelectric effect", "de Broglie", "uncertainty principle"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block D"
  pregunta: "Why does red light fail to knock electrons out of a metal, however bright it is, while a little ultraviolet light succeeds?"
  texto: "At the start of the 20th century, a handful of experiments that classical physics could not explain forced a change in our ideas about space, time, light and matter. Relativity and quantum physics were born from them."
  figura: "apertura-en.png"
  figura_alt: "On the left, photons of short-wavelength ultraviolet light reach a metal and each one knocks out an electron. On the right, many photons of long-wavelength red light reach the metal and no electron comes out."
  figura_pie: "The photoelectric effect: each ultraviolet photon knocks out an electron; red light cannot, however bright it is."
  cita:
    texto: "The theory yields a great deal, but hardly brings us closer to the secret of the Old One. I am convinced that He does not play dice."
    autor: "Albert Einstein"
    obra: "Letter to Max Born, 1926 (own translation)"
  pau:
    n: 77
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic: all of them on the photoelectric effect or the de Broglie wavelength."
---

{{< katex >}}

## 7.1 The crisis of classical physics

{{< margen >}}In 1900 Lord Kelvin spoke of “two clouds” on the horizon of physics. Relativity and quantum physics came out of those clouds.{{< /margen >}}

At the end of the 19th century physics seemed almost complete: Newton’s mechanics, Maxwell’s electromagnetism and thermodynamics explained nearly everything. But some experiments did not fit:

- The speed of light turned out to be the same for every observer, however they were moving (the Michelson–Morley experiment, 1887).
- **Black-body radiation**: classical theory predicted that a hot body should emit an infinite amount of energy in the ultraviolet.
- The **photoelectric effect**: light knocks electrons out of a metal in a way the wave theory could not explain.
- **Atomic spectra**: hot gases emit only certain frequencies, as if the energy of atoms could not take any value.

The first problem led to relativity; the others, to quantum physics.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 1887, Hertz, ultraviolet light knocks charges out of a metal; 1900, Planck, energy is emitted in quanta; 1905, Einstein, photons and special relativity; 1913, Bohr, quantised orbits in the atom; 1924, de Broglie, particles have an associated wave; 1926, Schrödinger, quantum wave equation; 1927, Heisenberg, uncertainty principle." pie="From the photoelectric effect to the uncertainty principle: quantum physics was built in forty years." >}}

{{< margen >}}A black body absorbs all the radiation that reaches it. A good approximation is an oven with a small hole in it.{{< /margen >}}

**The black body.** Every hot body emits electromagnetic radiation. As it is heated, it emits more energy and the peak of the emission moves towards shorter wavelengths: red-hot iron turns yellow and then white. Classical theory explained long wavelengths well, but at short ones it predicted an emission that grew without limit: the so-called *ultraviolet catastrophe*.

{{< figura src="cuerpo-negro-en.svg" alt="Emitted intensity against wavelength at 5500, 4500 and 3500 kelvin: each curve has a peak, higher and at a shorter wavelength the higher the temperature. The classical prediction, dashed, grows without limit towards short wavelengths." ancho="370" pie="Intensity emitted by a black body at three temperatures. The classical prediction (dashed) diverges at short wavelengths." >}}

## 7.2 Special relativity

{{< margen >}}No relativity question has appeared in the Andalusian PAU since 2020, but it is part of the syllabus.{{< /margen >}}

In 1905 Einstein resolved the conflict between mechanics and electromagnetism with two postulates:

1. The laws of physics are the same in all inertial frames of reference.
2. The speed of light in a vacuum is the same for all inertial observers, whatever the motion of the source.

{{< margen nota "Lorentz factor" >}}<span class="nw">\(\gamma = 1/\sqrt{1 - v^2/c^2} \geq 1\).</span> At everyday speeds \(\gamma \approx 1\) and Newton’s physics is recovered.{{< /margen >}}

It follows that time and space are not absolute: they depend on the observer.

{{< formula >}}\Delta t = \gamma\,\Delta t_0 \qquad L = \frac{L_0}{\gamma} \qquad E = m\,c^2{{< /formula >}}

- **Time dilation:** a moving clock runs slow. \(\Delta t_0\) is the proper time, measured by a clock at rest relative to the event.
- **Length contraction:** a moving object is shorter in the direction of motion. \(L_0\) is the proper length, measured at rest.
- **Mass-energy equivalence:** every mass \(m\) has a rest energy <span class="nw">\(E_0 = mc^2\).</span> It is the basis of nuclear energy (topic 8).
- No body with mass can reach the speed of light.

{{< figura src="reloj-en.svg" alt="A light clock: a pulse travels between two mirrors a distance L apart. At rest, it goes straight up and down. Seen from outside, when the clock moves with velocity v, the pulse follows a longer diagonal path." ancho="420" pie="A “light clock”. Seen from outside, when the clock moves the light travels a longer path at the same speed \(c\): each tick takes longer." >}}

{{< resuelto "7.1" "Muons from cosmic rays" >}}
Muons are created in the upper atmosphere and live, at rest, for about 2.2 µs. At <span class="nw">\(v = 0.995\,c\),</span> without relativity they would travel only about 660 m. How do they reach the ground, many kilometres below?
<!-- resolucion -->
\[
\begin{aligned}
\gamma &= \frac{1}{\sqrt{1 - 0.995^2}} = 10.0\\
\Delta t &= \gamma\,\Delta t_0 = 22\ \mathrm{\mu s}\\
d &= v\,\Delta t = 6.6\ \mathrm{km}
\end{aligned}
\]

Seen from the Earth, their lifetime is stretched ten times. It is one of the experimental proofs of relativity.
{{< /resuelto >}}

{{< ampliacion "Relativity in GPS" >}}
The clocks on GPS satellites move at about 14 000 km/h and are further from the centre of the Earth. Because of special relativity they lose about 7 µs a day, and because of general relativity (the gravitational field is weaker up there) they gain about 45 µs. Without correcting those 38 µs a day, the position error would grow by about 10 km every day.
{{< /ampliacion >}}

## 7.3 Planck’s hypothesis and the photon

{{< margen nota "Planck’s constant" >}}<span class="nw">\(h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}\).</span> It is so small that quanta go unnoticed in everyday life.{{< /margen >}}

In 1900 Planck managed to explain black-body radiation with a bold hypothesis: energy is not emitted continuously but in packets, or **quanta**, whose energy is proportional to the frequency. In 1905 Einstein went further: light itself is made of these quanta, **photons**.

{{< margen error >}}Mixing up intensity and photon energy. Brighter light has *more* photons, but each one has the same energy if the frequency does not change.{{< /margen >}}
{{< margen pau >}}Photon energy: P19.{{< /margen >}}

{{< formula >}}E = h\,f = \frac{h\,c}{\lambda}{{< /formula >}}

The energy of each photon depends only on its frequency. The **intensity** of the light depends on the number of photons arriving each second.

**The electronvolt.** In atomic physics it is used as a unit of energy: <span class="nw">\(1\ \mathrm{eV} = 1.6\cdot 10^{-19}\ \mathrm{J}\).</span> For example, a photon of green light of 500 nm has an energy <span class="nw">\(E = hc/\lambda\)</span> <span class="nw">\(= 6.63\cdot 10^{-34}\cdot 3\cdot 10^8/(5\cdot 10^{-7})\)</span> <span class="nw">\(= 3.98\cdot 10^{-19}\)</span> J, that is, 2.49 eV.

## 7.4 The photoelectric effect

### What is observed

{{< margen >}}Hertz discovered it by chance in 1887, while producing electromagnetic waves: sparks jumped more easily when lit with ultraviolet light.{{< /margen >}}

When a metal is lit with light of high enough frequency, it emits electrons (*photoelectrons*). A photocell is used to measure the current they produce and their energy.

- There is emission only if the frequency exceeds a **threshold frequency** <span class="nw">\(f_0\),</span> which depends on the metal. Below it there is no emission, however bright the light.
- The emission is **instantaneous**, even with very dim light.
- The **maximum kinetic energy** of the electrons depends on the frequency, not on the intensity.
- The **number** of electrons emitted (the current) is proportional to the intensity.

{{< margen pau >}}How the photoelectric effect behaves: P1, P3, P6 and P9.{{< /margen >}}

{{< figura src="celula-en.svg" alt="Photocell: two plates inside a glass bulb, cathode and anode, joined by a circuit with an ammeter. Light reaches the cathode and the electrons knocked out travel towards the anode." ancho="340" pie="A photocell. Light knocks electrons out of the cathode; a stopping voltage \(V_f\) halts even the fastest ones." >}}

**Why classical physics fails.** If light were just a wave, its energy would depend on its intensity: bright light of any colour would eventually knock electrons out, and dim light would take a while to build up the energy needed. That is not what is observed.

### Einstein’s explanation

{{< margen error >}}Writing that the electron leaves with all the photon’s energy. Part of it, <span class="nw">\(W_0\),</span> is used up in pulling it out of the metal.{{< /margen >}}
{{< margen pau >}}Calculations with Einstein’s equation: P5, P12, P13, P17, P18 and P19.{{< /margen >}}

Each photon gives all its energy to a single electron. Part of it, the **work function** <span class="nw">\(W_0\),</span> is used to pull it out of the metal; the rest is the kinetic energy it leaves with:

{{< formula >}}\begin{gathered}
h\,f = W_0 + E_{c,\max}\\
W_0 = h\,f_0 = \frac{h\,c}{\lambda_0} \qquad E_{c,\max} = e\,V_f
\end{gathered}{{< /formula >}}

The **stopping potential** \(V_f\) is the voltage needed to stop the fastest electrons. The threshold frequency corresponds to a maximum **threshold wavelength** <span class="nw">\(\lambda_0\):</span> there is an effect only if <span class="nw">\(\lambda < \lambda_0\).</span>

{{< clave >}}
Higher **frequency** ⇒ more energetic photons ⇒ faster electrons.

Higher **intensity** ⇒ more photons ⇒ more electrons, with the same energy.
{{< /clave >}}

{{< margen pau >}}The graph and finding <span class="nw">\(h\):</span> P10 and P18.{{< /margen >}}

**The graph of \(E_{c,\max}\) against <span class="nw">\(f\).</span>** It is a straight line of slope <span class="nw">\(h\),</span> the same for every metal, which cuts the frequency axis at \(f_0\) and (extended) the energy axis at <span class="nw">\(-W_0\).</span> So two measurements are enough to find \(h\) and <span class="nw">\(W_0\).</span>

{{< figura src="ec-f-en.svg" alt="Maximum kinetic energy against frequency for two metals: two parallel lines of slope h, cutting the frequency axis at each metal’s threshold frequency; extended, they cut the energy axis at minus the work function." ancho="370" pie="Maximum kinetic energy against frequency for two metals. The lines are parallel (slope \(h\)) and cut the axis at each metal’s threshold frequency." >}}

{{< resuelto "7.3" "The photoelectric effect in sodium" >}}
The work function of sodium is 2.3 eV. It is lit with light of 400 nm. Find the threshold frequency and wavelength, the maximum kinetic energy of the electrons and the stopping potential.
<!-- resolucion -->
You can work in eV or in J, but do not mix them: <span class="nw">\(1\ \mathrm{eV} = 1.6\cdot 10^{-19}\ \mathrm{J}\).</span>

\[
\begin{aligned}
f_0 &= \frac{W_0}{h} = \frac{2.3\cdot 1.6\cdot 10^{-19}}{6.63\cdot 10^{-34}} = 5.55\cdot 10^{14}\ \mathrm{Hz}\\
\lambda_0 &= \frac{c}{f_0} = 540\ \mathrm{nm}
\end{aligned}
\]

Photon energy: <span class="nw">\(hc/\lambda = 3.11\)</span> eV. So <span class="nw">\(E_{c,\max} = 3.11 - 2.3 = 0.81\ \mathrm{eV} = 1.29\cdot 10^{-19}\ \mathrm{J}\)</span> and <span class="nw">\(V_f = 0.81\)</span> V.
{{< /resuelto >}}

{{< ampliacion "Atomic spectra and the Bohr model" >}}
Each element emits and absorbs only certain frequencies: its line spectrum is like a fingerprint. In 1913 Bohr explained this by assuming that the electron in an atom can only be in certain orbits, with fixed energies. When it jumps from one to another it emits or absorbs a photon whose energy is the difference between the two levels: <span class="nw">\(hf = E_2 - E_1\).</span> This is also how lasers and fluorescent tubes work.
{{< /ampliacion >}}

## 7.5 Wave-particle duality: de Broglie

{{< margen >}}De Broglie proposed it in his doctoral thesis in 1924. In 1927 Davisson and Germer observed electrons being diffracted by a nickel crystal.{{< /margen >}}

Light behaves as a wave (interference, diffraction) and as a particle (the photoelectric effect). De Broglie proposed that the same is true of matter: every particle with momentum \(p = mv\) has an associated wave of wavelength

{{< margen error >}}Using \(\lambda = c/f\) for an electron. That relation is only for light; for particles, <span class="nw">\(\lambda = h/(mv)\).</span>{{< /margen >}}
{{< margen pau >}}Statement and interpretation: P2, P4, P7, P8 and P20.{{< /margen >}}

{{< formula >}}\lambda = \frac{h}{p} = \frac{h}{m\,v}{{< /formula >}}

This is **de Broglie’s hypothesis**. Wave behaviour only shows up when the wavelength is comparable to the size of the obstacles: for an electron <span class="nw">(\(\lambda \sim 10^{-10}\) m,</span> like the spacing between atoms) it is observed; for a ball, it is not.

{{< margen pau >}}Calculations with de Broglie: P11, P14, P15, P16 and P20.{{< /margen >}}

**In terms of kinetic energy.** Since <span class="nw">\(E_c = p^2/(2m)\),</span> and if the particle is accelerated from rest through a potential difference <span class="nw">\(\Delta V\),</span> <span class="nw">\(E_c = |q|\,\Delta V\):</span>

\[
\lambda = \frac{h}{\sqrt{2\,m\,E_c}} = \frac{h}{\sqrt{2\,m\,|q|\,\Delta V}}
\]

- At the same speed, the lighter particle has the longer <span class="nw">\(\lambda\).</span>
- With the same kinetic energy, \(\lambda\) is inversely proportional to <span class="nw">\(\sqrt{m}\).</span>
- If \(\lambda\) is halved, \(p\) doubles and \(E_c\) is multiplied by four.

{{< resuelto "7.4" "An electron and a ball" >}}
Find the wavelength of an electron accelerated from rest through 100 V and that of a 100 g ball moving at 20 m/s.
<!-- resolucion -->
\[
\begin{aligned}
\lambda_e &= \frac{h}{\sqrt{2\,m_e\,e\,\Delta V}}\\
&= \frac{6.63\cdot 10^{-34}}{\sqrt{2\cdot 9.1\cdot 10^{-31}\cdot 1.6\cdot 10^{-19}\cdot 100}}\\
&= 1.23\cdot 10^{-10}\ \mathrm{m}\\
\lambda_{\text{ball}} &= \frac{h}{m\,v} = \frac{6.63\cdot 10^{-34}}{0.1\cdot 20} = 3.3\cdot 10^{-34}\ \mathrm{m}
\end{aligned}
\]

The electron’s is about the size of an atom and gives diffraction in crystals. The ball’s cannot be observed: classical physics is an excellent approximation for everyday objects.
{{< /resuelto >}}

{{< ampliacion "The electron microscope" >}}
The smallest detail a microscope can show is of the order of the wavelength it uses. With visible light, about 200 nm. Electrons accelerated through thousands of volts have wavelengths of hundredths of a nanometre, which is why the electron microscope can see viruses, proteins and even atoms.
{{< /ampliacion >}}

## 7.6 The uncertainty principle

{{< margen >}}It is not a limitation of measuring instruments: it is a property of nature.{{< /margen >}}

In 1927 Heisenberg showed that the position and the momentum of a particle cannot both be known at the same time with arbitrary precision:

{{< formula >}}\Delta x\,\Delta p \geq \frac{h}{4\pi} \qquad \Delta E\,\Delta t \geq \frac{h}{4\pi}{{< /formula >}}

The better the position is known, the worse the velocity is known, and vice versa. For example, for an electron confined to an atom <span class="nw">(\(\Delta x = 10^{-10}\) m),</span> <span class="nw">\(\Delta v \geq h/(4\pi\,m_e\,\Delta x) = 5.8\cdot 10^5\)</span> m/s, as large as the electron’s own speed: it makes no sense to talk about its path. For a 100 g ball located to within <span class="nw">\(\Delta x = 1\ \mathrm{\mu m}\),</span> <span class="nw">\(\Delta v \geq 5.3\cdot 10^{-28}\)</span> m/s, completely negligible.

**Determinism and probability.** In classical physics, once the position and velocity of a body are known, its future is determined. In quantum physics that is not possible: we can only calculate the **probability** of finding a particle at a given place. The electron does not have a definite orbit but a cloud of probability, the *orbital*.

**Where classical physics holds.** Classical physics is not wrong: it is the limit of relativity when \(v \ll c\) and of quantum physics when \(h\) is negligible compared with the quantities in the problem, as happens with everyday objects.

## 7.7 How to solve a quantum physics problem

{{< margen error >}}Forgetting to convert eV to joules before using \(h\) in J·s, or a voltage to an energy with <span class="nw">\(E = eV\).</span>{{< /margen >}}

**The photoelectric effect.**

- Photon energy: <span class="nw">\(E = hf = hc/\lambda\).</span> There is an effect if \(E > W_0\) (or <span class="nw">\(f > f_0\),</span> or <span class="nw">\(\lambda < \lambda_0\)).</span>
- Energy balance: <span class="nw">\(hf = W_0 + E_{c,\max}\);</span> <span class="nw">\(E_{c,\max} = eV_f = \tfrac12 m v_{\max}^2\).</span>
- With two measurements (two frequencies and two stopping potentials): subtract the equations and solve for <span class="nw">\(h\);</span> then <span class="nw">\(W_0\).</span>
- Questions: always separate “frequency” (energy of each photon) from “intensity” (number of photons).

**De Broglie.**

- <span class="nw">\(\lambda = h/(mv) = h/\sqrt{2mE_c}\).</span> If accelerated from rest: <span class="nw">\(E_c = |q|\,\Delta V\).</span>
- To compare particles, write \(\lambda\) for each and divide; decide what stays the same <span class="nw">(\(v\),</span> \(p\) or <span class="nw">\(E_c\)).</span>
- To stop a charge: <span class="nw">\(|q|\,\Delta V = E_c\).</span> Positive charges are stopped moving towards higher potentials; negative ones, towards lower potentials.

## How the PAU asks it {.pau}

Five of the 20 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, <span class="nw">\(h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}\),</span> <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\),</span> \(e = 1.6\cdot 10^{-19}\) C and <span class="nw">\(m_e = 9.1\cdot 10^{-31}\)</span> kg. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Block D, part a1)" >}}
Photoelectrons are emitted from a metal surface when the minimum frequency of the incident monochromatic radiation corresponds to yellow light. Explain: *i)* what happens if the metal is lit with red light? *ii)* And if the intensity of the yellow monochromatic radiation is increased?
<!-- solucion -->
*i)* Red light has a lower frequency than yellow, which is the threshold: its photons do not have enough energy and there is no emission, however bright it is. *ii)* More photons arrive each second: more electrons are emitted, but with the same maximum kinetic energy, which depends only on the frequency.
{{< /pau >}}

{{< pau n="4" ref="July 2026 · Main exam" apartado="Block D, part a2)" >}}
Discuss whether halving the wavelength associated with an electron doubles its kinetic energy.
<!-- solucion -->
No. From <span class="nw">\(\lambda = h/p\)</span> and <span class="nw">\(E_c = p^2/(2m)\),</span> <span class="nw">\(E_c = h^2/(2m\lambda^2)\).</span> If \(\lambda\) is halved, \(p\) doubles and \(E_c\) is multiplied by four.
{{< /pau >}}

{{< pau n="12" ref="June 2026 · Main exam" apartado="Block D, part b1)" >}}
The cathode of a copper photocell is lit at the same time by two monochromatic radiations of frequencies \(f_1 = 9.6\cdot 10^{14}\) Hz and <span class="nw">\(f_2 = 5.5\cdot 10^{15}\)</span> Hz. If the work function of copper is 4.7 eV: *i)* which of the two radiations produces the photoelectric effect?; *ii)* calculate the maximum speed of the photoelectrons emitted by the radiation that produces it. Explain your answers.
<!-- solucion -->
*i)* <span class="nw">\(h f_1 = 6.36\cdot 10^{-19}\ \mathrm{J} = 3.98\)</span> eV, less than 4.7 eV: no effect. <span class="nw">\(h f_2 = 3.65\cdot 10^{-18}\ \mathrm{J} = 22.8\)</span> eV: only the second one produces the effect. *ii)* <span class="nw">\(E_{c,\max} = h f_2 - W_0\)</span> <span class="nw">\(= 3.65\cdot 10^{-18} - 7.52\cdot 10^{-19}\)</span> <span class="nw">\(= 2.89\cdot 10^{-18}\)</span> J, and <span class="nw">\(v = \sqrt{2E_c/m_e} = 2.52\cdot 10^{6}\)</span> m/s.
{{< /pau >}}

{{< pau n="15" ref="June 2025 · Main exam" apartado="Block D, part b2)" datos="m_p = 1.7\cdot 10^{-27}\ \mathrm{kg}" >}}
A proton and an electron have the same kinetic energy of \(7.2\cdot 10^{-16}\) J. Calculate, giving reasons: *i)* the de Broglie wavelength of each; *ii)* the potential difference needed to stop each of them, explaining whether the potential must increase or decrease in each case.
<!-- solucion -->
*i)* <span class="nw">\(\lambda = h/\sqrt{2mE_c}\):</span> <span class="nw">\(\lambda_p = 4.24\cdot 10^{-13}\)</span> m and <span class="nw">\(\lambda_e = 1.83\cdot 10^{-11}\)</span> m. *ii)* <span class="nw">\(|q|\,\Delta V = E_c\):</span> <span class="nw">\(\Delta V = 7.2\cdot 10^{-16}/1.6\cdot 10^{-19} = 4500\)</span> V for both. The proton, being positive, is stopped by moving towards higher potentials; the electron, towards lower potentials.
{{< /pau >}}

{{< pau n="18" ref="July 2024 · Main exam" apartado="Block D, question D1 b)" >}}
When a metal is lit with light of frequency \(2.5\cdot 10^{15}\) Hz, electrons are emitted with a stopping potential of 7.20 V. It is then lit with light of wavelength \(1.8\cdot 10^{-7}\) m and the potential falls to 3.75 V. Find, giving reasons: *i)* the value of Planck’s constant; *ii)* the work function of the metal.
<!-- solucion -->
The second light has <span class="nw">\(f_2 = c/\lambda = 1.67\cdot 10^{15}\)</span> Hz. *i)* Subtracting <span class="nw">\(hf_1 = W_0 + eV_1\)</span> and <span class="nw">\(hf_2 = W_0 + eV_2\):</span> <span class="nw">\(h = e\,(V_1 - V_2)/(f_1 - f_2) = 6.62\cdot 10^{-34}\)</span> J·s. *ii)* <span class="nw">\(W_0 = hf_1 - eV_1 = 5.04\cdot 10^{-19}\)</span> J.
{{< /pau >}}

All 20 PAU questions, 15 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Special relativity**

\(c\) the same for all observers

\(\gamma = 1/\sqrt{1 - v^2/c^2}\)

\(\Delta t = \gamma\,\Delta t_0\)&emsp;\(L = L_0/\gamma\)&emsp;\(E = mc^2\)

**Photon**

\(E = hf = hc/\lambda\)&emsp;\(h = 6.63\cdot 10^{-34}\ \mathrm{J\,s}\)

\(1\ \mathrm{eV} = 1.6\cdot 10^{-19}\ \mathrm{J}\)

Intensity: number of photons

**Photoelectric effect**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Einstein’s equation</p><p>\(hf = W_0 + E_{c,\max}\)</p><p>\(W_0 = hf_0 = hc/\lambda_0\)&emsp;\(E_{c,\max} = eV_f\)</p></div>

Only if \(f > f_0\) <span class="nw">(\(\lambda < \lambda_0\))</span>

Higher <span class="nw">\(f\):</span> faster electrons; higher intensity: more electrons

\(E_{c,\max}\) against <span class="nw">\(f\):</span> a line of slope \(h\)
<!-- columna -->
**De Broglie**

\(\lambda = \dfrac{h}{mv} = \dfrac{h}{\sqrt{2mE_c}} = \dfrac{h}{\sqrt{2m|q|\Delta V}}\)

Same <span class="nw">\(v\):</span> more mass, shorter \(\lambda\)

Same <span class="nw">\(E_c\):</span> \(\lambda \propto 1/\sqrt m\)

<span class="nw">\(\lambda/2 \Rightarrow E_c \times 4\)</span>

**Uncertainty**

\(\Delta x\,\Delta p \geq h/4\pi\)

Quantum physics is probabilistic; classical physics, deterministic

**Where classical physics holds**

If \(v \ll c\) and if \(\lambda\) and \(h\) are negligible (everyday objects)
{{< /resumen >}}
