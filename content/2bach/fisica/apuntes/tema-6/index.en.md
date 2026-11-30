---
title: "Topic 6: Light and optics"
description: "Topic 6 of Physics in the 2nd year of Bachillerato: light as an electromagnetic wave, the spectrum, refractive index, reflection and Snell’s law, total internal reflection and optical fibres, dispersion, mirrors and thin lenses, and how it comes up in the PAU in Andalusia."
summary: "Electromagnetic waves, Snell’s law, total internal reflection, dispersion, mirrors and thin lenses, with PAU exam questions."
date: 2026-11-30
weight: 60
tema: 6
materia: ["fisica"]
pdf: "apuntes-luz-optica.pdf"
paginas: 17
tags: ["light", "Snell’s law", "total internal reflection", "mirrors", "thin lenses", "geometrical optics"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "PAU block C"
  pregunta: "Why does a pencil look broken in a glass of water, and how does the internet fit inside a glass thread?"
  texto: "Light is an electromagnetic wave. When it changes medium its speed changes and it bends: that gives us rainbows, optical fibres and every lens, from glasses to telescopes."
  figura: "apertura-en.svg"
  figura_alt: "A ray of white light enters a glass prism and comes out spread into a fan of colours, from red, bent the least, to violet, bent the most."
  figura_pie: "A prism splits white light into colours, because glass bends violet more than red."
  cita:
    texto: "It was at first a very pleasing divertisement, to view the vivid and intense colours produced thereby."
    autor: "Isaac Newton"
    obra: "On his prism, letter of 1672"
  pau:
    n: 96
    unidad: "parts"
    texto: "of Andalusian PAU papers since 2020 are on this topic, the most of any. Thin lenses and Snell’s law come up in almost every paper."
---

{{< katex >}}

## 6.1 The nature of light

{{< margen >}}Newton argued that light is made of corpuscles; Huygens, that it is a wave. Newton’s authority kept the corpuscular idea alive for a century.{{< /margen >}}

What is light? For centuries people argued about whether it was a stream of particles or a wave. Young’s interference experiments (1801) settled it in favour of the wave theory, and Maxwell (1865) showed that light is an **electromagnetic wave**. In 1905 Einstein showed that, when it interacts with matter, light behaves as if it arrived in packets of energy, photons: this is covered in topic 7.

{{< figura src="linea-tiempo-en.svg" clase="ancha" alt="Timeline: 1621, Snell, law of refraction; 1666, Newton, a prism splits white light; 1690, Huygens, light is a wave; 1801, Young, interference confirms the wave; 1865, Maxwell, light is an electromagnetic wave; 1905, Einstein, light comes in packets, photons; 1970, optical fibre, low-loss glass." pie="From the law of refraction to the optical fibre." >}}

### Electromagnetic waves

{{< margen nota "The speed of light" >}}In a vacuum, <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m/s}\).</span> It is the same for all electromagnetic waves.{{< /margen >}}

An electromagnetic wave is made of an electric field and a magnetic field that oscillate perpendicular to each other and to the direction of travel: it is a **transverse wave**. It needs no material medium and in a vacuum it travels at speed <span class="nw">\(c\):</span>

{{< formula >}}c = \lambda\,f \qquad E = E_0\sin(\omega t - kx){{< /formula >}}

{{< figura src="onda-em-en.svg" alt="An electromagnetic wave travelling to the right: the electric field oscillates in a vertical plane and the magnetic field in a horizontal plane, in phase and perpendicular to each other and to the direction of travel." ancho="425" pie="In an electromagnetic wave, \(\vec E\) and \(\vec B\) vibrate in phase, perpendicular to each other and to the direction of travel." >}}

### The electromagnetic spectrum

{{< margen >}}The human eye detects only a very narrow band of the spectrum, between about 400 nm (violet) and 700 nm (red).{{< /margen >}}

All electromagnetic waves are the same in nature; they differ only in their frequency (and wavelength). In order of increasing frequency:

{{< figura src="espectro-en.svg" alt="Band of the electromagnetic spectrum in order of increasing frequency: radio, microwaves, infrared, the narrow visible band between 700 and 400 nanometres, ultraviolet, X-rays and gamma rays." ancho="600" pie="The electromagnetic spectrum. The higher the frequency, the more energy the radiation carries." >}}

| Radiation | Applications |
| :--- | :--- |
| Radio | Radio, television, communications |
| Microwaves | Ovens, mobile phones, wifi, radar |
| Infrared | Remote controls, thermal cameras, heat |
| Visible | Sight, photosynthesis |
| Ultraviolet | Sterilisation, tanning; the ozone layer filters it |
| X-rays | X-ray imaging, studying crystals |
| Gamma | Radiotherapy, sterilising food |

### Light in a medium: refractive index

{{< margen error >}}Thinking that the frequency changes when light passes from one medium to another. It is the wavelength that changes; the frequency is set by the source.{{< /margen >}}
{{< margen pau >}}Speed, frequency and wavelength on changing medium: P5, P6, P9, P11, P12, P15, P21 and P23.{{< /margen >}}

In a material medium light travels more slowly than in a vacuum. The **refractive index** of a medium is

{{< formula >}}n = \frac{c}{v} \geq 1{{< /formula >}}

When light passes from one medium to another, the **frequency does not change**; the speed and the wavelength do: <span class="nw">\(\lambda = \lambda_0/n\),</span> where \(\lambda_0\) is the wavelength in a vacuum. A medium with a higher index is said to be *optically denser*.

{{< resuelto "6.1" "Light in water" >}}
Light of wavelength 600 nm in a vacuum enters water <span class="nw">(\(n = 1.33\)).</span> Find its frequency, its speed and its wavelength in water.
<!-- resolucion -->
\[
\begin{aligned}
f &= \frac{c}{\lambda_0} = \frac{3\cdot 10^8}{6\cdot 10^{-7}} = 5\cdot 10^{14}\ \mathrm{Hz}\\
v &= \frac{c}{n} = 2.26\cdot 10^{8}\ \mathrm{m/s}\\
\lambda &= \frac{\lambda_0}{n} = 451\ \mathrm{nm}
\end{aligned}
\]

The frequency is the same in water as in air.
{{< /resuelto >}}

## 6.2 Reflection and refraction

{{< margen >}}Angles are always measured from the *normal*, the line perpendicular to the surface at the point of incidence.{{< /margen >}}

When light reaches the surface between two media, part of it is reflected and part is refracted. The incident ray, the normal and the reflected and refracted rays all lie in the same plane. The angle of reflection equals the angle of incidence, and refraction obeys **Snell’s law**:

{{< formula >}}\theta_r = \theta_1 \qquad n_1\sin\theta_1 = n_2\sin\theta_2{{< /formula >}}

{{< figura src="snell-en.svg" alt="A ray strikes from above the boundary with a shaded, optically denser medium. The reflected ray leaves at the same angle theta 1 to the normal and the refracted ray bends towards the normal, at a smaller angle theta 2." ancho="254" pie="Reflection and refraction. On entering an optically denser medium, the ray bends towards the normal." >}}

{{< margen error >}}Using the angle to the surface instead of the angle to the normal. If the ray makes 30° with the surface, it makes 60° with the normal.{{< /margen >}}

- If it passes into an **optically denser** medium <span class="nw">(\(n_2 > n_1\),</span> slower), the ray **bends towards the normal**.
- If it passes into a **less dense** medium <span class="nw">(\(n_2 < n_1\),</span> faster), it **bends away from the normal**.

{{< margen pau >}}Snell’s law: P15, P16, P18 and P23.{{< /margen >}}

**Specular and diffuse reflection.** On a polished surface (a mirror), parallel rays are reflected parallel and images form: specular reflection. On a rough surface they are reflected in all directions: diffuse reflection. Thanks to it we can see objects that do not give out light.

