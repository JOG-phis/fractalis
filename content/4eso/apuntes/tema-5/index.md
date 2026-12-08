---
title: "Tema 5: Reacciones químicas"
description: "Resumen del tema: cambios físicos y químicos, teoría de colisiones, ajuste de ecuaciones, energía de activación, reacciones exotérmicas y endotérmicas, velocidad de reacción, el mol, cálculos estequiométricos, reactivo limitante y tipos de reacciones."
summary: "Teoría de colisiones, ajuste de ecuaciones, energía y velocidad de reacción, el mol, estequiometría y tipos de reacciones."
date: 2026-12-02
weight: 50
tema: 5
materia: ["quimica"]
pdf: "apuntes-reacciones-quimicas.pdf"
tags: ["teoría de colisiones", "ajuste de ecuaciones", "velocidad de reacción", "mol", "estequiometría"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. ¿Cómo se produce una reacción química?

En un **cambio físico** no cambia la composición de la materia; en un **cambio químico** (una reacción) unas sustancias, los **reactivos**, se transforman en otras, los **productos**. Lo notamos porque se desprende un gas, cambia el color, se forma un sólido o se desprende calor o luz.

{{< caja idea "Teoría de colisiones:" >}}
para que haya reacción, las partículas de los reactivos tienen que **chocar** con **energía suficiente** y con la **orientación adecuada** (choques eficaces). Entonces se rompen unos enlaces y se forman otros: los átomos se reorganizan, pero no se crean ni se destruyen.
{{< /caja >}}

{{< figura src="colisiones.png" alt="Choque eficaz entre H2 y Cl2: las moléculas chocan con energía suficiente y buena orientación, forman un complejo activado y dan dos moléculas de HCl. Choque no eficaz: chocan con poca energía o mala orientación y rebotan" ancho="400" >}}

## 2. La ecuación química y su ajuste

Una **ecuación química** representa la reacción con fórmulas: reactivos a la izquierda y productos a la derecha. El estado de cada sustancia se indica entre paréntesis: (s), (l), (g) o (ac).

{{< caja idea "Ley de conservación de la masa (Lavoisier):" >}}
en una reacción química, la masa de los reactivos es igual a la masa de los productos.
{{< /caja >}}

**Ajustar** una ecuación es poner **coeficientes** delante de las fórmulas para que haya el mismo número de átomos de cada elemento a los dos lados.

{{< figura src="ajuste-agua.png" alt="Ajuste de la formación del agua: 2 H2 + O2 da 2 H2O; hay 4 átomos de H y 2 de O a cada lado" ancho="300" >}}

{{< caja cuidado "¡Cuidado! Nunca cambies los subíndices." >}}
cambiarías la sustancia: \(\ce{H2O}\) es agua, pero \(\ce{H2O2}\) es agua oxigenada. Solo se cambian los coeficientes.
{{< /caja >}}

**Por tanteo:** primero los metales, luego los no metales, después el H y por último el O. Si queda un coeficiente fraccionario, se multiplica todo por 2:

\[\begin{aligned}&\ce{C2H6 + 7/2 O2 -> 2 CO2 + 3 H2O}\\ &\ce{2 C2H6 + 7 O2 -> 4 CO2 + 6 H2O}\end{aligned}\]

## 3. Energía y velocidad de las reacciones

{{< figtexto lado="derecha" src="activacion.png" alt="Diagrama de energía: los reactivos tienen que superar una barrera, la energía de activación Ea, para llegar al complejo activado y formar los productos" ancho="270" >}}
{{< caja idea "Energía de activación (\(E_a\)):" >}}
energía mínima que necesitan los reactivos para que un choque sea eficaz. Es la «barrera» que hay que superar.
{{< /caja >}}
{{< /figtexto >}}

El **calor de reacción** <span class="nw">(\(\Delta H\))</span> es la energía que se libera o se absorbe:

- **Exotérmica** <span class="nw">(\(\Delta H < 0\)):</span> libera calor; los productos tienen menos energía que los reactivos. *Ejemplo:* las combustiones.
- **Endotérmica** <span class="nw">(\(\Delta H > 0\)):</span> absorbe calor; los productos tienen más energía. *Ejemplo:* la fotosíntesis.

{{< figura src="entalpia.svg" alt="Diagramas de energía: en la reacción exotérmica los productos quedan por debajo de los reactivos (ΔH < 0); en la endotérmica, por encima (ΔH > 0)" ancho="620" >}}

La **velocidad de reacción** es la cantidad de reactivo que se transforma (o de producto que se forma) por unidad de tiempo. Aumenta con:

{{< figura src="concentracion.svg|superficie.svg|temperatura.svg|catalizador.svg" alt="Más partículas en el mismo volumen: más choques|Un trozo entero frente a uno triturado: el polvo tiene más superficie|A temperatura alta las partículas se mueven más deprisa|El catalizador rebaja la energía de activación" ancho="150|150|150|140" rotulos="**Concentración**<br>más choques|**Superficie de contacto**<br>sólidos triturados|**Temperatura**<br>choques más rápidos y eficaces|**Catalizador**<br>menor \(E_a\)" >}}

## 4. El mol

{{< caja idea "Mol:" >}}
cantidad de sustancia que contiene \(N_A = 6{,}022 \cdot 10^{23}\) partículas (átomos, moléculas o iones). Es el **número de Avogadro**.
{{< /caja >}}

La **masa molar** <span class="nw">(\(M\))</span> es la masa de un mol, en g/mol. Coincide con la masa atómica o molecular: \(M(\ce{H2O}) = 2 \cdot 1 + 16 = 18\) g/mol.

{{< figura src="mapa-mol.svg" alt="El mol como puente: de masa a moles se divide entre M; de partículas a moles, entre NA; de volumen de gas a moles, entre Vm; de volumen de disolución a moles se multiplica por c" ancho="420" >}}

| Dato | Moles |
| :--- | :--- |
| **Masa** \(m\) (g) | \({n = \dfrac{m}{M}}\) |
| **Partículas** \(N\) | \({n = \dfrac{N}{N_A}}\) |
| **Volumen de un gas** \(V\) (L) | <span class="nw">\({n = \dfrac{V}{V_m}}\),</span> con \({V_m = 22{,}4}\) L/mol en condiciones normales (0 °C y 1 atm) |
| **Volumen de disolución** \(V\) (L) | <span class="nw">\({n = c \cdot V}\),</span> con la concentración \(c\) en mol/L (M) |

La **ley de Proust** dice que los elementos se combinan siempre en una proporción de masa fija: por eso cada compuesto tiene una fórmula fija.

## 5. Cálculos estequiométricos

Los **coeficientes** de la ecuación ajustada indican la proporción en **moles** (y, en los gases, en volumen): en <span class="nw">\(\ce{2 H2 + O2 -> 2 H2O}\),</span> 2 mol de \(\ce{H2}\) reaccionan con 1 mol de \(\ce{O2}\) y dan 2 mol de agua.

{{< figura src="camino.svg" alt="Pasos de un problema: el dato (masa, volumen de gas, volumen de disolución o partículas de A) se pasa a moles de A; con la relación estequiométrica se pasa a moles de B; y de moles de B a lo que se pide" ancho="620" >}}

{{< caja nota "Pasos:" >}}
ajusta la ecuación. **1.** Pasa el dato a moles. **2.** Aplica la relación estequiométrica (los coeficientes). **3.** Pasa a la magnitud pedida. Y comprueba si el resultado tiene sentido.
{{< /caja >}}

- **Riqueza o pureza:** porcentaje de sustancia pura en una muestra. Solo reacciona la parte pura.
- **Rendimiento:** <span class="nw">\(\dfrac{\text{cantidad obtenida}}{\text{cantidad teórica}} \cdot 100\).</span> Casi nunca llega al 100 %.

{{< caja idea "Reactivo limitante:" >}}
el que se acaba primero; los cálculos se hacen a partir de él. El otro es el **reactivo en exceso**: sobra una parte. Se encuentra comparando cuánto se necesita de cada reactivo con cuánto se tiene.
{{< /caja >}}

{{< figura src="limitante.png" alt="Antes: 6 moléculas de N2 y 2 de O2. Después: se forman 4 moléculas de NO y sobran 4 de N2; el O2 es el reactivo limitante" ancho="420" >}}

## 6. Tipos de reacciones químicas

- **Síntesis,** <span class="nw">\(\ce{A + B -> AB}\):</span> \(\ce{C + O2 -> CO2}\)
- **Descomposición,** <span class="nw">\(\ce{AB -> A + B}\):</span> \(\ce{2 H2O -> 2 H2 + O2}\)
- **Desplazamiento,** <span class="nw">\(\ce{A + BC -> AC + B}\):</span> \(\ce{Zn + 2 HCl -> ZnCl2 + H2}\)
- **Doble desplazamiento,** <span class="nw">\(\ce{AB + CD -> AD + CB}\):</span> \(\ce{Pb(NO3)2 + 2 KI -> PbI2 + 2 KNO3}\)
- **Combustión:** un combustible arde con \(\ce{O2}\) y da \(\ce{CO2}\) y <span class="nw">\(\ce{H2O}\):</span> \(\ce{CH4 + 2 O2 -> CO2 + 2 H2O}\)

**Ácido-base (neutralización):** un ácido cede iones \(\ce{H+}\) y una base los acepta; se forman una sal y agua: <span class="nw">\(\ce{HCl + NaOH -> NaCl + H2O}\).</span> La acidez se mide con el **pH**:

{{< figura src="ph.svg" alt="Escala de pH de 0 a 14 con ejemplos: ácidos por debajo de 7 (batería, jugo gástrico, limón, vinagre, tomate, café), neutro en 7 (agua pura) y básicos por encima (clara de huevo, bicarbonato, antiácido, amoniaco, agua jabonosa, lejía, desatascador)" ancho="620" >}}

**Redox:** hay **transferencia de electrones**. Una sustancia se **oxida** (pierde electrones; es el **reductor**) y otra se **reduce** (gana electrones; es el **oxidante**): <span class="nw">\(\ce{2 KBr + Cl2 -> 2 KCl + Br2}\).</span>
