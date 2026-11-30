---
title: "Topic 5: Vibrations and waves"
description: "Topic 5 of Physics in the 2nd year of Bachillerato: simple harmonic motion, the spring, the energy of an oscillator, types and quantities of waves, the equation of a harmonic wave, phase difference, wave phenomena, standing waves and how it comes up in the PAU in Andalusia."
summary: "Simple harmonic motion, the equation of a harmonic wave, wave phenomena and standing waves, with PAU exam questions."
date: 2026-11-30
weight: 50
tema: 5
materia: ["fisica"]
pdf: "apuntes-ondas.pdf"
paginas: 17
tags: ["simple harmonic motion", "waves", "harmonic wave", "standing waves", "wave phenomena"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block C"
  pregunta: "What travels along a rope when you shake it, if every bit of rope goes back to where it was?"
  texto: "A vibration is a motion that repeats itself; a wave is a vibration that travels. Waves carry energy from one place to another without carrying matter: that is how sound, light and earthquakes reach us."
  figura: "apertura-en.svg"
  figura_alt: "A mass hangs from a spring and oscillates up and down between two dashed lines an amplitude A from equilibrium. Attached to the mass, a line draws a sine curve on paper moving to the right; the length of one period is marked."
  figura_pie: "A mass oscillating on a spring draws a sine curve on paper moving past it."
  cita:
    texto: "The wave flees the place where it was created, but the water does not; like the waves the wind makes in a field of wheat: we see the waves run across the field while the wheat stays where it is."
    autor: "Leonardo da Vinci"
    obra: "Notebooks, c. 1500 (own translation)"
  pau:
    n: 52
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic. The equation of a harmonic wave and the oscillating spring are the most common."
---

{{< katex >}}

## 5.1 Simple harmonic motion

{{< margen >}}Galileo noticed, according to tradition in Pisa Cathedral, that a swinging lamp takes the same time for each swing even as the amplitude gets smaller.{{< /margen >}}

A pendulum, a mass hanging from a spring, a guitar string or the atoms in a solid *vibrate*: they move back and forth about an equilibrium position, repeating the motion. The simplest case, and the model for all of them, is **simple harmonic motion** (SHM).

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 1602, Galileo, a pendulum takes the same time for each swing; 1678, Hooke, a spring’s force is proportional to its stretch; 1690, Huygens, every point on a wavefront is a new source; 1747, d’Alembert, equation of the vibrating string; 1801, Young, interference of light; 1842, Doppler, frequency depends on motion; 1887, Hertz produces electromagnetic waves." pie="From the swings of a pendulum to electromagnetic waves." >}}

### The equation of SHM

{{< margen nota "Units" >}}\(A\) in m; \(\omega\) in rad/s; \(\varphi_0\) in rad; \(T\) in s; \(f\) in Hz (s⁻¹).{{< /margen >}}

A body moves with SHM when its position varies with time as a sine or cosine function:

{{< formula >}}x(t) = A\sin(\omega t + \varphi_0) \qquad \omega = 2\pi f = \frac{2\pi}{T}{{< /formula >}}

- **Displacement** <span class="nw">\(x\):</span> position relative to equilibrium. **Amplitude** <span class="nw">\(A\):</span> maximum displacement.
- **Angular frequency** <span class="nw">\(\omega\),</span> **period** \(T\) (time for one complete oscillation) and **frequency** \(f = 1/T\) (oscillations per second).
- **Phase** \(\omega t + \varphi_0\) and **initial phase** <span class="nw">\(\varphi_0\),</span> which is found from the position at <span class="nw">\(t = 0\).</span>

{{< margen error >}}Working out the initial phase with the calculator in degrees. In the equations of SHM and of waves, angles are in radians.{{< /margen >}}

It can also be written with a cosine: <span class="nw">\(x = A\cos(\omega t + \varphi_0')\).</span> If the body is released from one end at <span class="nw">\(t = 0\),</span> the most convenient form is <span class="nw">\(x = A\cos(\omega t)\).</span>

{{< figura src="mas-en.svg" alt="On the left, a mass on a horizontal surface attached to a spring fixed to a wall, with a scale from minus A to plus A and the equilibrium position at x equals 0. On the right, the graph of position against time: a cosine function starting at A, with the period T marked." ancho="495" pie="A mass on a spring oscillating between \(-A\) and \(+A\), and its position against time if released from \(+A\)." >}}

### Velocity and acceleration

{{< margen >}}The acceleration in SHM always points towards equilibrium and is proportional to the distance from it: that is the “signature” of SHM.{{< /margen >}}
{{< margen pau >}}Maximum velocity and acceleration: P7, P12 and P17.{{< /margen >}}

Differentiating the position:

{{< formula >}}\begin{aligned}
v &= \frac{dx}{dt} = A\,\omega\cos(\omega t + \varphi_0)\\
a &= \frac{dv}{dt} = -\,A\,\omega^2\sin(\omega t + \varphi_0) = -\,\omega^2\,x
\end{aligned}{{< /formula >}}

- The velocity is maximum, <span class="nw">\(v_{\max} = A\,\omega\),</span> when passing through equilibrium, and zero at the ends. At any position, <span class="nw">\(v = \pm\,\omega\sqrt{A^2 - x^2}\).</span>
- The acceleration is maximum, <span class="nw">\(a_{\max} = A\,\omega^2\),</span> at the ends, and zero at equilibrium.

### The spring: a harmonic oscillator

{{< margen error >}}Thinking that the period depends on the amplitude. If the mass is pulled further, it takes the same time: it travels further, but faster.{{< /margen >}}
{{< margen pau >}}Springs: P2, P12 and P17.{{< /margen >}}

A mass \(m\) attached to a spring of constant \(k\) feels the force \(F = -\,k\,x\) (Hooke’s law). With Newton’s second law, <span class="nw">\(-k\,x = m\,a = -\,m\,\omega^2 x\),</span> so

{{< formula >}}\omega = \sqrt{\frac{k}{m}} \qquad T = 2\pi\sqrt{\frac{m}{k}}{{< /formula >}}

The period depends on the mass and on the spring, but **not on the amplitude**. The same is true if the spring hangs vertically: the weight only shifts the equilibrium position.

{{< resuelto "5.1" "A mass on a spring" >}}
A 0.5 kg mass attached to a 50 N/m spring is pulled 10 cm from equilibrium and released at <span class="nw">\(t = 0\).</span> Write its position as a function of time and find the period, the maximum velocity and the maximum acceleration.
<!-- resolucion -->
\[
\begin{aligned}
\omega &= \sqrt{\frac{k}{m}} = \sqrt{\frac{50}{0.5}} = 10\ \mathrm{rad/s}\\
T &= \frac{2\pi}{\omega} = 0.628\ \mathrm{s}\\
x(t) &= 0.1\cos(10\,t)\ \ \mathrm{m}
\end{aligned}
\]

With a sine it would be <span class="nw">\(x = 0.1\sin(10t + \pi/2)\):</span> it is the same function. Also, \(v_{\max} = A\,\omega = 0.1\cdot 10 = 1\) m/s and \(a_{\max} = A\,\omega^2 = 0.1\cdot 100 = 10\) m/s².
{{< /resuelto >}}

{{< ampliacion "The simple pendulum" >}}
A mass hanging from a string of length \(L\) and swinging through small angles (less than about 10°) moves, to a very good approximation, with SHM of period <span class="nw">\(T = 2\pi\sqrt{L/g}\).</span> It does not depend on the mass or on the amplitude, as Galileo noticed. That is why for centuries pendulums were used to measure time and to measure <span class="nw">\(g\).</span>
{{< /ampliacion >}}

## 5.2 The energy of simple harmonic motion

The spring force is conservative and its potential energy is <span class="nw">\(E_p = \tfrac12\,k\,x^2\).</span> Without friction, mechanical energy is conserved:

{{< margen error >}}Believing that doubling the amplitude doubles the energy. It goes with the square: it is multiplied by four.{{< /margen >}}
{{< margen pau >}}Energy in SHM: P3 and P5.{{< /margen >}}

{{< formula >}}\begin{aligned}
E_m &= \tfrac12\,m\,v^2 + \tfrac12\,k\,x^2\\
&= \tfrac12\,k\,A^2 = \tfrac12\,m\,\omega^2 A^2
\end{aligned}{{< /formula >}}

At the ends all the energy is potential; at equilibrium, it is all kinetic. The mechanical energy is proportional to the **square of the amplitude**.

{{< figura src="energia-en.svg" alt="Graph of the energies against position, between minus A and plus A: the potential energy is a parabola with its minimum in the middle, the kinetic energy an upside-down parabola with its maximum in the middle, and the mechanical energy a horizontal line of value one half k A squared." ancho="300" pie="The energies of an oscillator against position. The sum of \(E_c\) and \(E_p\) is constant." >}}

For example, for the mass in example 5.1, <span class="nw">\(E_m = \tfrac12\cdot 50\cdot 0.1^2 = 0.25\)</span> J. At 5 cm from equilibrium, \(E_p = \tfrac12\cdot 50\cdot 0.05^2 = 0.0625\) J, so <span class="nw">\(E_c = 0.1875\)</span> J and, from <span class="nw">\(\tfrac12\,m\,v^2 = E_c\),</span> <span class="nw">\(v = 0.866\)</span> m/s.

## 5.3 Waves: types and quantities

{{< margen >}}In a sea wave the water goes up and down in almost the same place: what moves forward is the shape of the wave and its energy.{{< /margen >}}

A **wave** is a disturbance (a vibration) travelling from one point to another. Each point of the medium vibrates about its equilibrium position without moving along with the wave: **waves carry energy, but not matter**.

**By medium.**

- **Mechanical:** they need a material medium (strings, sound, water waves, seismic waves).
- **Electromagnetic:** they are vibrating electric and magnetic fields; they also travel through a vacuum (light, radio, X-rays). They are covered in topic 6.

{{< margen pau >}}Types of waves: P6.{{< /margen >}}

**By direction of vibration.**

- **Transverse:** the points vibrate perpendicular to the direction of travel (a string, light, seismic S waves).
- **Longitudinal:** the points vibrate along the direction of travel, forming compressions and rarefactions (sound, a spring being pushed, seismic P waves).

{{< figura src="tipos-en.svg" alt="Left: a wave on a string; one point vibrates up and down while the wave travels to the right. Right: the coils of a spring form close-packed and spread-out regions; each coil vibrates left and right, along the direction in which the wave travels." ancho="500" pie="A transverse wave on a string and a longitudinal wave on a spring." >}}

### Quantities

{{< margen nota "Wave number" >}}<span class="nw">\(k = 2\pi/\lambda\),</span> in rad/m. It is to space what \(\omega\) is to time.{{< /margen >}}

If the source vibrates with SHM, the wave is **harmonic**. As well as the amplitude <span class="nw">\(A\),</span> the period \(T\) and the frequency \(f\) of the source, we define:

- **Wavelength** <span class="nw">\(\lambda\):</span> the distance between two consecutive points that vibrate in the same way (two crests).
- **Wave speed** <span class="nw">\(v\):</span> the wave moves forward one wavelength in one period,

{{< margen error >}}Thinking that the wave speed depends on the frequency. It depends on the medium; if the frequency changes, \(\lambda\) changes.{{< /margen >}}
{{< margen pau >}}Relations between <span class="nw">\(\lambda\),</span> <span class="nw">\(f\),</span> \(v\) and amplitude: P1, P4 and P7.{{< /margen >}}

{{< formula >}}v = \frac{\lambda}{T} = \lambda\,f = \frac{\omega}{k}{{< /formula >}}

The wave speed depends on the **medium** (the tension in the string, the temperature of the air…), not on the source. The frequency is set by the source.

## 5.4 The equation of a harmonic wave

The displacement of each point \(x\) of the medium at each instant \(t\) is

{{< margen nota "Sign" >}}<span class="nw">\(\omega t - kx\):</span> towards <span class="nw">\(+x\).</span> <span class="nw">\(\omega t + kx\):</span> towards <span class="nw">\(-x\).</span> <span class="nw">\(\sin(kx - \omega t)\)</span> is also valid: the direction is given by the *relative* signs of the two terms.{{< /margen >}}
{{< margen pau >}}Finding quantities from the equation or writing it: P13, P14, P15, P18, P19, P21 and P22.{{< /margen >}}

{{< formula >}}y(x,t) = A\sin(\omega t \mp k x + \varphi_0){{< /formula >}}

with the \(-\) sign if the wave travels in the positive direction of the X axis and the \(+\) sign if it travels in the negative direction. The initial phase \(\varphi_0\) is found from the displacement (and, if needed, the velocity) of the point \(x = 0\) at <span class="nw">\(t = 0\).</span>

### Double periodicity

{{< margen pau >}}Double periodicity: P9.{{< /margen >}}

The equation depends on two variables. If we fix an instant, \(y(x)\) is a “snapshot” of the wave: a sine curve that repeats every <span class="nw">\(\lambda\).</span> If we fix a point, \(y(t)\) is the SHM of that point: it repeats every <span class="nw">\(T\).</span> That is why a harmonic wave is said to be **doubly periodic**.

{{< figura src="doble-en.svg" alt="Left: displacement against position at one instant, a sine curve with the wavelength and the amplitude marked and the wave velocity to the right. Right: the displacement of one point against time, a sine curve with the period marked." ancho="570" pie="The wave repeats in space every \(\lambda\) and, at each point, in time every \(T\)." >}}

### Wave speed and vibration velocity

{{< margen error >}}Mixing up the two velocities. The wave speed is constant; the vibration velocity changes at each point and at each instant.{{< /margen >}}

- The **wave speed** \(v = \omega/k\) is the speed of the wave. It is constant and directed along the X axis.
- The **vibration velocity** is the velocity of each point of the medium: it is found by differentiating with respect to time with \(x\) fixed,

\[
\begin{aligned}
v_y &= \frac{\partial y}{\partial t} = A\,\omega\cos(\omega t \mp kx + \varphi_0)\\
a_y &= -\,\omega^2\,y
\end{aligned}
\]

with <span class="nw">\(v_{y,\max} = A\,\omega\)</span> and <span class="nw">\(a_{y,\max} = A\,\omega^2\).</span> In a transverse wave the vibration is perpendicular to the direction of travel, and the two values can be very different.

### Phase difference

{{< margen >}}Points \(\lambda/4\) apart are in *quadrature*: when one passes through equilibrium, the other is at an end.{{< /margen >}}

Two points a distance \(\Delta x\) apart have, at the same instant, a phase difference <span class="nw">\(\Delta\varphi = k\,\Delta x\):</span>

- **In phase** <span class="nw">(\(\Delta\varphi = 2\pi n\)):</span> they vibrate in the same way. They are a whole number of wavelengths apart, <span class="nw">\(\Delta x = n\,\lambda\).</span>
- **In antiphase** <span class="nw">(\(\Delta\varphi = (2n+1)\pi\)):</span> one is up when the other is down. <span class="nw">\(\Delta x = (2n+1)\,\lambda/2\).</span>

{{< margen pau >}}Phase difference: P14, P15 and P21.{{< /margen >}}

In the same way, one point at two instants \(\Delta t\) apart has <span class="nw">\(\Delta\varphi = \omega\,\Delta t\).</span>

{{< figura src="fase-en.svg" alt="A sine curve with three points: P and Q on two consecutive crests, one wavelength apart, and R in the trough between them, half a wavelength from P." ancho="375" pie="P and Q, one wavelength apart, are in phase. P and R, half a wavelength apart, are in antiphase." >}}

{{< resuelto "5.3" "Reading the equation of a wave" >}}
A wave has the equation \(y(x,t) = 0.05\sin(4\pi t - 2\pi x)\) (SI). Find its amplitude, frequency, wavelength and speed, its direction of travel and the maximum vibration velocity. What is the phase difference between two points 25 cm apart?
<!-- resolucion -->
Compare term by term with <span class="nw">\(A\sin(\omega t - kx + \varphi_0)\):</span> <span class="nw">\(A = 0.05\)</span> m; \(\omega = 4\pi\) rad/s, so \(f = 2\) Hz and \(T = 0.5\) s; \(k = 2\pi\) rad/m, so <span class="nw">\(\lambda = 1\)</span> m.

\[
\begin{aligned}
v &= \frac{\omega}{k} = \frac{4\pi}{2\pi} = 2\ \mathrm{m/s}\ \ \text{(towards $+x$)}\\
v_{y,\max} &= A\,\omega = 0.05\cdot 4\pi = 0.628\ \mathrm{m/s}
\end{aligned}
\]

\(\Delta\varphi = k\,\Delta x = 2\pi\cdot 0.25 = \pi/2\) rad: they are in quadrature.
{{< /resuelto >}}

{{< resuelto "5.4" "Writing the equation of a wave" >}}
A wave of amplitude 2 cm and frequency 10 Hz travels at 5 m/s in the negative direction of the X axis. At <span class="nw">\(t = 0\),</span> the point \(x = 0\) is at equilibrium and moving up. Write its equation.
<!-- resolucion -->
\(\omega = 2\pi f = 20\pi\) rad/s and \(k = \omega/v = 4\pi\) rad/m. Towards <span class="nw">\(-x\),</span> a <span class="nw">\(+\)</span> sign: <span class="nw">\(y = 0.02\sin(20\pi t + 4\pi x + \varphi_0)\).</span> At <span class="nw">\(t = 0\),</span> <span class="nw">\(x = 0\):</span> \(y = 0.02\sin\varphi_0 = 0\) and <span class="nw">\(v_y = 0.02\cdot 20\pi\cos\varphi_0 > 0\),</span> so <span class="nw">\(\varphi_0 = 0\):</span>

\[
y(x,t) = 0.02\sin(20\pi t + 4\pi x)\ \ \mathrm{m}
\]

If the point were at equilibrium and moving down, it would be <span class="nw">\(\varphi_0 = \pi\);</span> if it were at the top, <span class="nw">\(\varphi_0 = \pi/2\).</span>
{{< /resuelto >}}

{{< ampliacion "Energy and intensity of sound" >}}
The energy a wave carries is proportional to the square of its amplitude and of its frequency. The *intensity* is the power passing through each square metre; for a point source it falls off as <span class="nw">\(1/r^2\).</span> The ear detects intensities from \(10^{-12}\) up to about 1 W/m², which is why a logarithmic scale is used, the *decibel*: <span class="nw">\(\beta = 10\log(I/I_0)\),</span> with \(I_0 = 10^{-12}\) W/m². Each extra 10 dB means an intensity ten times larger.
{{< /ampliacion >}}

## 5.5 Wave phenomena

### Huygens’ principle

{{< margen >}}A *wavefront* joins the points that vibrate in phase. *Rays* are perpendicular to the wavefronts and show the direction of travel.{{< /margen >}}

In 1690 Huygens proposed that every point on a wavefront acts as a source of secondary waves, and that the new wavefront is the envelope of all of them. This idea explains reflection, refraction and diffraction.

{{< figura src="huygens-en.svg" alt="Left: five points on a plane wavefront emit semicircular secondary waves; the new front, dashed, is the line that envelops them. Right: plane wavefronts reach a wall with a narrow slit; behind it, circular wavefronts spread out." ancho="405" pie="Huygens’ principle and the diffraction of a plane wave passing through a narrow slit." >}}

### Reflection and refraction

{{< margen error >}}Thinking that the frequency changes when the medium changes. The frequency is set by the source and does not change; the speed and the wavelength change.{{< /margen >}}
{{< margen pau >}}Change of medium: P1.{{< /margen >}}

When a wave reaches the boundary between two media, part of it goes back into the first medium (**reflection**) and part passes into the second (**refraction**).

- The reflected wave has the same speed, frequency and wavelength as the incident wave.
- The refracted wave has the **same frequency**, but a different speed and therefore a different wavelength: <span class="nw">\(\lambda_2/\lambda_1 = v_2/v_1\).</span> If it arrives at an angle, it changes direction.

The laws of reflection and refraction (Snell’s law) are applied to light in topic 6.

{{< figura src="refraccion-en.svg" alt="A wave passes from one medium into another, shaded one. In the second medium the oscillations are closer together: the wavelength is smaller because the speed is lower, and the frequency does not change." ancho="320" pie="On passing into a medium where the wave is slower, the frequency stays the same and the wavelength gets shorter." >}}

### Interference and diffraction

- **Interference:** when two waves meet at a point, their displacements add (the principle of superposition). If they arrive in phase, the amplitude increases (*constructive* interference); if they arrive in antiphase, they cancel out fully or partly (*destructive*).
- **Diffraction:** a wave meeting an obstacle or a slit bends round it and spreads out behind it. The effect is noticeable when the size of the obstacle is **comparable to the wavelength**.

{{< margen >}}Sound <span class="nw">(\(\lambda\)</span> from centimetres to metres) diffracts round doors and corners; light <span class="nw">(\(\lambda \approx 500\ \mathrm{nm}\))</span> does not. That is why we can hear someone round a corner without seeing them.{{< /margen >}}

These two phenomena are typical of waves: particles do not show them. When Young observed interference with light in 1801, he showed that light is a wave.

{{< ampliacion "The Doppler effect" >}}
If the source and the observer move closer together, the observer detects a higher frequency than the one emitted; if they move apart, a lower one. It is the change in pitch of an ambulance siren as it goes past. Using the light from distant galaxies, which arrives shifted towards the red, Hubble discovered that the universe is expanding.
{{< /ampliacion >}}

## 5.6 Standing waves

{{< margen >}}It is not a travelling wave: it does not carry energy from one end to the other. Each point vibrates with its own amplitude.{{< /margen >}}
{{< margen pau >}}Standing waves: P8, P10, P11, P16 and P20.{{< /margen >}}

When two **identical** waves (same amplitude, frequency and wavelength) travel through the same medium in **opposite directions**, they interfere and form a **standing wave**. This happens, for example, on a string with fixed ends, where the wave is reflected again and again. For two waves \(A\sin(\omega t - kx)\) and <span class="nw">\(A\sin(\omega t + kx)\),</span> the resulting wave is

{{< formula >}}y(x,t) = 2A\cos(kx)\sin(\omega t){{< /formula >}}

or, with a different origin or with the waves written another way, <span class="nw">\(y = 2A\sin(kx)\cos(\omega t)\).</span> Each point vibrates with SHM of frequency \(\omega\) and amplitude \(A_r(x) = 2A\,|\sin(kx)|\) (or with a cosine), which **depends on position**.

{{< margen error >}}Taking the amplitude in the standing wave equation as the amplitude of the waves that interfere. That one is <span class="nw">\(2A\):</span> each wave has half of it.{{< /margen >}}

**Nodes and antinodes.**

- **Nodes:** points that never vibrate (zero amplitude).
- **Antinodes:** points that vibrate with maximum amplitude, <span class="nw">\(2A\).</span>
- Two consecutive nodes (or two antinodes) are <span class="nw">\(\lambda/2\)</span> apart; a node and the next antinode, <span class="nw">\(\lambda/4\).</span>

For <span class="nw">\(y = 2A\sin(kx)\cos(\omega t)\),</span> the nodes are where <span class="nw">\(\sin(kx) = 0\):</span> <span class="nw">\(x = n\,\lambda/2\);</span> and the antinodes where <span class="nw">\(|\sin(kx)| = 1\):</span> <span class="nw">\(x = (2n+1)\,\lambda/4\).</span> If the equation has <span class="nw">\(\cos(kx)\),</span> they swap.

{{< figura src="estacionaria-en.svg" alt="Several positions of a string vibrating as a standing wave, drawn on top of each other. Three nodes, marked N, do not move; between them, three antinodes, marked A, vibrate with the maximum amplitude. Between two nodes there is half a wavelength and between a node and an antinode, a quarter." ancho="330" pie="Several “snapshots” of a standing wave. The nodes (N) stay still and the antinodes (A) vibrate with the maximum amplitude." >}}

### A string with fixed ends

The fixed ends have to be nodes, so a whole number of half wavelengths fits on the string <span class="nw">(\(n = 1, 2, 3\ldots\)):</span>

{{< formula >}}L = n\,\frac{\lambda}{2} \qquad f_n = n\,\frac{v}{2L}{{< /formula >}}

The mode with \(n = 1\) is the **fundamental**; the others are the **harmonics**. That is why a guitar string can only vibrate at certain frequencies.

{{< figura src="armonicos-en.svg" alt="Three strings with fixed ends: the first vibrates in a single loop, with L equal to half a wavelength; the second in two loops, with L equal to one wavelength; the third in three loops, with L equal to three half wavelengths." ancho="370" pie="The first three modes of vibration of a string with fixed ends." >}}

{{< resuelto "5.5" "A standing wave" >}}
A string vibrates according to \(y(x,t) = 0.04\sin(2\pi x)\cos(100\pi t)\) (SI). Find the amplitude, wavelength and speed of the waves that form it, and the positions of the nodes and antinodes.
<!-- resolucion -->
Comparing with <span class="nw">\(2A\sin(kx)\cos(\omega t)\):</span> <span class="nw">\(2A = 0.04\),</span> so \(A = 0.02\) m; \(k = 2\pi\) rad/m, <span class="nw">\(\lambda = 1\)</span> m; \(\omega = 100\pi\) rad/s, and <span class="nw">\(v = \omega/k = 50\)</span> m/s.

Nodes: <span class="nw">\(\sin(2\pi x) = 0\),</span> \(x = 0;\ 0.5;\ 1\ldots\) m. Antinodes: \(x = 0.25;\ 0.75\ldots\) m.
{{< /resuelto >}}

{{< ampliacion "Resonance" >}}
Every object has natural frequencies of vibration, like the harmonics of a string. If a periodic force at the same frequency is applied to it, the amplitude grows a great deal: this is *resonance*. It explains why a glass can shatter at a high note, why a swing can be pushed with little effort and why engineers have to calculate the natural frequencies of bridges and buildings.
{{< /ampliacion >}}

## 5.7 How to solve a wave problem

**SHM and springs.**

- <span class="nw">\(\omega = \sqrt{k/m}\),</span> <span class="nw">\(T = 2\pi/\omega\).</span> If released from one end, <span class="nw">\(x = A\cos(\omega t)\).</span>
- <span class="nw">\(v_{\max} = A\omega\),</span> <span class="nw">\(a_{\max} = A\omega^2\),</span> <span class="nw">\(E_m = \tfrac12 kA^2\).</span>
- For values at a given instant, substitute \(t\) with the calculator in **radians**.

{{< margen error >}}Writing the vibration velocity as <span class="nw">\(\omega/k\).</span> That is the wave speed; the vibration velocity is found by differentiating \(y\) with respect to <span class="nw">\(t\).</span>{{< /margen >}}

**Harmonic wave.**

- Compare the equation term by term with <span class="nw">\(A\sin(\omega t \mp kx + \varphi_0)\):</span> <span class="nw">\(A\),</span> <span class="nw">\(\omega\),</span> \(k\) and the direction.
- <span class="nw">\(f = \omega/2\pi\),</span> <span class="nw">\(\lambda = 2\pi/k\),</span> <span class="nw">\(v = \omega/k = \lambda f\).</span>
- To write the equation: work out \(\omega\) and <span class="nw">\(k\),</span> choose the sign for the direction and find \(\varphi_0\) from the conditions at <span class="nw">\(x = 0\),</span> <span class="nw">\(t = 0\).</span>
- Phase difference: <span class="nw">\(\Delta\varphi = k\,\Delta x\).</span> In phase: <span class="nw">\(\Delta x = n\lambda\);</span> in antiphase: <span class="nw">\(\Delta x = (2n+1)\lambda/2\).</span>

**Standing waves.** The amplitude of each wave is half the coefficient; \(\lambda\) and \(v\) are found as for a travelling wave. Nodes and antinodes, by setting \(\sin(kx)\) or \(\cos(kx)\) equal to 0 or to <span class="nw">\(\pm 1\).</span>

**“How does … change?” questions.** Write the formula, decide what stays constant (the medium sets <span class="nw">\(v\);</span> the source sets <span class="nw">\(f\))</span> and compare.

## How the PAU asks it {.pau}

Five of the 22 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Block C, part a2)" >}}
A harmonic wave passes from one medium into another. The wavelength in the second medium is half that in the first. Find, with reasons, the relation between: *i)* the wave speeds in the two media; *ii)* the maximum oscillation velocity in the two media if the amplitude does not change.
<!-- solucion -->
*i)* The frequency is set by the source and does not change when the wave changes medium. Since <span class="nw">\(v = \lambda f\),</span> if \(\lambda_2 = \lambda_1/2\) then <span class="nw">\(v_2 = v_1/2\).</span> *ii)* <span class="nw">\(v_{\max} = A\,\omega = 2\pi f A\):</span> with the same amplitude and the same frequency, it is the same in both media.
{{< /pau >}}

