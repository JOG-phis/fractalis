---
title: "Tema 6: Cinemática"
description: "Resumen del tema: sistema de referencia, vector de posición, desplazamiento y espacio recorrido, velocidad media e instantánea, MRU y problemas de encuentro, aceleración y MRUA, caída libre, tiro vertical y MCU."
summary: "Posición, desplazamiento, velocidad y aceleración; MRU, MRUA, caída libre, tiro vertical y MCU, con sus ecuaciones y gráficas."
date: 2026-12-02
weight: 60
tema: 6
materia: ["fisica"]
pdf: "apuntes-cinematica.pdf"
tags: ["movimiento", "velocidad", "aceleración", "gráficas de movimiento", "caída libre"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Magnitudes que describen el movimiento

El movimiento es **relativo**: depende de quién lo observe.

{{< caja idea "Sistema de referencia:" >}}
sistema de coordenadas respecto del cual estudiamos el movimiento. Supone la posición del observador.
{{< /caja >}}

{{< figura src="referencia.svg" alt="Sistemas de referencia en una dimensión (una recta con el eje x), en dos (un plano con los ejes x e y) y en tres (el espacio, con los ejes x, y, z)" ancho="560" >}}

{{< figtexto lado="derecha" src="posicion.svg" alt="Vector de posición r desde el origen O hasta el punto P(x, y), con sus componentes x·i y y·j" ancho="220" >}}
El **vector de posición** \(\vec{r}\) va del origen al punto donde está el móvil:

{{< formula >}}\vec{r} = x\,\vec{\imath} + y\,\vec{\jmath}{{< /formula >}}

Su módulo es la distancia al origen: <span class="nw">\(|\vec{r}| = \sqrt{x^2 + y^2}\),</span> en metros. La línea que dibuja el móvil al moverse es la **trayectoria**.
{{< /figtexto >}}

## 2. Desplazamiento y espacio recorrido

{{< figtexto lado="derecha" src="trayectoria.svg" alt="Un móvil va de P0 a Pf por una trayectoria curva: el espacio recorrido Δs se mide sobre la curva y el desplazamiento Δr es el vector que une P0 con Pf" ancho="260" >}}
- **Desplazamiento** <span class="nw">\(\Delta\vec{r} = \vec{r}_f - \vec{r}_0\):</span> vector que une la posición inicial con la final. Solo depende de esos dos puntos.
- **Espacio recorrido** <span class="nw">\(\Delta s\):</span> longitud medida **sobre la trayectoria**. Es un número y nunca es negativo.
{{< /figtexto >}}

{{< caja cuidado "Desplazamiento ≠ espacio recorrido." >}}
solo coinciden si el móvil va en línea recta y sin dar la vuelta. Un atleta que da media vuelta a una pista circular recorre <span class="nw">\(\pi R\),</span> pero se desplaza <span class="nw">\(2R\);</span> si da la vuelta entera, su desplazamiento es **cero**.
{{< /caja >}}

{{< figura src="pista.svg" alt="Media vuelta a una pista circular de radio R: el espacio recorrido es πR (el arco) y el desplazamiento mide 2R (el diámetro)" ancho="220" >}}

## 3. La velocidad

{{< formula >}}\vec{v}_m = \frac{\Delta\vec{r}}{\Delta t}\qquad \text{(m/s)}{{< /formula >}}

La **velocidad media** relaciona el desplazamiento con el tiempo empleado. La **velocidad instantánea** es la velocidad en un momento concreto (la del velocímetro): es la velocidad media en un intervalo de tiempo muy pequeño y siempre es **tangente a la trayectoria**.

{{< figura src="velocidad.svg" alt="Velocidad instantánea en el punto P: vector tangente a la trayectoria; el desplazamiento en intervalos cada vez más cortos se acerca a esa dirección" ancho="300" >}}

{{< caja nota "De km/h a m/s:" >}}
se multiplica por <span class="nw">\(\dfrac{1000}{3600}\),</span> es decir, se divide entre 3,6: \(90\) km/h \(= 25\) m/s.
{{< /caja >}}

## 4. Movimiento rectilíneo uniforme (MRU)

Trayectoria **recta** y velocidad **constante** <span class="nw">(\(a = 0\)):</span> recorre distancias iguales en tiempos iguales.

{{< formula >}}x = x_0 + v \cdot t{{< /formula >}}

{{< figura src="mru.svg" alt="Gráficas del MRU: la gráfica x-t es una recta inclinada que corta el eje en x0 y cuya pendiente es la velocidad; la gráfica v-t es una recta horizontal" ancho="480" >}}

### Problemas de encuentro

{{< figura src="encuentro-esquema.svg" alt="Dos coches en la misma carretera: A sale de x = 0 a +20 m/s y B sale de x = 200 m a −30 m/s; se encuentran en x = 80 m" ancho="500" >}}

1. Elige **un único** sistema de referencia (origen y sentido positivo).
2. Escribe la ecuación de cada móvil: la velocidad es **negativa** si va en sentido contrario. <span class="nw">\(x_A = 20\,t\);</span> <span class="nw">\(x_B = 200 - 30\,t\).</span>
3. **Iguala** las posiciones: \(20\,t = 200 - 30\,t \Rightarrow t = 4\) s.
4. **Sustituye** el tiempo en cualquiera de las dos: \(x = 20 \cdot 4 = 80\) m.

{{< figura src="encuentro-grafica.svg" alt="Gráfica x-t del encuentro: la recta del coche A sube desde 0 y la del coche B baja desde 200; se cortan en t = 4 s y x = 80 m" ancho="340" >}}

## 5. Aceleración y MRUA

{{< formula >}}a = \frac{\Delta v}{\Delta t} = \frac{v_f - v_0}{t_f - t_0}\qquad (\text{m/s}^2){{< /formula >}}

En el **MRUA** la trayectoria es recta y la aceleración es **constante**: la velocidad aumenta (o disminuye) lo mismo cada segundo.

{{< formula >}}v = v_0 + a \cdot t{{< /formula >}}

{{< formula >}}x = x_0 + v_0 \cdot t + \tfrac{1}{2}\, a \cdot t^2{{< /formula >}}

{{< formula >}}v^2 - v_0^2 = 2 \cdot a \cdot \Delta x{{< /formula >}}

La tercera ecuación sirve cuando no se conoce el tiempo. Si el móvil frena, \(a\) tiene el signo contrario a <span class="nw">\(v\).</span>

{{< figura src="mrua.svg" alt="Gráficas del MRUA: la x-t es una parábola, la v-t es una recta inclinada y la a-t es una recta horizontal" ancho="560" >}}

## 6. Caída libre y tiro vertical

Cerca de la superficie de la Tierra, todos los cuerpos caen con la misma aceleración, la de la **gravedad**: \(g = 9{,}8\) m/s², hacia abajo. Con el eje \(y\) positivo hacia arriba, <span class="nw">\(a = -g\).</span>

{{< figtexto lado="derecha" src="vertical.png" alt="Caída libre: una bola se suelta desde la altura h con v0 = 0 y cae cada vez más deprisa. Tiro vertical: sube frenando hasta la altura máxima, donde v = 0, y baja acelerando; la aceleración es siempre g hacia abajo" ancho="300" >}}
**Caída libre** (se suelta, <span class="nw">\(v_0 = 0\)):</span>

\(v = -g \cdot t\)<br>\(y = h - \tfrac{1}{2}\, g \cdot t^2\)

**Tiro vertical** (se lanza hacia arriba con <span class="nw">\(v_0\)):</span>

\(v = v_0 - g \cdot t\)<br>\(y = y_0 + v_0 \cdot t - \tfrac{1}{2}\, g \cdot t^2\)
{{< /figtexto >}}

{{< caja idea "En el tiro vertical:" >}}
en la **altura máxima** la velocidad es cero. El cuerpo tarda lo mismo en subir que en bajar hasta el mismo punto y llega con la misma velocidad con la que salió, pero de signo contrario.
{{< /caja >}}

*Ejemplo:* una pelota lanzada hacia arriba a 20 m/s tarda \(t = 20 / 9{,}8 = 2{,}04\) s en llegar arriba, a \(y = 20 \cdot 2{,}04 - 4{,}9 \cdot 2{,}04^2 = 20{,}4\) m.

## 7. Movimiento circular uniforme (MCU)

Trayectoria **circular** y velocidad de módulo **constante**. Aunque el módulo no cambie, la dirección sí: hay una **aceleración normal** \(a_n\) que apunta al centro.

{{< figtexto src="mcu.svg" alt="MCU: un punto P gira en una circunferencia de radio R; el vector velocidad es tangente y la aceleración normal apunta hacia el centro; φ es el ángulo girado" ancho="230" >}}
- **Periodo** <span class="nw">\(T\):</span> tiempo que tarda en dar una vuelta (s).
- **Frecuencia** <span class="nw">\(f = \dfrac{1}{T}\):</span> vueltas por segundo (Hz).
- **Velocidad angular** <span class="nw">\(\omega = \dfrac{\Delta\varphi}{\Delta t}\),</span> en rad/s. Una vuelta son \(2\pi\) rad, así que <span class="nw">\(\omega = \dfrac{2\pi}{T}\).</span>
{{< /figtexto >}}

| Angular | Lineal | Relación |
| :--- | :--- | :--- |
| Ángulo \(\varphi\) | Espacio \(s\) | \({s = \varphi \cdot R}\) |
| Velocidad angular \(\omega\) | Velocidad \(v\) | \({v = \omega \cdot R}\) |
| — | Aceleración normal \(a_n\) | \({a_n = \omega^2 \cdot R = \dfrac{v^2}{R}}\) |

{{< caja cuidado "¡Cuidado con las rpm!" >}}
para pasar de revoluciones por minuto a rad/s se multiplica por \(2\pi\) y se divide entre 60: \(120\) rpm \(= 4\pi \approx 12{,}57\) rad/s.
{{< /caja >}}

## Resumen

| Movimiento | Aceleración | Ecuaciones |
| :--- | :--- | :--- |
| **MRU** | \({a = 0}\) | \({x = x_0 + v \cdot t}\) |
| **MRUA** | \(a\) constante | \({v = v_0 + a\,t}\)<br>\({x = x_0 + v_0\,t + \tfrac{1}{2}\,a\,t^2}\) |
| **Caída libre y tiro vertical** | \({a = -g}\) | \({v = v_0 - g\,t}\)<br>\({y = y_0 + v_0\,t - \tfrac{1}{2}\,g\,t^2}\) |
| **MCU** | \({a_n = \dfrac{v^2}{R}}\) | \({\varphi = \varphi_0 + \omega\,t}\)<br>\({v = \omega\,R}\) |