{{< resuelto "6.2" "Snell’s law" >}}
A ray passes from air into glass <span class="nw">(\(n = 1.5\))</span> with an angle of incidence of 40°. What angle does the refracted ray make with the normal?
<!-- resolucion -->
\[
\begin{aligned}
\sin\theta_2 &= \frac{n_1\sin\theta_1}{n_2} = \frac{\sin 40^\circ}{1.5} = 0.429\\
\theta_2 &= 25.4^\circ
\end{aligned}
\]

It bends towards the normal, because glass is optically denser than air.
{{< /resuelto >}}

### A parallel-sided slab

{{< margen >}}The emerging ray is shifted sideways relative to the incident ray: the thicker the slab, the larger the shift.{{< /margen >}}
{{< margen pau >}}Parallel-sided slab: P12 and P18.{{< /margen >}}

Passing through a parallel-sided slab, the ray is refracted twice. Since \(n_{\text{air}}\sin\theta_1 = n\sin\theta_2\) at both faces, the ray **emerges parallel to the incident ray**, only shifted. The path inside a slab of thickness \(d\) is \(L = d/\cos\theta_2\) and the time taken to cover it, <span class="nw">\(t = L/v\).</span>

{{< figura src="lamina-en.svg" alt="A ray passes through a shaded parallel-sided slab: it bends towards the normal on entering and away from it on leaving, so it emerges at the same angle theta 1, parallel to the incident ray but shifted." ancho="354" pie="A ray passes through a parallel-sided slab and leaves in the same direction as it entered." >}}

For example, a ray striking a glass slab <span class="nw">(\(n = 1.5\))</span> 5 cm thick at 30° is refracted with <span class="nw">\(\sin\theta_2 = \sin 30^\circ/1.5\),</span> that is, <span class="nw">\(\theta_2 = 19.5^\circ\).</span> It leaves at 30°, parallel to the incident ray, and inside the glass it travels <span class="nw">\(L = 0.05/\cos 19.5^\circ = 5.30\)</span> cm.

## 6.3 Total internal reflection and optical fibres

{{< margen error >}}Saying there is total internal reflection when light passes from air into water. It is only possible when light passes into a *less* dense medium.{{< /margen >}}
{{< margen pau >}}Total internal reflection and critical angle: P5, P6, P8, P9 and P21.{{< /margen >}}

When light passes into a **less dense** medium <span class="nw">(\(n_1 > n_2\)),</span> it bends away from the normal. As the angle of incidence increases, there comes a point where the refracted ray grazes the surface <span class="nw">(\(\theta_2 = 90^\circ\)):</span> this is the **critical angle**. For larger angles there is no refraction: all the light is reflected. This is **total internal reflection**.

{{< formula >}}\begin{aligned}
n_1\sin\theta_L &= n_2\sin 90^\circ\\
\sin\theta_L &= \frac{n_2}{n_1}
\end{aligned}{{< /formula >}}

{{< clave >}}
For total internal reflection, light has to travel from an optically denser medium into a less dense one <span class="nw">(\(n_1 > n_2\)),</span> and the angle of incidence has to be greater than the critical angle.
{{< /clave >}}

{{< figura src="total-en.svg" alt="Three rays leave a source under water. The first, at a small angle, leaves into the air bending away from the normal; the second reaches the surface at the critical angle and leaves grazing it; the third, at a larger angle, is totally reflected back into the water." ancho="370" pie="Rays leaving a source under water. Beyond the critical angle, the light does not get out: it is totally reflected." >}}

For example, for light going from water <span class="nw">(\(n = 1.33\))</span> into air, \(\sin\theta_L = 1/1.33 = 0.752\) and <span class="nw">\(\theta_L = 48.8^\circ\).</span> A diver looking up sees the outside world within a cone of about 49°; outside it, they see the bottom reflected.

{{< margen >}}Pulses of infrared light that encode the information travel along the fibre. Undersea fibres link the continents.{{< /margen >}}