{{< pau n="9" ref="July 2022 · Reserve" apartado="Block C, question C2 a)" >}}
Justify whether the following statements about standing waves are true or false: *i)* The amplitude of oscillation of each point of the medium does not depend on its position. *ii)* The distance between two consecutive nodes is equal to the wavelength.
<!-- solucion -->
*i)* False: in \(y = 2A\sin(kx)\cos(\omega t)\) each point vibrates with amplitude <span class="nw">\(2A\,|\sin(kx)|\),</span> which goes from 0 at the nodes to \(2A\) at the antinodes. *ii)* False: the nodes are where <span class="nw">\(\sin(kx) = 0\),</span> at <span class="nw">\(x = n\,\lambda/2\);</span> two consecutive ones are <span class="nw">\(\lambda/2\)</span> apart.
{{< /pau >}}

{{< pau n="11" ref="June 2026 · Main exam" apartado="Block C, part b2)" >}}
A guitar string vibrates according to the equation:
\[y(x,t) = 0.01\sin(10\pi x)\cos(200\pi t)\ \text{(SI)}\]
*i)* State what type of wave it is. *ii)* Calculate the amplitude and the wave speed of the waves whose superposition produces this wave. *iii)* Find the oscillation velocity of a point on the string at \(x = 10\) cm. Explain your answer.
<!-- solucion -->
*i)* It is a standing wave: the amplitude of each point, <span class="nw">\(0.01\sin(10\pi x)\),</span> depends on its position. *ii)* \(2A = 0.01\) m, so <span class="nw">\(A = 5\cdot 10^{-3}\)</span> m. With \(k = 10\pi\) rad/m and <span class="nw">\(\omega = 200\pi\)</span> rad/s, <span class="nw">\(v = \omega/k = 20\)</span> m/s. *iii)* At <span class="nw">\(x = 0.1\)</span> m, <span class="nw">\(\sin(10\pi\cdot 0.1) = \sin\pi = 0\):</span> it is a node and its oscillation velocity is zero at all times.
{{< /pau >}}

