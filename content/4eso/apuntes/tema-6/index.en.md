---
title: "Topic 6: Kinematics"
description: "Topic summary: frame of reference, position vector, displacement and distance travelled, average and instantaneous velocity, URM and meeting problems, acceleration and UARM, free fall, vertical throw and UCM."
summary: "Position, displacement, velocity and acceleration; URM, UARM, free fall, vertical throw and UCM, with their equations and graphs."
date: 2026-12-02
weight: 60
tema: 6
materia: ["fisica"]
pdf: "apuntes-cinematica.pdf"
tags: ["motion", "velocity", "acceleration", "motion graphs", "free fall"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Quantities that describe motion

Motion is **relative**: it depends on who is observing it.

{{< caja idea "Frame of reference:" >}}
the coordinate system with respect to which we study the motion. It represents the position of the observer.
{{< /caja >}}

{{< figura src="referencia-en.svg" alt="Frames of reference in one dimension (a line with the x axis), in two (a plane with the x and y axes) and in three (space, with the x, y and z axes)" ancho="560" >}}

{{< figtexto lado="derecha" src="posicion.svg" alt="Position vector r from the origin O to the point P(x, y), with its components x·i and y·j" ancho="220" >}}
The **position vector** \(\vec{r}\) goes from the origin to the point where the moving object is:

{{< formula >}}\vec{r} = x\,\vec{\imath} + y\,\vec{\jmath}{{< /formula >}}

Its magnitude is the distance from the origin: <span class="nw">\(|\vec{r}| = \sqrt{x^2 + y^2}\),</span> in metres. The line the object traces as it moves is its **path** (trajectory).
{{< /figtexto >}}

## 2. Displacement and distance travelled

{{< figtexto lado="derecha" src="trayectoria-en.svg" alt="An object goes from P0 to Pf along a curved path: the distance travelled Δs is measured along the curve and the displacement Δr is the vector joining P0 to Pf" ancho="260" >}}
- **Displacement** <span class="nw">\(\Delta\vec{r} = \vec{r}_f - \vec{r}_0\):</span> the vector joining the initial position to the final one. It only depends on those two points.
- **Distance travelled** <span class="nw">\(\Delta s\):</span> the length measured **along the path**. It is a number and it is never negative.
{{< /figtexto >}}

{{< caja cuidado "Displacement ≠ distance travelled." >}}
they only match if the object moves in a straight line without turning back. An athlete who runs half a lap of a circular track travels <span class="nw">\(\pi R\),</span> but is displaced <span class="nw">\(2R\);</span> after a full lap, the displacement is **zero**.
{{< /caja >}}

{{< figura src="pista-en.svg" alt="Half a lap of a circular track of radius R: the distance travelled is πR (the arc) and the displacement is 2R (the diameter)" ancho="220" >}}

## 3. Velocity

{{< formula >}}\vec{v}_m = \frac{\Delta\vec{r}}{\Delta t}\qquad \text{(m/s)}{{< /formula >}}

**Average velocity** relates the displacement to the time taken. **Instantaneous velocity** is the velocity at a particular moment (the one on the speedometer): it is the average velocity over a very short time interval and it is always **tangent to the path**.

{{< figura src="velocidad-en.svg" alt="Instantaneous velocity at point P: a vector tangent to the path; the displacement over shorter and shorter intervals gets closer to that direction" ancho="300" >}}

{{< caja nota "From km/h to m/s:" >}}
multiply by <span class="nw">\(\dfrac{1000}{3600}\),</span> that is, divide by 3.6: \(90\) km/h \(= 25\) m/s.
{{< /caja >}}

## 4. Uniform rectilinear motion (URM)

A **straight** path and **constant** velocity <span class="nw">(\(a = 0\)):</span> the object covers equal distances in equal times. (In the Spanish PDF: MRU.)

{{< formula >}}x = x_0 + v \cdot t{{< /formula >}}

{{< figura src="mru-en.svg" alt="URM graphs: the x-t graph is a sloping straight line that cuts the axis at x0 and whose slope is the velocity; the v-t graph is a horizontal line" ancho="480" >}}

### Meeting problems

{{< figura src="encuentro-esquema-en.svg" alt="Two cars on the same road: A leaves x = 0 at +20 m/s and B leaves x = 200 m at −30 m/s; they meet at x = 80 m" ancho="500" >}}

1. Choose **a single** frame of reference (origin and positive direction).
2. Write the equation for each object: the velocity is **negative** if it moves in the opposite direction. <span class="nw">\(x_A = 20\,t\);</span> <span class="nw">\(x_B = 200 - 30\,t\).</span>
3. **Set** the positions equal: \(20\,t = 200 - 30\,t \Rightarrow t = 4\) s.
4. **Substitute** the time into either equation: \(x = 20 \cdot 4 = 80\) m.

{{< figura src="encuentro-grafica-en.svg" alt="x-t graph of the meeting: car A's line rises from 0 and car B's falls from 200; they cross at t = 4 s and x = 80 m" ancho="340" >}}

## 5. Acceleration and UARM

{{< formula >}}a = \frac{\Delta v}{\Delta t} = \frac{v_f - v_0}{t_f - t_0}\qquad (\text{m/s}^2){{< /formula >}}

In **uniformly accelerated rectilinear motion** (UARM; MRUA in Spanish) the path is straight and the acceleration is **constant**: the velocity increases (or decreases) by the same amount every second.

{{< formula >}}v = v_0 + a \cdot t{{< /formula >}}

{{< formula >}}x = x_0 + v_0 \cdot t + \tfrac{1}{2}\, a \cdot t^2{{< /formula >}}

{{< formula >}}v^2 - v_0^2 = 2 \cdot a \cdot \Delta x{{< /formula >}}

The third equation is useful when the time is not known. If the object slows down, \(a\) has the opposite sign to <span class="nw">\(v\).</span>

{{< figura src="mrua-en.svg" alt="UARM graphs: x-t is a parabola, v-t is a sloping straight line and a-t is a horizontal line" ancho="560" >}}

## 6. Free fall and vertical throw

Near the Earth's surface, all objects fall with the same acceleration, that of **gravity**: \(g = 9.8\) m/s², downwards. With the \(y\) axis positive upwards, <span class="nw">\(a = -g\).</span>

{{< figtexto lado="derecha" src="vertical-en.png" alt="Free fall: a ball is released from height h with v0 = 0 and falls faster and faster. Vertical throw: it rises, slowing down, to the maximum height, where v = 0, and then falls, speeding up; the acceleration is always g downwards" ancho="300" >}}
**Free fall** (dropped, <span class="nw">\(v_0 = 0\)):</span>

\(v = -g \cdot t\)<br>\(y = h - \tfrac{1}{2}\, g \cdot t^2\)

**Vertical throw** (thrown upwards with <span class="nw">\(v_0\)):</span>

\(v = v_0 - g \cdot t\)<br>\(y = y_0 + v_0 \cdot t - \tfrac{1}{2}\, g \cdot t^2\)
{{< /figtexto >}}

{{< caja idea "In a vertical throw:" >}}
at the **maximum height** the velocity is zero. The object takes the same time to go up as to come back down to the same point, and arrives with the same speed it left with, but with the opposite sign.
{{< /caja >}}

*Example:* a ball thrown upwards at 20 m/s takes \(t = 20 / 9.8 = 2.04\) s to reach the top, at \(y = 20 \cdot 2.04 - 4.9 \cdot 2.04^2 = 20.4\) m.

## 7. Uniform circular motion (UCM)

A **circular** path and a velocity of **constant** magnitude. Although the magnitude does not change, the direction does: there is a **centripetal (normal) acceleration** \(a_n\) pointing towards the centre.

{{< figtexto src="mcu.svg" alt="UCM: a point P turns on a circle of radius R; the velocity vector is tangent and the normal acceleration points towards the centre; φ is the angle turned" ancho="230" >}}
- **Period** <span class="nw">\(T\):</span> time taken to complete one turn (s).
- **Frequency** <span class="nw">\(f = \dfrac{1}{T}\):</span> turns per second (Hz).
- **Angular velocity** <span class="nw">\(\omega = \dfrac{\Delta\varphi}{\Delta t}\),</span> in rad/s. One turn is \(2\pi\) rad, so <span class="nw">\(\omega = \dfrac{2\pi}{T}\).</span>
{{< /figtexto >}}

| Angular | Linear | Relation |
| :--- | :--- | :--- |
| Angle \(\varphi\) | Distance \(s\) | \({s = \varphi \cdot R}\) |
| Angular velocity \(\omega\) | Speed \(v\) | \({v = \omega \cdot R}\) |
| — | Normal acceleration \(a_n\) | \({a_n = \omega^2 \cdot R = \dfrac{v^2}{R}}\) |

{{< caja cuidado "Careful with rpm!" >}}
to convert revolutions per minute to rad/s, multiply by \(2\pi\) and divide by 60: \(120\) rpm \(= 4\pi \approx 12.57\) rad/s.
{{< /caja >}}

## Summary

| Motion | Acceleration | Equations |
| :--- | :--- | :--- |
| **URM** | \({a = 0}\) | \({x = x_0 + v \cdot t}\) |
| **UARM** | \(a\) constant | \({v = v_0 + a\,t}\)<br>\({x = x_0 + v_0\,t + \tfrac{1}{2}\,a\,t^2}\) |
| **Free fall and vertical throw** | \({a = -g}\) | \({v = v_0 - g\,t}\)<br>\({y = y_0 + v_0\,t - \tfrac{1}{2}\,g\,t^2}\) |
| **UCM** | \({a_n = \dfrac{v^2}{R}}\) | \({\varphi = \varphi_0 + \omega\,t}\)<br>\({v = \omega\,R}\) |