**Optical fibres.** An optical fibre is a very thin thread of glass surrounded by a material with a lower refractive index. Light entering one end strikes the walls at more than the critical angle and is totally reflected again and again, without escaping, even if the fibre bends. Fibres are used in telecommunications (the internet) and in medicine (endoscopes).

{{< figura src="fibra-en.svg" alt="A ray of light zigzags along the inside of a fibre, reflecting off its top and bottom walls." ancho="420" pie="Light travels along the fibre by total internal reflection at its walls." >}}

## 6.4 Dispersion of light

{{< margen >}}In a vacuum all frequencies travel at the same speed <span class="nw">\(c\):</span> a vacuum does not disperse light.{{< /margen >}}

The refractive index of a medium depends slightly on the frequency of the light: in glass and in water it is higher for violet than for red. So, on refraction, each colour is bent through a different angle and white light separates into colours. This is **dispersion**.

- In a **prism**, the light is refracted twice at faces that are not parallel and the colours spread out a lot (opening figure).
- A **rainbow** forms when sunlight is refracted on entering raindrops, reflected inside them and refracted again on leaving.

{{< margen pau >}}Dispersion: P23.{{< /margen >}}

{{< figura src="dispersion-en.svg" alt="A ray of white light enters glass and splits in two: the blue ray bends closer to the normal than the red one." ancho="256" pie="Glass has a higher index for blue than for red: blue is bent more." >}}

{{< ampliacion "Polarisation and Young’s interference" >}}
Since light is a transverse wave, it can be *polarised*: a polarising filter only lets through light whose electric field vibrates in one direction. This is how polarised sunglasses and liquid crystal displays work. In addition, light passing through two very close slits forms alternating bright and dark fringes on a screen: this is the interference Young observed in 1801, which showed that light is a wave.
{{< /ampliacion >}}

## 6.5 Geometrical optics: mirrors

### Basic ideas and sign convention

{{< margen pau >}}Always state the sign convention you are using. One sentence is enough: “DIN convention: light travels from left to right and distances are measured from the lens or mirror”.{{< /margen >}}

Geometrical optics treats light as **rays** travelling in straight lines. An **optical system** (a mirror, a lens) forms an **image** of an object:

- **Real**, if the rays actually meet after the system: it can be caught on a screen.
- **Virtual**, if only their extensions meet: it can be seen, but not projected. The image in a plane mirror and the one seen through a magnifying glass are virtual.

We use the **DIN sign convention**: light travels from left to right; distances are measured from the mirror or lens; they are positive to the right and upwards, and negative to the left and downwards. A real object in front of the system has <span class="nw">\(s < 0\).</span>

{{< figura src="signos-en.svg" alt="Optical axis with the origin O at the system. Light arrives from the left. An object to the left of O has a negative distance s; an image to the right has a positive s prime. Distances upwards are positive." ancho="434" pie="DIN sign convention. The object distance, to the left, is negative." >}}

### The plane mirror