{{< pau n="15" ref="June 2025 · Main exam" apartado="Block C, part b1)" >}}
A transverse harmonic wave of amplitude 0.1 m, frequency 5 Hz and wave speed 0.5 m·s⁻¹ travels along a taut string in the negative direction of the OX axis. Find, giving reasons: *i)* the equation of the wave, given that at \(t = 0\) s and \(x = 0\) m it is at the highest point of its oscillation; *ii)* the phase difference between two points on the string 10 cm apart at the same instant; *iii)* the minimum distance between two points on the string that are in antiphase at the same instant.
<!-- solucion -->
<span class="nw">\(\omega = 2\pi f = 10\pi\)</span> rad/s and \(k = \omega/v = 20\pi\) rad/m <span class="nw">(\(\lambda = 0.1\)</span> m). *i)* Towards <span class="nw">\(-x\),</span> a <span class="nw">\(+\)</span> sign; at the origin at \(t = 0\) it is at the top, so \(\sin\varphi_0 = 1\) and <span class="nw">\(\varphi_0 = \pi/2\):</span> <span class="nw">\(y = 0.1\sin(10\pi t + 20\pi x + \pi/2)\)</span> m. *ii)* <span class="nw">\(\Delta\varphi = k\,\Delta x = 20\pi\cdot 0.1 = 2\pi\)</span> rad: they are in phase (one wavelength apart). *iii)* <span class="nw">\(\lambda/2 = 0.05\)</span> m.
{{< /pau >}}

