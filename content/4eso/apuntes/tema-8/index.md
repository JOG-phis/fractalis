---
title: "Tema 8: Fluidos"
description: "Resumen del tema: la presión, el principio de Pascal y la prensa hidráulica, la presión hidrostática, la paradoja hidrostática y los vasos comunicantes, el principio de Arquímedes, el peso aparente y la flotación."
summary: "Presión, principio de Pascal, presión hidrostática, vasos comunicantes y principio de Arquímedes."
date: 2026-12-02
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-fluidos.pdf"
tags: ["presión", "principio de pascal", "presión hidrostática", "principio de arquímedes", "flotación"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. La presión

{{< caja idea "Presión:" >}}
fuerza ejercida **perpendicularmente** por unidad de área.
{{< /caja >}}

{{< formula >}}P = \frac{F}{A}{{< /formula >}}

En el SI se mide en **pascales**: 1 Pa = 1 N/m². La misma fuerza produce **más presión cuanto menor es la superficie**: por eso un cuchillo afilado corta y unas raquetas de nieve evitan que nos hundamos.

## 2. El principio de Pascal

{{< caja idea "Principio de Pascal:" >}}
la presión ejercida en un punto de un fluido incompresible y en reposo se transmite **con igual intensidad** en todas las direcciones y a todos los puntos del fluido.
{{< /caja >}}

{{< figtexto lado="derecha" src="prensa.svg" alt="Prensa hidráulica: una fuerza pequeña F1 sobre el émbolo de área A1 crea una presión p que se transmite al émbolo grande de área A2, que sube con una fuerza F2 mayor" ancho="260" >}}
En la **prensa hidráulica**, la presión es la misma en los dos émbolos:

{{< formula >}}\frac{F_1}{A_1} = \frac{F_2}{A_2}{{< /formula >}}

Si <span class="nw">\(A_2 > A_1\),</span> entonces <span class="nw">\(F_2 > F_1\):</span> con una fuerza pequeña se levanta un peso grande. Se usa en los gatos de los coches, los frenos hidráulicos y las excavadoras.
{{< /figtexto >}}

## 3. La presión hidrostática

Es la presión que ejerce un fluido **en reposo** sobre cualquier punto de su interior o sobre las paredes del recipiente.

{{< formula >}}P = \rho \cdot g \cdot h{{< /formula >}}

con \(\rho\) la densidad del fluido (kg/m³), \(g = 9{,}8\) m/s² y \(h\) la **profundidad** (m).

{{< figura src="cubo.svg" alt="Cubo sumergido en un líquido: la presión aumenta con la profundidad, así que las flechas de la cara inferior son más largas que las de la superior; las de los lados se compensan" ancho="460" >}}

- La presión **aumenta con la profundidad** y actúa en **todas las direcciones**.
- Por eso la fuerza que el fluido hace sobre la cara de abajo de un cuerpo sumergido es mayor que sobre la de arriba: de ahí sale el **empuje**.

{{< caja nota "Paradoja hidrostática y vasos comunicantes:" >}}
la presión **no depende de la forma del recipiente**, solo de la profundidad. Por eso, en recipientes comunicados, el líquido alcanza **el mismo nivel** en todos.
{{< /caja >}}

{{< figura src="vasos.svg" alt="Vasos comunicantes de formas muy distintas unidos por la base: el líquido llega a la misma altura en todos" ancho="420" >}}

## 4. El principio de Arquímedes

{{< caja idea "Principio de Arquímedes:" >}}
todo cuerpo sumergido total o parcialmente en un fluido recibe un **empuje** vertical hacia arriba igual al **peso del fluido desalojado**.
{{< /caja >}}

{{< formula >}}E = \rho_{\text{fluido}} \cdot g \cdot V_{\text{sumergido}}{{< /formula >}}

Dentro del fluido, el cuerpo parece pesar menos. Su **peso aparente** es:

{{< formula >}}P_a = P - E{{< /formula >}}

{{< figura src="peso-aparente.png" alt="Una bola se sumerge en un recipiente con agua: el nivel sube porque desaloja un volumen de agua igual al suyo; el empuje E hacia arriba es igual al peso de ese fluido y el peso aparente es menor que el real" ancho="480" >}}

Según cómo sean el peso \(P\) y el empuje <span class="nw">\(E\):</span>

{{< figura src="casos.png" alt="Tres casos: si el empuje es menor que el peso, el cuerpo se hunde; si es igual, queda en equilibrio dentro del fluido; si es mayor, sube y flota con una parte fuera" pie="Casos del principio de Arquímedes (a partir de una imagen de Fisicalab)." ancho="520" >}}

| Caso | Qué ocurre | Ejemplo |
| :--- | :--- | :--- |
| \({P > E}\) | Se **hunde**: \({\rho_{\text{cuerpo}} > \rho_{\text{fluido}}}\) | Una piedra en el agua |
| \({P = E}\) | Queda en **equilibrio** dentro del fluido: \({\rho_{\text{cuerpo}} = \rho_{\text{fluido}}}\) | Un submarino, un pez |
| \({P < E}\) | **Sube** y flota: \({\rho_{\text{cuerpo}} < \rho_{\text{fluido}}}\) | Un globo de helio en el aire |

{{< caja cuidado >}}
cuando un cuerpo **flota** en la superficie, solo está sumergida una parte: el empuje de esa parte iguala al peso del cuerpo, <span class="nw">\(E = P\).</span>
{{< /caja >}}