The image in a plane mirror is **virtual, upright, the same size** as the object and symmetrical about the mirror: <span class="nw">\(s' = -\,s\).</span> It is “behind” the mirror, the same distance away as the object is in front, and it swaps left and right.

### Spherical mirrors

{{< margen error >}}Using the lens equation for a mirror. For a mirror the two terms are *added*: <span class="nw">\(1/s' + 1/s = 1/f\).</span>{{< /margen >}}
{{< margen pau >}}Spherical mirrors: P2, P3, P7, P14, P19 and P25.{{< /margen >}}

A **concave** mirror has its reflecting surface facing the object (like the inside of a spoon); a **convex** one, facing outwards. The **focus** \(F\) is at half the radius of curvature, between the mirror and the centre <span class="nw">\(C\):</span>

{{< formula >}}\begin{gathered}
\frac{1}{s'} + \frac{1}{s} = \frac{1}{f} \qquad f = \frac{R}{2}\\
A = \frac{y'}{y} = -\,\frac{s'}{s}
\end{gathered}{{< /formula >}}

With the DIN convention, for a concave mirror \(R\) and \(f\) are negative; for a convex one, positive. If \(A > 0\) the image is upright; if <span class="nw">\(A < 0\),</span> inverted.

**Ray diagrams.** Two of these rays from the top of the object are enough:

- A ray parallel to the axis is reflected through the focus (or as if it came from it, for a convex mirror).
- A ray through the focus (or heading towards it, for a convex mirror) is reflected parallel to the axis.
- A ray through the centre of curvature is reflected back on itself.

{{< figura src="espejo-a-en.svg|espejo-b-en.svg|espejo-c-en.svg" alt="Concave mirror with the object beyond the centre: the image is real, inverted and smaller, between C and F.|Concave mirror with the object between the focus and the mirror: the extensions of the reflected rays form a virtual, upright, larger image behind the mirror.|Convex mirror: the extensions of the rays form a virtual, upright, smaller image behind the mirror." ancho="189|209|210" pie="Images in spherical mirrors. Concave with the object far away: real, inverted and smaller. Concave with the object between the focus and the mirror: virtual, upright and larger (a magnifying mirror). Convex: always virtual, upright and smaller." >}}

{{< resuelto "6.5" "A concave mirror" >}}
A 2 cm object is 60 cm from a concave mirror of radius 40 cm. Find the position and size of the image.
<!-- resolucion -->
DIN convention: <span class="nw">\(s = -60\)</span> cm; concave, \(R = -40\) cm and <span class="nw">\(f = -20\)</span> cm.

\[
\begin{aligned}
\frac{1}{s'} &= \frac{1}{f} - \frac{1}{s} = \frac{1}{-20} - \frac{1}{-60} = -\frac{1}{30}\\
s' &= -30\ \mathrm{cm}\\
A &= -\,\frac{s'}{s} = -\,0.5 \qquad y' = -1\ \mathrm{cm}
\end{aligned}
\]

The image is in front of the mirror (real), inverted and half the size.
{{< /resuelto >}}

## 6.6 Thin lenses

{{< margen >}}The PAU guidelines do not ask for the focal length to be calculated from the radii and the index of the lens.{{< /margen >}}

A lens is a transparent material bounded by two curved surfaces. If it is so thin that its thickness does not matter, it is a **thin lens**.

- **Converging** (thicker in the middle): rays parallel to the axis converge at the **image focus** <span class="nw">\(F'\),</span> on the right. <span class="nw">\(f' > 0\).</span>
- **Diverging** (thinner in the middle): parallel rays spread out as if they came from the image focus <span class="nw">\(F'\),</span> on the left. <span class="nw">\(f' < 0\).</span>

The object focus \(F\) is the same distance away, on the other side of the lens.

{{< margen error >}}Working out the power with \(f'\) in centimetres. The dioptre (D) is m⁻¹: \(f' = 25\) cm gives <span class="nw">\(P = 1/0.25 = 4\)</span> D.{{< /margen >}}
{{< margen pau >}}Lenses: ray diagrams and image features, P1, P2, P4 and P10; calculations, P13, P17, P20, P22 and P24.{{< /margen >}}

{{< formula >}}\begin{gathered}
\frac{1}{s'} - \frac{1}{s} = \frac{1}{f'} \qquad A = \frac{y'}{y} = \frac{s'}{s}\\
P = \frac{1}{f'}
\end{gathered}{{< /formula >}}

**Power** is measured in dioptres (1 D = 1 m⁻¹): positive for converging lenses and negative for diverging ones. If \(s' > 0\) the image is real (to the right of the lens); if <span class="nw">\(s' < 0\),</span> virtual (to the left, on the object side).

**Ray diagrams.**

- A ray parallel to the axis leaves through \(F'\) (converging) or as if it came from \(F'\) (diverging).
- A ray through the centre of the lens is not deviated.
- A ray through \(F\) (or heading towards it, for a diverging lens) leaves parallel to the axis.

{{< figura src="lente-a-en.svg|lente-b-en.svg" alt="Converging lens with the object beyond 2F: the image, to the right of the lens, is real, inverted and smaller.|Converging lens with the object between F and 2F: the image is real, inverted and larger." ancho="284|305" pie="Converging lens with the object beyond \(F\): a real, inverted image. The orange arrow is the image." >}}

{{< figura src="lente-c-en.svg|lente-d-en.svg" alt="Converging lens with the object between F and the lens: the extensions of the rays form a virtual, upright, larger image on the left, as in a magnifying glass.|Diverging lens: the extensions of the rays form a virtual, upright, smaller image to the left of the lens." ancho="242|231" pie="Converging lens with the object between \(F\) and the lens, and a diverging lens: virtual (dashed), upright images." >}}

**Summary of cases.**

| Object | Image |
| :--- | :--- |
| Converging, beyond \(2F\) | Real, inverted, smaller (camera, eye) |
| Converging, at \(2F\) | Real, inverted, same size |
| Converging, between \(2F\) and \(F\) | Real, inverted, larger (projector) |
| Converging, at \(F\) | No image (parallel rays) |
| Converging, between \(F\) and the lens | Virtual, upright, larger (magnifying glass) |
| Diverging, anywhere | Virtual, upright, smaller |

{{< resuelto "6.6" "Converging lens: a real image" >}}
A 2 cm object is 30 cm from a converging lens of focal length 10 cm. Find the position and size of the image, and the power of the lens.
<!-- resolucion -->
\[
\begin{aligned}
\frac{1}{s'} &= \frac{1}{f'} + \frac{1}{s} = \frac{1}{10} + \frac{1}{-30} = \frac{1}{15}\\
s' &= 15\ \mathrm{cm}\\
A &= \frac{s'}{s} = -\,0.5 \qquad y' = -1\ \mathrm{cm}
\end{aligned}
\]

Real, inverted and smaller. <span class="nw">\(P = 1/0.1 = 10\)</span> D.
{{< /resuelto >}}

If the same object is placed 5 cm from the lens, <span class="nw">\(1/s' = 1/10 + 1/(-5)\),</span> so \(s' = -10\) cm and <span class="nw">\(A = (-10)/(-5) = 2\):</span> the image is virtual, upright and twice as large. The lens works as a magnifying glass. With a diverging lens of \(f' = -10\) cm and the object at 20 cm, <span class="nw">\(1/s' = 1/(-10) + 1/(-20)\),</span> \(s' = -6.7\) cm and <span class="nw">\(A = 0.33\):</span> virtual, upright and smaller, as always with a diverging lens.

{{< ampliacion "The eye and optical instruments" >}}
The eye is a converging system that forms a real, inverted image on the retina; the brain “turns it the right way up”. In *short-sightedness* the image of distant objects forms in front of the retina and is corrected with diverging lenses; in *long-sightedness* it forms behind it and is corrected with converging lenses. Cameras and projectors use a converging lens that forms real images; a magnifying glass, a virtual, larger image. Microscopes and telescopes combine two converging systems.
{{< /ampliacion >}}

## 6.7 How to solve an optics problem

**Refraction.**

- A diagram with the surface, the normal and the angles measured from the normal.
- <span class="nw">\(n = c/v\);</span> \(f\) does not change; <span class="nw">\(\lambda = \lambda_0/n\).</span> Snell: <span class="nw">\(n_1\sin\theta_1 = n_2\sin\theta_2\).</span>
- Total internal reflection: only if <span class="nw">\(n_1 > n_2\);</span> <span class="nw">\(\sin\theta_L = n_2/n_1\).</span>
- Several layers (a slab, oil on water): apply Snell at each surface; the refracted angle at one is the incident angle at the next.

{{< margen error >}}Forgetting the sign of <span class="nw">\(s\).</span> A real object in front of the system has a negative <span class="nw">\(s\):</span> if it is 20 cm away, \(s = -20\) cm.{{< /margen >}}

**Mirrors and lenses.**

- Write down the sign convention (DIN) and the data with their signs.
- Lens: \(1/s' - 1/s = 1/f'\) and <span class="nw">\(A = s'/s\).</span> Mirror: <span class="nw">\(1/s' + 1/s = 1/f\),</span> \(f = R/2\) and <span class="nw">\(A = -s'/s\).</span>
- Interpret: \(s'\) (real or virtual), the sign of \(A\) (upright or inverted) and \(|A|\) (larger or smaller).
- Always draw the ray diagram with two rays and check that it agrees with the calculation.
- If you are given the magnification, write \(s'\) in terms of \(s\) and substitute into the equation.

## How the PAU asks it {.pau}

Five of the 25 Andalusian PAU questions in the PDF, with their number (the same as in the “In the PAU” notes) and the exam session. The statements are translated from the exam. Unless stated otherwise, <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\)</span> and <span class="nw">\(n_{\text{air}} = 1\).</span> Try them before opening the answer.

{{< pau n="1" ref="June 2026 · Main exam" apartado="Block C, part a1)" >}}
A luminous object is placed in front of a diverging lens. Draw the ray diagram and explain the features of the image obtained.
<!-- solucion -->
The ray parallel to the axis leaves as if it came from <span class="nw">\(F'\),</span> which for a diverging lens is on the left; the ray through the centre is not deviated. The rays leave spreading out and only their extensions meet, between \(F'\) and the lens: the image is **virtual, upright and smaller** than the object, wherever the object is (as with the diverging lens in the figure).
{{< /pau >}}

{{< pau n="5" ref="July 2025 · Reserve 2" apartado="Block C, part a)" >}}
A beam of monochromatic light triples its wavelength on passing from medium 1 into medium 2. Find, with reasons: *i)* the relation between the speeds and between the refractive indices in the two media; *ii)* whether total internal reflection can occur.
<!-- solucion -->
*i)* The frequency does not change, so <span class="nw">\(v = \lambda f\)</span> triples: <span class="nw">\(v_2 = 3\,v_1\).</span> Since <span class="nw">\(n = c/v\),</span> <span class="nw">\(n_1 = 3\,n_2\).</span> *ii)* Yes: the light passes into a less dense medium. There is total internal reflection if the angle of incidence exceeds the critical angle, <span class="nw">\(\sin\theta_L = n_2/n_1 = 1/3\),</span> <span class="nw">\(\theta_L = 19.5^\circ\).</span>
{{< /pau >}}

{{< pau n="13" ref="June 2026 · Main exam" apartado="Block C, part b1)" >}}
An object 0.2 mm high is to be projected onto a screen with a converging lens. The screen is placed 28 cm to the right of the object. The converging lens is placed between the object and the screen, 3.8 cm from the object. Draw a diagram and find, giving reasons and stating the sign convention used: *i)* the focal length of the lens needed for the image of the object to be in focus on the screen; *ii)* the size of the image formed on the screen.
<!-- solucion -->
DIN convention: \(s = -3.8\) cm and the screen is to the right of the lens, at <span class="nw">\(s' = 28 - 3.8 = 24.2\)</span> cm. *i)* <span class="nw">\(1/f' = 1/s' - 1/s = 1/24.2 + 1/3.8\),</span> so <span class="nw">\(f' = 3.28\)</span> cm. *ii)* <span class="nw">\(A = s'/s = -6.37\):</span> \(y' = -6.37\cdot 0.2 = -1.27\) mm. The image is real and inverted.
{{< /pau >}}

{{< pau n="14" ref="June 2026 · Reserve 2" apartado="Block C, part b1)" >}}
An object is placed 3 m from a convex spherical mirror. The image formed is 1/5 the size of the object. Draw the ray diagram and calculate, stating the sign convention used, where the image forms and the radius of curvature of the mirror.
<!-- solucion -->
DIN convention: \(s = -3\) m. A convex mirror gives a virtual, upright image, so <span class="nw">\(A = +1/5\).</span> From <span class="nw">\(A = -s'/s\):</span> <span class="nw">\(s' = -A\,s = 0.6\)</span> m, behind the mirror (virtual). Then <span class="nw">\(1/f = 1/s' + 1/s = 1/0.6 - 1/3\),</span> <span class="nw">\(f = 0.75\)</span> m and <span class="nw">\(R = 2f = 1.5\)</span> m (positive, convex).
{{< /pau >}}

{{< pau n="16" ref="June 2025 · Main exam" apartado="Block C, part b2)" datos="n_{\text{water}} = 1.33;\quad n_{\text{oil}} = 1.47" >}}
A container holds water with a layer of oil on top. A monochromatic beam of light strikes the oil layer from the air at 50° to the normal. *i)* Draw a diagram of the path of the ray as it is refracted in the different media (air, oil and water). *ii)* Calculate the angles to the normal of the refracted ray in the oil and in the water. *iii)* Calculate the speed of light in water.
<!-- solucion -->
*i)* On entering the oil the ray bends towards the normal; on passing into the water, less dense than the oil, it bends slightly away from it. *ii)* Air to oil: <span class="nw">\(\sin\theta_{\text{oil}} = \sin 50^\circ/1.47\),</span> <span class="nw">\(\theta_{\text{oil}} = 31.4^\circ\).</span> Oil to water: <span class="nw">\(1.47\sin\theta_{\text{oil}} = 1.33\sin\theta_{\text{w}}\),</span> <span class="nw">\(\theta_{\text{w}} = 35.2^\circ\)</span> (the same result as if the ray went straight from air into water). *iii)* <span class="nw">\(v = c/n = 2.26\cdot 10^8\)</span> m/s.
{{< /pau >}}