{{< pau n="17" ref="July 2025 · Reserve 1" apartado="Block C, part b2)" >}}
A 2 kg mass is attached to a spring on a frictionless horizontal surface. The spring is stretched by 5 cm and released at the initial instant \(t = 0\) s, oscillating with a period of 2 s. Find, giving reasons: *i)* the spring constant; *ii)* the expression for the position of the mass as a function of time; *iii)* the maximum acceleration of the oscillation.
<!-- solucion -->
<span class="nw">\(\omega = 2\pi/T = \pi\)</span> rad/s. *i)* <span class="nw">\(k = m\,\omega^2 = 2\pi^2 = 19.7\)</span> N/m. *ii)* It is released from one end: <span class="nw">\(x = 0.05\cos(\pi t)\)</span> m. *iii)* <span class="nw">\(a_{\max} = A\,\omega^2 = 0.05\,\pi^2 = 0.49\)</span> m/s².
{{< /pau >}}

All 22 PAU questions, 15 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Simple harmonic motion**

\(x = A\sin(\omega t + \varphi_0)\)&emsp;\(\omega = 2\pi f = 2\pi/T\)

\(v = A\omega\cos(\ldots)\)&emsp;\(a = -\omega^2 x\)

\(v_{\max} = A\omega\)&emsp;\(a_{\max} = A\omega^2\)

