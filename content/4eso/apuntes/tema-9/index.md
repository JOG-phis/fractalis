---
title: "Tema 9: La energía"
description: "Resumen del tema: energía y su conservación, energía cinética, potencial y mecánica, energía potencial elástica, trabajo, potencia, efectos del calor (calor específico, calor latente y dilatación) y máquinas térmicas."
summary: "Energía mecánica y su conservación, trabajo, potencia, calor, dilatación y rendimiento de las máquinas térmicas."
date: 2026-12-02
weight: 90
tema: 9
materia: ["fisica"]
pdf: "apuntes-energia.pdf"
tags: ["energía mecánica", "trabajo", "potencia", "calor", "máquinas térmicas"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. La energía y su conservación

{{< caja idea "Energía:" >}}
capacidad de un sistema para realizar un trabajo. En el SI se mide en **julios** (J); también se usa la caloría: 1 cal = 4,18 J.
{{< /caja >}}

{{< caja idea "Principio de conservación de la energía:" >}}
la energía no se crea ni se destruye, solo se **transforma**. En un sistema aislado, la energía total permanece constante.
{{< /caja >}}

## 2. Energía mecánica

| Energía | Depende de… | Fórmula |
| :--- | :--- | :--- |
| **Cinética** | la velocidad | \({E_c = \tfrac{1}{2}\, m\, v^2}\) |
| **Potencial gravitatoria** | la altura | \({E_p = m\, g\, h}\) |
| **Potencial elástica** | la deformación de un muelle | \({E_{pe} = \tfrac{1}{2}\, k\, x^2}\) |
| **Mecánica** | — | \({E_m = E_c + E_p}\) |

{{< caja idea "Conservación de la energía mecánica:" >}}
si no actúan fuerzas no conservativas (como el rozamiento), la energía mecánica se conserva: <span class="nw">\(E_{m,\,\text{inicial}} = E_{m,\,\text{final}}\).</span> La energía cinética y la potencial se van transformando una en otra.
{{< /caja >}}

{{< figura src="montana.svg" alt="Una vagoneta en una montaña rusa: en A, arriba del todo, Ep es máxima y Ec = 0; en B, abajo, Ep es mínima y Ec máxima; en C tiene parte de Ep y parte de Ec; la energía mecánica es constante" ancho="520" >}}

Con **rozamiento**, parte de la energía mecánica se transforma en calor y la energía mecánica disminuye (aunque la energía total se conserva).

{{< figtexto lado="derecha" src="resorte.svg" alt="Un bloque unido a un muelle: en la posición de equilibrio y con el muelle estirado una distancia x" ancho="260" >}}
La **energía potencial elástica** la almacena un muelle estirado o comprimido una distancia <span class="nw">\(x\).</span> La constante elástica \(k\) (N/m) indica lo rígido que es el muelle.
{{< /figtexto >}}

## 3. El trabajo

Una fuerza realiza **trabajo** cuando desplaza su punto de aplicación:

{{< formula >}}W = F \cdot d \cdot \cos\theta\qquad (\text{J}){{< /formula >}}

donde \(\theta\) es el ángulo entre la fuerza y el desplazamiento.

{{< figura src="trabajo.svg" alt="Un bloque se desplaza una distancia d mientras una fuerza F tira de él formando un ángulo θ con la horizontal" ancho="380" >}}

{{< figura src="signos.svg" alt="(a) Fuerza en el sentido del desplazamiento: W > 0. (b) Rozamiento en sentido contrario: W < 0. (c) Fuerza perpendicular al desplazamiento: W = 0" ancho="540" >}}

- \(W > 0\) si <span class="nw">\(\theta < 90^\circ\):</span> la fuerza ayuda al movimiento.
- \(W < 0\) si <span class="nw">\(\theta > 90^\circ\):</span> la fuerza se opone, como el rozamiento.
- \(W = 0\) si la fuerza es perpendicular al desplazamiento o si no hay desplazamiento.

{{< caja nota "Trabajo y energía:" >}}
todo trabajo supone una variación de energía: <span class="nw">\(W = \Delta E = E_f - E_i\).</span> El trabajo es energía que se transfiere de un cuerpo a otro.
{{< /caja >}}

## 4. La potencia

Mide la **rapidez** con la que se realiza un trabajo:

{{< formula >}}P = \frac{W}{\Delta t} = F \cdot v \cdot \cos\theta{{< /formula >}}

Se mide en **vatios**: 1 W = 1 J/s. También se usan el kilovatio (kW) y el caballo de vapor: 1 CV ≈ 735,5 W.

{{< caja cuidado "¡Cuidado! El kWh es energía, no potencia." >}}
1 kWh es la energía que consume un aparato de 1 kW en una hora: \(1\ \text{kWh} = 1000\ \text{W} \cdot 3600\ \text{s} = 3{,}6 \cdot 10^6\) J.
{{< /caja >}}

## 5. Efectos del calor

El **calor** <span class="nw">(\(Q\))</span> es energía que pasa de un cuerpo caliente a otro más frío. Al recibirlo, un cuerpo puede:

- **Cambiar su temperatura:** <span class="nw">\(Q = m \cdot c \cdot \Delta T\).</span> El **calor específico** \(c\) es la energía que hay que dar a 1 kg para que suba 1 K: agua 4186, aluminio 900 y hierro 450 J/(kg·K).
- **Cambiar de estado,** a temperatura constante: <span class="nw">\(Q = m \cdot L\),</span> con \(L\) el **calor latente** (J/kg) de fusión o de vaporización.

{{< figura src="calentamiento.svg" alt="Curva de calentamiento del agua: la temperatura sube en el sólido, se mantiene a 0 °C durante la fusión, sube en el líquido, se mantiene a 100 °C durante la vaporización y vuelve a subir en el gas" ancho="500" >}}

- **Dilatarse:** casi todos los cuerpos aumentan de tamaño al calentarse.

{{< figtexto lado="derecha" src="dilatacion.svg" alt="Una barra de longitud L0 a la temperatura T0 se alarga ΔL al calentarse a una temperatura T mayor" ancho="280" >}}
{{< formula >}}\Delta L = L_0 \cdot \alpha \cdot \Delta T{{< /formula >}}

\(\alpha\) es el coeficiente de dilatación lineal (K⁻¹). Para superficies, \(\Delta A = A_0\, \beta\, \Delta T\) con <span class="nw">\(\beta \approx 2\alpha\);</span> para volúmenes, \(\Delta V = V_0\, \gamma\, \Delta T\) con <span class="nw">\(\gamma \approx 3\alpha\).</span>
{{< /figtexto >}}

## 6. Máquinas térmicas

{{< figtexto src="maquina.svg" alt="Esquema de una máquina térmica: recibe el calor Qc del foco caliente, realiza un trabajo W = Qc − Qf y cede el calor Qf al foco frío" ancho="200" >}}
Transforman parte del calor \(Q_c\) que reciben del **foco caliente** en **trabajo** \(W\) y ceden el resto, <span class="nw">\(Q_f\),</span> al **foco frío**: <span class="nw">\(W = Q_c - Q_f\).</span> Son ejemplos los motores de los coches y las centrales térmicas.
{{< /figtexto >}}

{{< formula >}}\eta = \frac{W}{Q_c} = 1 - \frac{Q_f}{Q_c}{{< /formula >}}

El rendimiento nunca llega al 100 %. Su límite teórico lo da el **ciclo de Carnot**, con las temperaturas en kelvin:

{{< formula >}}\eta_{\text{máx}} = 1 - \frac{T_f}{T_c}{{< /formula >}}

*Ejemplo:* una máquina que absorbe 2000 J y cede 1200 J realiza \(W = 800\) J de trabajo; su rendimiento es <span class="nw">\(\eta = 800 / 2000 = 0{,}4\),</span> un 40 %.