All 25 PAU questions, 16 more exercises and the answers to all of them are in the topic’s PDF (in Spanish).

## Topic summary

{{< resumen >}}
**Light**

A transverse electromagnetic wave; <span class="nw">\(c = \lambda f = 3\cdot 10^8\)</span> m/s

Spectrum (by <span class="nw">\(f\)):</span> radio < microwaves < IR < visible < UV < X < \(\gamma\)

<span class="nw"><span class="nw">\(n = c/v\);</span></span> on changing medium, same <span class="nw">\(f\);</span> \(\lambda = \lambda_0/n\)

**Reflection and refraction**

\(\theta_r = \theta_1\)&emsp;\(n_1\sin\theta_1 = n_2\sin\theta_2\)

Into a denser medium, it bends towards the normal

Slab: emerges parallel to the incident ray

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Total internal reflection</p><p>Only if \(n_1 > n_2\) and \(\theta > \theta_L\)</p><p>\(\sin\theta_L = n_2/n_1\)</p></div>

Dispersion: \(n\) depends on colour (violet is bent more)
<!-- columna -->
**DIN convention**

Light from left to right; real object: \(s < 0\)

**Mirrors**

\(\dfrac{1}{s'} + \dfrac{1}{s} = \dfrac{1}{f}\)&emsp;\(f = \dfrac{R}{2}\)&emsp;\(A = -\dfrac{s'}{s}\)

Concave \(f < 0\); convex \(f > 0\): image always virtual, upright, smaller

Plane: virtual, upright, same size

**Thin lenses**

\(\dfrac{1}{s'} - \dfrac{1}{s} = \dfrac{1}{f'}\)&emsp;\(A = \dfrac{s'}{s}\)&emsp;\(P = \dfrac{1}{f'}\) (D)

Converging: real and inverted if the object is beyond <span class="nw">\(F\);</span> virtual, upright and larger if it is between \(F\) and the lens

Diverging: always virtual, upright and smaller

<span class="nw">\(s' > 0\):</span> real; <span class="nw">\(A < 0\):</span> inverted
{{< /resumen >}}