Spring: <span class="nw">\(\omega = \sqrt{k/m}\);</span> \(T\) does not depend on \(A\)

\(E_m = \tfrac12 kA^2 = \tfrac12 m\omega^2 A^2\)

**Waves**

They carry energy, not matter

Transverse and longitudinal

<span class="nw">\(v = \lambda f = \omega/k\);</span> \(v\) depends on the medium, \(f\) on the source

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Harmonic wave</p><p>\(y = A\sin(\omega t \mp kx + \varphi_0)\)</p><p><span class="nw">\(-\):</span> towards <span class="nw">\(+x\);</span> <span class="nw">\(+\):</span> towards \(-x\)</p></div>

<span class="nw">\(v_y = \partial y/\partial t\);</span>&emsp;\(v_{y,\max} = A\omega\)
<!-- columna -->
**Phase**

\(\Delta\varphi = k\,\Delta x\)

In phase: <span class="nw">\(\Delta x = n\lambda\);</span> antiphase: \((2n+1)\lambda/2\)

**Phenomena**

Change of medium: same <span class="nw">\(f\),</span> \(v\) and \(\lambda\) change

Diffraction noticeable if the obstacle \(\sim\lambda\)

Interference: constructive in phase, destructive in antiphase

**Standing waves**

\(y = 2A\sin(kx)\cos(\omega t)\)

Nodes: <span class="nw">\(x = n\lambda/2\);</span> antinodes: \((2n+1)\lambda/4\)

Node to node: <span class="nw">\(\lambda/2\);</span> node to antinode: \(\lambda/4\)

Fixed string: <span class="nw">\(L = n\lambda/2\),</span>&emsp;\(f_n = nv/(2L)\)
{{< /resumen >}}
