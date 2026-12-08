---
title: "Tema 7: Ácidos y bases"
description: "Tema 7 de Química de 2º de Bachillerato: teoría de Brönsted-Lowry, pares conjugados, producto iónico del agua, pH, ácidos y bases fuertes y débiles, Ka y Kb, grado de disociación, hidrólisis de sales, disoluciones reguladoras, neutralización, volumetrías y cómo lo pregunta la PAU de Andalucía."
summary: "Ácidos que ceden protones y bases que los aceptan: pH, constantes de acidez, hidrólisis, tampones y volumetrías, con problemas de la PAU."
date: 2026-12-01
weight: 70
tema: 7
materia: ["quimica"]
pdf: "apuntes-acido-base.pdf"
paginas: 16
tags: ["ácidos y bases", "Brönsted-Lowry", "pH", "hidrólisis", "volumetrías"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "¿Cómo se puede saber cuánto ácido hay en un vinagre sin ver las moléculas?"
  texto: "Añadiéndole, gota a gota, una base de concentración conocida hasta que la neutraliza. Un indicador cambia de color justo en ese momento. Detrás hay una sola idea: los ácidos ceden protones y las bases los aceptan, y la concentración de esos protones se mide con el pH."
  figura: "apertura.svg"
  figura_alt: "Curva de valoración de un ácido fuerte con NaOH: el pH sube despacio desde 1, da un salto casi vertical en el punto de equivalencia, a pH 7, y luego se estabiliza por encima de 12. Una franja entre pH 8 y 10 marca el viraje de la fenolftaleína."
  cita:
    texto: "Propongo que el exponente de la concentración de iones hidrógeno, con el signo cambiado, se llame exponente de los iones hidrógeno y se represente por pH."
    autor: "Søren Sørensen"
    obra: "1909"
  pau:
    n: 42
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen una cuestión o un problema de ácido-base: casi siempre el pH de un ácido o una base débil, una dilución o una neutralización."
---

{{< katex >}}

## 7.1 La teoría de Brönsted-Lowry

{{< margen nota "Arrhenius, 1884" >}}Definió los ácidos como sustancias que en agua liberan \(\ce{H+}\) y las bases como las que liberan <span class="nw">\(\ce{OH-}\).</span> No explicaba por qué el amoníaco, que no tiene <span class="nw">\(\ce{OH-}\),</span> es una base.{{< /margen >}}

Desde la Antigüedad se conocen los ácidos (sabor agrio, atacan a los metales, enrojecen el tornasol) y las bases o álcalis (sabor amargo, tacto jabonoso, azulean el tornasol), y se sabe que unos neutralizan a los otros. En 1923, Brönsted y Lowry propusieron, por separado, una definición basada en la transferencia de protones:

{{< clave "Ácidos y bases de Brönsted-Lowry" >}}
Un **ácido** es una especie capaz de **ceder un protón** <span class="nw">(\(\ce{H+}\)).</span> Una **base** es una especie capaz de **aceptar un protón**. Una reacción ácido-base es una transferencia de protones.
{{< /clave >}}

{{< margen >}}El \(\ce{H+}\) no existe libre en el agua: se une a una molécula de agua y forma el ion oxonio, <span class="nw">\(\ce{H3O+}\).</span>{{< /margen >}}

Cuando el cloruro de hidrógeno se disuelve en agua, cede un protón al agua; el agua actúa como base:

\[
\ce{HCl + H2O -> Cl- + H3O+}
\]

El amoníaco es una base porque acepta un protón del agua; el agua actúa como ácido:

\[
\ce{NH3 + H2O <=> NH4+ + OH-}
\]

### Pares conjugados

{{< margen pau >}}Pares conjugados: P1, P2 b), P3 b) y P7 a).{{< /margen >}}

Cuando un ácido cede un protón se convierte en una base, su **base conjugada**; cuando una base acepta un protón se convierte en su **ácido conjugado**. En toda reacción ácido-base hay dos **pares conjugados**:

\[
\underbrace{\ce{NH3}}_{\text{base 1}} + \underbrace{\ce{H2O}}_{\text{ácido 2}} \ce{<=>} \underbrace{\ce{NH4+}}_{\text{ácido 1}} + \underbrace{\ce{OH-}}_{\text{base 2}}
\]

Los pares son \(\ce{NH4+}/\ce{NH3}\) y <span class="nw">\(\ce{H2O}/\ce{OH-}\):</span> cada ácido y su base conjugada se diferencian en un solo protón.

{{< margen error >}}Decir que \(\ce{H3O+}\) y \(\ce{OH-}\) forman un par conjugado. Se diferencian en dos protones: los pares son \(\ce{H3O+}/\ce{H2O}\) y <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span>{{< /margen >}}

**Anfóteros.** Algunas especies pueden actuar como ácido o como base, según con quién reaccionen: son **anfóteras** (o anfipróticas). El agua es la más importante; también lo son los aniones que aún conservan un hidrógeno ácido, como <span class="nw">\(\ce{HCO3-}\),</span> \(\ce{HSO4-}\) o <span class="nw">\(\ce{HPO4^{2-}}\).</span>

{{< resuelto "7.1" "El ion hidrogenocarbonato" >}}
Escribe las reacciones que muestran que el \(\ce{HCO3-}\) es anfótero e identifica los pares conjugados.
<!-- resolucion -->
Como ácido, cede un protón al agua: <span class="nw">\(\ce{HCO3- + H2O <=> CO3^{2-} + H3O+}\);</span> pares \(\ce{HCO3-}/\ce{CO3^{2-}}\) y <span class="nw">\(\ce{H3O+}/\ce{H2O}\).</span>

Como base, acepta un protón del agua: <span class="nw">\(\ce{HCO3- + H2O <=> H2CO3 + OH-}\);</span> pares \(\ce{H2CO3}/\ce{HCO3-}\) y <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span>
{{< /resuelto >}}

## 7.2 El agua y el pH

### El producto iónico del agua

El agua pura conduce un poco la electricidad porque una pequeñísima parte de sus moléculas se transfieren protones entre sí (**autoionización**):

\[
\ce{2 H2O(l) <=> H3O^+(aq) + OH^-(aq)} \qquad K_w = [\ce{H3O+}][\ce{OH-}]
\]

{{< margen nota "K<sub>w</sub> y la temperatura" >}}La autoionización es endotérmica: \(K_w\) aumenta con la temperatura. A 60 °C vale \(9{,}6\cdot 10^{-14}\) y el agua neutra tiene pH 6,5.{{< /margen >}}

\(K_w\) es el **producto iónico del agua**: a 25 °C vale <span class="nw">\(1{,}0\cdot 10^{-14}\).</span> Se cumple en cualquier disolución acuosa. En el agua pura, <span class="nw">\([\ce{H3O+}] = [\ce{OH-}] = 1{,}0\cdot 10^{-7}\ \mathrm{M}\).</span>

### El pH

{{< margen nota "Sørensen, 1909" >}}El químico danés lo introdujo trabajando en el control de la cerveza en el laboratorio Carlsberg.{{< /margen >}}

Como las concentraciones de \(\ce{H3O+}\) varían en muchos órdenes de magnitud, se usa una escala logarítmica:

{{< formula >}}\begin{gathered}\text{pH} = -\log[\ce{H3O+}] \qquad \text{pOH} = -\log[\ce{OH-}]\\ \text{pH} + \text{pOH} = 14\end{gathered}{{< /formula >}}

- Disolución **neutra**: <span class="nw">\([\ce{H3O+}] = [\ce{OH-}]\),</span> pH = 7 (a 25 °C).
- Disolución **ácida**: <span class="nw">\([\ce{H3O+}] > [\ce{OH-}]\),</span> pH < 7.
- Disolución **básica**: <span class="nw">\([\ce{H3O+}] < [\ce{OH-}]\),</span> pH > 7.

{{< figura src="escalaph.svg" alt="Escala de pH de 0 a 14, en degradado de naranja (ácido) a violeta (básico), con sustancias cotidianas: jugo gástrico hacia 1,5, limón 2,3, vinagre 2,9, café 5, agua pura 7, sangre 7,4, bicarbonato 8,3, limpiador amoniacal 11,5 y lejía 12,8." ancho="520" pie="Escala de pH de algunas sustancias cotidianas. Cada unidad de pH supone un factor 10 en la concentración de \(\ce{H3O+}\)." clase="ancha" >}}

{{< margen error >}}Pensar que en una disolución básica no hay <span class="nw">\(\ce{H3O+}\).</span> Siempre hay \(\ce{H3O+}\) y <span class="nw">\(\ce{OH-}\):</span> su producto es <span class="nw">\(K_w\).</span>{{< /margen >}}

**El pH en los seres vivos.** El pH de la sangre se mantiene entre 7,35 y 7,45; fuera de ese intervalo, las enzimas dejan de funcionar bien. El jugo gástrico tiene un pH de 1 a 2, necesario para la digestión de las proteínas.

{{< margen nota "Ejemplo 7.2" >}}En un zumo, <span class="nw">\([\ce{H3O+}] = 2{,}5\cdot 10^{-3}\ \mathrm{M}\):</span> pH = <span class="nw">\(-\log(2{,}5\cdot 10^{-3}) = 2{,}60\);</span> pOH = <span class="nw">\(14 - 2{,}60 = 11{,}40\);</span> <span class="nw">\([\ce{OH-}] = K_w/[\ce{H3O+}] = 4{,}0\cdot 10^{-12}\ \mathrm{M}\).</span>{{< /margen >}}

## 7.3 La fuerza de los ácidos y las bases

### Ácidos y bases fuertes

{{< margen pau >}}Ácidos y bases fuertes: P8 a) y c) y P12 a P15.{{< /margen >}}

Un ácido **fuerte** cede su protón al agua por completo: en la disolución no quedan moléculas sin disociar. Una base fuerte se disocia por completo.

- **Ácidos fuertes**: <span class="nw">\(\ce{HCl}\),</span> <span class="nw">\(\ce{HBr}\),</span> <span class="nw">\(\ce{HI}\),</span> <span class="nw">\(\ce{HNO3}\),</span> \(\ce{HClO4}\) y la primera ionización del <span class="nw">\(\ce{H2SO4}\).</span>
- **Bases fuertes**: los hidróxidos alcalinos <span class="nw">(\(\ce{NaOH}\),</span> <span class="nw">\(\ce{KOH}\))</span> y los alcalinotérreos solubles <span class="nw">(\(\ce{Ca(OH)2}\),</span> <span class="nw">\(\ce{Ba(OH)2}\)).</span>

### Ácidos y bases débiles

Un ácido **débil** solo cede su protón en parte: se establece un equilibrio. Su fuerza se mide con la **constante de acidez**, <span class="nw">\(K_a\):</span>

{{< formula >}}\ce{HA + H2O <=> A- + H3O+} \qquad K_a = \frac{[\ce{A-}][\ce{H3O+}]}{[\ce{HA}]}{{< /formula >}}

Para una base débil se define la **constante de basicidad**, <span class="nw">\(K_b\):</span>

{{< formula >}}\ce{B + H2O <=> BH+ + OH-} \qquad K_b = \frac{[\ce{BH+}][\ce{OH-}]}{[\ce{B}]}{{< /formula >}}

{{< margen >}}Como en todos los equilibrios en disolución, la concentración del agua no aparece en la constante.{{< /margen >}}

Cuanto mayor es <span class="nw">\(K_a\),</span> más fuerte es el ácido. A veces se usa <span class="nw">\(\mathrm{p}K_a = -\log K_a\):</span> cuanto menor es el <span class="nw">\(\mathrm{p}K_a\),</span> más fuerte es el ácido.

| Ácido | Base conjugada | \(K_a\) (25 °C) |
| :--- | :--- | ---: |
| Fluoruro de hidrógeno, \(\ce{HF}\) | \(\ce{F-}\) | \(6{,}8\cdot 10^{-4}\) |
| Ácido nitroso, \(\ce{HNO2}\) | \(\ce{NO2-}\) | \(4{,}5\cdot 10^{-4}\) |
| Ácido acético, \(\ce{CH3COOH}\) | \(\ce{CH3COO-}\) | \(1{,}8\cdot 10^{-5}\) |
| Ácido hipocloroso, \(\ce{HClO}\) | \(\ce{ClO-}\) | \(3{,}2\cdot 10^{-8}\) |
| Ácido cianhídrico, \(\ce{HCN}\) | \(\ce{CN-}\) | \(4{,}9\cdot 10^{-10}\) |
| Ion amonio, \(\ce{NH4+}\) | \(\ce{NH3}\) <small><span class="nw">(\(K_b = 1{,}8\cdot 10^{-5}\))</span></small> | \(5{,}6\cdot 10^{-10}\) |

### Fuerza de los pares conjugados

{{< margen pau >}}\(K_a\,K_b = K_w\) y fuerza de las bases conjugadas: P3 a) y P5 c).{{< /margen >}}

Multiplicando las constantes de un ácido y de su base conjugada se obtiene <span class="nw">\(K_w\):</span>

{{< formula >}}K_a \cdot K_b = K_w{{< /formula >}}

Por eso, **cuanto más fuerte es un ácido, más débil es su base conjugada**. La base conjugada de un ácido fuerte <span class="nw">(\(\ce{Cl-}\),</span> <span class="nw">\(\ce{NO3-}\))</span> es tan débil que no reacciona con el agua; la de un ácido débil sí lo hace, y es una base débil.

### El grado de disociación

{{< margen pau >}}Grado de disociación: P5 b), P7 d) y P16 a P24.{{< /margen >}}

El **grado de disociación**, <span class="nw">\(\alpha\),</span> es la fracción del ácido que se ha disociado. Si la concentración inicial es <span class="nw">\(c\):</span> \([\ce{A-}] = [\ce{H3O+}] = c\alpha\) y <span class="nw">\([\ce{HA}] = c(1-\alpha)\),</span> así que

{{< formula >}}K_a = \frac{c\,\alpha^2}{1 - \alpha}{{< /formula >}}

{{< margen >}}Es una aplicación del principio de Le Chatelier: al diluir, el equilibrio se desplaza hacia donde hay más partículas disueltas.{{< /margen >}}

Para un ácido dado, \(\alpha\) **aumenta al diluir**: cuanto menor es la concentración, mayor fracción se disocia (aunque la \([\ce{H3O+}]\) disminuye y el pH sube).

## 7.4 Cálculo del pH

### Ácidos y bases fuertes

Como se disocian por completo, \([\ce{H3O+}]\) es la concentración del ácido (o \([\ce{OH-}]\) la de la base), multiplicada por el número de \(\ce{H+}\) o de \(\ce{OH-}\) que libera cada fórmula.

{{< margen error >}}Olvidar que el \(\ce{Ca(OH)2}\) y el \(\ce{Ba(OH)2}\) liberan dos \(\ce{OH-}\) por fórmula: <span class="nw">\([\ce{OH-}] = 2c\).</span>{{< /margen >}}

{{< resuelto "7.3" "Ácido y base fuertes" >}}
Calcula el pH de: *a)* una disolución de \(\ce{HNO3}\) 0,020 M; *b)* la misma disolución diluida 10 veces; *c)* una disolución de \(\ce{Ba(OH)2}\) 0,0050 M.
<!-- resolucion -->
*a)* <span class="nw">\([\ce{H3O+}] = 0{,}020\ \mathrm{M}\):</span> pH = 1,70.

*b)* Al diluir 10 veces, <span class="nw">\([\ce{H3O+}] = 0{,}0020\ \mathrm{M}\):</span> pH = 2,70. Diluir un ácido aumenta su pH.

*c)* <span class="nw">\(\ce{Ba(OH)2 -> Ba^{2+} + 2 OH-}\):</span> <span class="nw">\([\ce{OH-}] = 2 \cdot 0{,}0050 = 0{,}010\ \mathrm{M}\);</span> pOH = 2 y pH = 12.
{{< /resuelto >}}

### Ácidos débiles

{{< margen pau >}}pH de ácidos y bases débiles: P16 a P25.{{< /margen >}}

Se plantea el equilibrio con la tabla de siempre. Si el ácido está poco disociado (cuando \(c/K_a\) es grande, <span class="nw">\(\alpha < 5\ \%\)),</span> se puede despreciar \(x\) frente a <span class="nw">\(c\):</span>

{{< formula >}}K_a = \frac{x^2}{c - x} \approx \frac{x^2}{c} \;\Rightarrow\; x = [\ce{H3O+}] \approx \sqrt{K_a\,c}{{< /formula >}}

{{< resuelto "7.4" "pH del ácido acético" >}}
Calcula el pH y el grado de disociación de una disolución 0,10 M de ácido acético <span class="nw">(\(K_a = 1{,}8\cdot 10^{-5}\)).</span>
<!-- resolucion -->
|  | \(\ce{CH3COOH}\) | \(\ce{CH3COO-}\) | \(\ce{H3O+}\) |
| :--- | :---: | :---: | :---: |
| Inicial (M) | 0,10 | 0 | 0 |
| Equilibrio (M) | \(0{,}10 - x\) | \(x\) | \(x\) |

\[
1{,}8\cdot 10^{-5} = \frac{x^2}{0{,}10 - x} \approx \frac{x^2}{0{,}10} \;\Rightarrow\; x = 1{,}34\cdot 10^{-3}\ \mathrm{M}
\]

pH = 2,87 y <span class="nw">\(\alpha = x/c = 0{,}0134\)</span> (1,34 %). La aproximación es válida.
{{< /resuelto >}}

{{< margen >}}Comprueba la aproximación: si \(x\) es menos del 5 % de <span class="nw">\(c\),</span> es válida. Si no, resuelve la ecuación de segundo grado.{{< /margen >}}

{{< margen nota "Ejemplo 7.5" >}}Una disolución 0,10 M de \(\ce{HF}\) tiene pH = 2,10: <span class="nw">\([\ce{H3O+}] = [\ce{F-}] = 10^{-2{,}10} = 7{,}9\cdot 10^{-3}\ \mathrm{M}\)</span> y <span class="nw">\([\ce{HF}] = 0{,}092\ \mathrm{M}\).</span> Así, <span class="nw">\(K_a = (7{,}9\cdot 10^{-3})^2/0{,}092 = 6{,}9\cdot 10^{-4}\).</span>{{< /margen >}}

### Bases débiles

Se resuelven igual, con <span class="nw">\(K_b\):</span> se obtiene <span class="nw">\([\ce{OH-}]\),</span> de ahí el pOH y luego el pH.

{{< resuelto "7.6" "pH del amoníaco" >}}
Calcula el pH de una disolución 0,050 M de \(\ce{NH3}\) <span class="nw">(\(K_b = 1{,}8\cdot 10^{-5}\)).</span>
<!-- resolucion -->
<span class="nw">\(\ce{NH3 + H2O <=> NH4+ + OH-}\):</span> <span class="nw">\(K_b = x^2/(0{,}050 - x)\),</span> de donde <span class="nw">\(x = [\ce{OH-}] = 9{,}4\cdot 10^{-4}\ \mathrm{M}\).</span>

pOH = 3,03 y pH = 14 − 3,03 = 10,97.
{{< /resuelto >}}

## 7.5 Hidrólisis de sales

{{< margen pau >}}Carácter de las disoluciones de sales: P2 c), P3 c), P7 c), P8 b), P9 c), P10, P11 y P26.{{< /margen >}}

Al disolver una sal en agua, se disocia en sus iones. Si alguno de ellos es el conjugado de un ácido o una base **débil**, reacciona con el agua (**hidrólisis**) y la disolución deja de ser neutra. Los iones conjugados de ácidos y bases fuertes <span class="nw">(\(\ce{Na+}\),</span> <span class="nw">\(\ce{K+}\),</span> <span class="nw">\(\ce{Cl-}\),</span> <span class="nw">\(\ce{NO3-}\))</span> no reaccionan con el agua.

| La sal procede de | Ion que se hidroliza | pH |
| :--- | :--- | :---: |
| ácido fuerte y base fuerte<br><small><span class="nw">\(\ce{NaCl}\),</span> \(\ce{KNO3}\)</small> | ninguno | 7 |
| ácido fuerte y base débil<br><small>\(\ce{NH4Cl}\)</small> | \(\ce{NH4+ + H2O <=> NH3 + H3O+}\) | < 7 |
| ácido débil y base fuerte<br><small>\(\ce{CH3COONa}\)</small> | \(\ce{CH3COO- + H2O <=> CH3COOH + OH-}\) | > 7 |
| ácido débil y base fuerte<br><small>\(\ce{Na2CO3}\)</small> | \(\ce{CO3^{2-} + H2O <=> HCO3- + OH-}\) | > 7 |
| ácido débil y base fuerte<br><small>\(\ce{NaClO}\)</small> | \(\ce{ClO- + H2O <=> HClO + OH-}\) | > 7 |

{{< margen error >}}Decir que una sal es siempre neutra porque «viene de una neutralización». El acetato de sodio es básico y el cloruro de amonio, ácido.{{< /margen >}}

{{< resuelto "7.7" "Carácter de tres disoluciones" >}}
Justifica si son ácidas, básicas o neutras las disoluciones de <span class="nw">\(\ce{KCl}\),</span> \(\ce{NH4NO3}\) y <span class="nw">\(\ce{NaCN}\).</span>
<!-- resolucion -->
<span class="nw">\(\ce{KCl}\):</span> el \(\ce{K+}\) y el \(\ce{Cl-}\) proceden de una base y un ácido fuertes; no se hidrolizan: **neutra**.

<span class="nw">\(\ce{NH4NO3}\):</span> el \(\ce{NO3-}\) no se hidroliza, pero el <span class="nw">\(\ce{NH4+}\),</span> ácido conjugado del amoníaco, sí: <span class="nw">\(\ce{NH4+ + H2O <=> NH3 + H3O+}\):</span> **ácida**.

<span class="nw">\(\ce{NaCN}\):</span> el <span class="nw">\(\ce{CN-}\),</span> base conjugada del \(\ce{HCN}\) (ácido débil), se hidroliza: <span class="nw">\(\ce{CN- + H2O <=> HCN + OH-}\):</span> **básica**.
{{< /resuelto >}}

## 7.6 Disoluciones reguladoras

{{< margen pau >}}Efecto del ion común en el pH: P9 a).{{< /margen >}}

**Efecto del ion común.** Si a una disolución de ácido acético se le añade acetato de sodio, aumenta la concentración de \(\ce{CH3COO-}\) y el equilibrio \(\ce{CH3COOH + H2O <=> CH3COO- + H3O+}\) se desplaza hacia la izquierda: disminuye \([\ce{H3O+}]\) y el pH **aumenta**.

{{< margen nota "Tampón" >}}Las disoluciones reguladoras se llaman también tampones o amortiguadoras.{{< /margen >}}

Una **disolución reguladora** contiene un ácido débil y su base conjugada (por ejemplo, ácido acético y acetato de sodio) o una base débil y su ácido conjugado (amoníaco y cloruro de amonio) en cantidades parecidas. Su pH apenas cambia al añadir pequeñas cantidades de ácido o de base, o al diluir:

- Si se añade un ácido, la base conjugada lo neutraliza: <span class="nw">\(\ce{CH3COO- + H3O+ -> CH3COOH + H2O}\).</span>
- Si se añade una base, el ácido débil la neutraliza: <span class="nw">\(\ce{CH3COOH + OH- -> CH3COO- + H2O}\).</span>

La sangre está regulada sobre todo por el par <span class="nw">\(\ce{H2CO3}/\ce{HCO3-}\),</span> que mantiene su pH cerca de 7,4.

## 7.7 Neutralización y volumetrías

### La neutralización

Un ácido y una base reaccionan formando una sal y agua. Entre un ácido fuerte y una base fuerte, la reacción es en realidad <span class="nw">\(\ce{H3O+ + OH- -> 2 H2O}\):</span>

\[
\ce{HCl + NaOH -> NaCl + H2O} \qquad \ce{H2SO4 + 2 NaOH -> Na2SO4 + 2 H2O}
\]

La neutralización es completa cuando los moles de \(\ce{H3O+}\) que puede ceder el ácido igualan a los moles de \(\ce{OH-}\) que aporta la base:

{{< formula >}}n_{\ce{H+}} = n_{\ce{OH-}} \qquad a \cdot c_a\,V_a = b \cdot c_b\,V_b{{< /formula >}}

donde \(a\) y \(b\) son los \(\ce{H+}\) y \(\ce{OH-}\) por fórmula (2 para el \(\ce{H2SO4}\) o el <span class="nw">\(\ce{Ba(OH)2}\)).</span>

{{< resuelto "7.8" "Mezcla con exceso" >}}
Se mezclan 50 mL de \(\ce{HCl}\) 0,10 M con 30 mL de \(\ce{NaOH}\) 0,10 M. ¿Qué pH tiene la mezcla?
<!-- resolucion -->
Moles de <span class="nw">\(\ce{H3O+}\):</span> <span class="nw">\(0{,}050 \cdot 0{,}10 = 5{,}0\cdot 10^{-3}\);</span> de <span class="nw">\(\ce{OH-}\):</span> <span class="nw">\(0{,}030 \cdot 0{,}10 = 3{,}0\cdot 10^{-3}\).</span> Sobran \(2{,}0\cdot 10^{-3}\) mol de \(\ce{H3O+}\) en 80 mL:

\[
[\ce{H3O+}] = \frac{2{,}0\cdot 10^{-3}}{0{,}080} = 0{,}025\ \mathrm{M} \qquad \text{pH} = 1{,}60
\]
{{< /resuelto >}}

{{< margen >}}En las mezclas, calcula siempre los moles: lo que sobra, dividido por el volumen total.{{< /margen >}}

### Las volumetrías ácido-base

{{< margen pau >}}Neutralizaciones: P10 c), P12 b), P13 b) y P15 b).{{< /margen >}}

Una **volumetría** (o valoración) sirve para conocer la concentración de un ácido o una base. Se coloca un volumen conocido de la disolución problema, medido con una pipeta, en un matraz Erlenmeyer con unas gotas de indicador, y se añade desde una bureta la disolución valorante, de concentración conocida, hasta que el indicador cambia de color: es el **punto final**, que debe coincidir con el **punto de equivalencia**.

{{< figura src="volumetria.svg" alt="Montaje de una volumetría: una bureta sujeta a un soporte, con su llave abajo, sobre un matraz Erlenmeyer que contiene la disolución problema con indicador." ancho="300" pie="Montaje de una volumetría. Se agita el matraz mientras se añade la disolución de la bureta, gota a gota cerca del final." >}}

{{< margen nota "Indicadores" >}}Fenolftaleína: incolora → rosa entre pH 8,2 y 10. Naranja de metilo: rojo → amarillo entre 3,1 y 4,4. Azul de bromotimol: amarillo → azul entre 6,0 y 7,6.{{< /margen >}}

Un **indicador** es un ácido débil cuya forma ácida y cuya base conjugada tienen colores distintos. Se elige uno que cambie de color cerca del pH del punto de equivalencia: 7 en la valoración de un ácido fuerte con una base fuerte; mayor que 7 si se valora un ácido débil con una base fuerte (porque se forma su base conjugada), y menor que 7 si se valora una base débil con un ácido fuerte.

{{< margen nota "Ejemplo 7.9" >}}Para neutralizar 25,0 mL de \(\ce{HCl}\) se gastan 18,4 mL de \(\ce{NaOH}\) 0,100 M: <span class="nw">\(n = 0{,}0184 \cdot 0{,}100 = 1{,}84\cdot 10^{-3}\) mol</span> de los dos, así que <span class="nw">\(c = 1{,}84\cdot 10^{-3}/0{,}0250 = 0{,}0736\ \mathrm{M}\).</span>{{< /margen >}}

## 7.8 Ácidos y bases en la vida cotidiana

- **Ácidos de uso común**: el ácido clorhídrico (agua fuerte) para desatascar y limpiar, el ácido acético del vinagre, el ácido cítrico de los cítricos, el ácido sulfúrico de las baterías y la industria, el ácido acetilsalicílico de la aspirina.
- **Bases de uso común**: el amoníaco de los limpiadores, el hidróxido de sodio (sosa cáustica) en los desatascadores y la fabricación de jabones, la lejía (hipoclorito de sodio), el hidrogenocarbonato de sodio y los hidróxidos de magnesio y aluminio de los antiácidos, que neutralizan el exceso de ácido del estómago.

{{< margen nota "Peligro" >}}Nunca se mezcla lejía con agua fuerte ni con amoníaco: se desprenden cloro o cloraminas, gases tóxicos.{{< /margen >}}

**Lluvia ácida.** La combustión de carbón y gasóleo emite \(\ce{SO2}\) y óxidos de nitrógeno, que en la atmósfera se oxidan y reaccionan con el agua formando \(\ce{H2SO4}\) y <span class="nw">\(\ce{HNO3}\).</span> La lluvia, que normalmente tiene un pH de 5,6 por el \(\ce{CO2}\) disuelto, puede bajar a pH 4 o menos: acidifica lagos y suelos, daña los bosques y ataca los monumentos de caliza y mármol. El \(\ce{CO2}\) disuelto en el mar también está **acidificando los océanos**, lo que dificulta a corales y moluscos formar sus caparazones de carbonato de calcio.

## Así lo pregunta la PAU {.pau}

Seis de las 26 preguntas de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="2" ref="Julio 2024 · Reserva" apartado="Pregunta B4" >}}
Indique de forma justificada: *a)* Cuál de las siguientes especies es anfótera: <span class="nw">\(\ce{CO3^{2-}}\),</span> <span class="nw">\(\ce{HCO3-}\),</span> <span class="nw">\(\ce{H2CO3}\).</span> *b)* Cuál es el ácido conjugado de <span class="nw">\(\ce{HPO4^{2-}}\).</span> *c)* Qué disolución 0,5 M de las sales KCl o \(\ce{NH4Cl}\) presentará el pH más bajo.
<!-- solucion -->
*a)* El <span class="nw">\(\ce{HCO3-}\):</span> puede ceder un protón (y dar <span class="nw">\(\ce{CO3^{2-}}\))</span> o aceptarlo (y dar <span class="nw">\(\ce{H2CO3}\)).</span> El \(\ce{CO3^{2-}}\) solo puede aceptarlo y el \(\ce{H2CO3}\) solo cederlo. *b)* El <span class="nw">\(\ce{H2PO4-}\),</span> que tiene un protón más. *c)* La de <span class="nw">\(\ce{NH4Cl}\):</span> <span class="nw">\(\ce{NH4+ + H2O <=> NH3 + H3O+}\),</span> ácida; la de KCl es neutra.
{{< /pau >}}

{{< pau n="7" ref="Junio 2026 · Suplente 1" apartado="Pregunta 2A" >}}
Justifique si son verdaderas o falsas las siguientes afirmaciones: *a)* El par \(\ce{H3O+}/\ce{OH-}\) es un par ácido/base conjugado. *b)* Al diluir con agua una disolución acuosa de un ácido fuerte no se modifica el valor del pH. *c)* El pH neutro de una disolución acuosa de NaCl no se modifica al adicionar KCl. *d)* El grado de disociación de un ácido débil aumenta al disminuir su concentración en la disolución.
<!-- solucion -->
*a)* Falsa: se diferencian en dos protones; los pares son \(\ce{H3O+}/\ce{H2O}\) y <span class="nw">\(\ce{H2O}/\ce{OH-}\).</span> *b)* Falsa: disminuye \([\ce{H3O+}]\) y el pH aumenta. *c)* Verdadera: ni el \(\ce{K+}\) ni el \(\ce{Cl-}\) se hidrolizan. *d)* Verdadera: al diluir, el equilibrio se desplaza hacia los iones (Le Chatelier).
{{< /pau >}}

{{< pau n="10" ref="Junio 2024 · Suplente" apartado="Pregunta B5" >}}
Justifique, escribiendo las correspondientes reacciones químicas, si el pH de las siguientes disoluciones acuosas es ácido, básico o neutro: *a)* Disolución de \(\ce{NH3}\) cuya constante de equilibrio es <span class="nw">\(K_b = 1{,}8\cdot 10^{-5}\).</span> *b)* Disolución de NaBrO, teniendo en cuenta que la constante de equilibrio del HBrO es <span class="nw">\(K_a = 2{,}3\cdot 10^{-9}\).</span> *c)* Disolución resultante de la mezcla de 100 mL de disolución de HCl 0,2 M y de 150 mL de disolución de NaOH 0,2 M.
<!-- solucion -->
*a)* Básica: <span class="nw">\(\ce{NH3 + H2O <=> NH4+ + OH-}\).</span> *b)* Básica: el \(\ce{BrO-}\) es la base conjugada de un ácido débil, <span class="nw">\(\ce{BrO- + H2O <=> HBrO + OH-}\).</span> *c)* Hay 0,020 mol de \(\ce{H3O+}\) y 0,030 mol de <span class="nw">\(\ce{OH-}\):</span> sobran 0,010 mol de \(\ce{OH-}\) en 250 mL, <span class="nw">\([\ce{OH-}] = 0{,}040\ \mathrm{M}\).</span> Básica, pH = 12,6.
{{< /pau >}}

{{< pau n="12" ref="Junio 2025 · Titular" apartado="Pregunta 3B" >}}
Se preparan 250 mL de una disolución acuosa de \(\ce{HNO3}\) a partir de 2 mL de una disolución comercial de densidad 1,12 g·mL⁻¹ y 20 % de riqueza en masa. *a)* ¿Qué molaridad y pH tendrá la disolución preparada? *b)* ¿Qué volumen de una disolución de NaOH 0,02 M será necesario añadir para neutralizar 100 mL de la disolución que se ha preparado? Datos: Masas atómicas relativas: O = 16; N = 14; H = 1.
<!-- solucion -->
*a)* <span class="nw">\(2 \cdot 1{,}12 \cdot 0{,}20 = 0{,}448\) g</span> de <span class="nw">\(\ce{HNO3}\),</span> que son <span class="nw">\(0{,}448/63 = 7{,}11\cdot 10^{-3}\) mol</span> en 0,250 L: 0,0284 M. Es un ácido fuerte: pH = <span class="nw">\(-\log 0{,}0284 = 1{,}55\).</span>

*b)* En 100 mL hay \(2{,}84\cdot 10^{-3}\) mol de <span class="nw">\(\ce{H3O+}\):</span> <span class="nw">\(V = 2{,}84\cdot 10^{-3}/0{,}02 = 0{,}142\ \mathrm{L} = 142\ \mathrm{mL}\).</span>
{{< /pau >}}

{{< pau n="16" ref="Junio 2024 · Titular" apartado="Pregunta C3" >}}
Se preparan 10 L de una disolución de ácido metanoico (HCOOH) disolviendo 23 g en agua. Teniendo en cuenta que el pH de la disolución es 3, calcule: *a)* El grado de disociación del ácido. *b)* El valor de la constante de disociación. Datos: Masas atómicas relativas: C = 12; O = 16; H = 1.
<!-- solucion -->
*a)* <span class="nw">\(c = (23/46)/10 = 0{,}050\ \mathrm{M}\);</span> <span class="nw">\([\ce{H3O+}] = 10^{-3}\ \mathrm{M} = c\alpha\):</span> <span class="nw">\(\alpha = 10^{-3}/0{,}050 = 0{,}020\)</span> (2 %).

*b)* <span class="nw">\(K_a = (10^{-3})^2/(0{,}050 - 0{,}001) = 2{,}0\cdot 10^{-5}\).</span>
{{< /pau >}}

{{< pau n="24" ref="Julio 2025 · Suplente 2" apartado="Pregunta 3A" >}}
Se dispone de amoniaco comercial del 30 % de riqueza en masa y densidad 0,897 g·mL⁻¹ para preparar 250 mL de una disolución acuosa de amoniaco <span class="nw">(\(\ce{NH3}\))</span> de concentración 0,1 M. *a)* Determine el volumen de amoniaco comercial necesario para preparar dicha disolución. *b)* Calcule el pH de la disolución preparada y el grado de disociación. Datos: <span class="nw">\(K_b(\ce{NH3}) = 1{,}8\cdot 10^{-5}\);</span> Masas atómicas relativas: N = 14; H = 1.
<!-- solucion -->
*a)* Hacen falta <span class="nw">\(0{,}250 \cdot 0{,}1 = 0{,}025\) mol,</span> 0,425 g de <span class="nw">\(\ce{NH3}\).</span> De disolución comercial: <span class="nw">\(0{,}425/0{,}30 = 1{,}42\) g,</span> que ocupan <span class="nw">\(1{,}42/0{,}897 = 1{,}58\) mL.</span>

*b)* <span class="nw">\(1{,}8\cdot 10^{-5} = x^2/(0{,}1 - x)\):</span> <span class="nw">\(x = [\ce{OH-}] = 1{,}33\cdot 10^{-3}\ \mathrm{M}\).</span> pOH = 2,88 y pH = 11,12; <span class="nw">\(\alpha = 1{,}33\cdot 10^{-3}/0{,}1 = 0{,}013\)</span> (1,3 %).
{{< /pau >}}

Las 26 preguntas de la PAU, 17 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Brönsted-Lowry**

Ácido: cede <span class="nw">\(\ce{H+}\).</span> Base: lo acepta. Pares conjugados: se diferencian en un protón. Anfóteros: <span class="nw">\(\ce{H2O}\),</span> <span class="nw">\(\ce{HCO3-}\),</span> \(\ce{HSO4-}\)…

**El agua y el pH**

<span class="nw">\(K_w = [\ce{H3O+}][\ce{OH-}] = 10^{-14}\)</span> (25 °C).

pH = \(-\log[\ce{H3O+}]\) · pH + pOH = 14 · neutra, pH 7.

**Fuerza**

Fuertes: disociación total. Débiles: equilibrio, \(K_a\) o <span class="nw">\(K_b\).</span>

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Pares conjugados</p><p><span class="nw">\(K_a \cdot K_b = K_w\):</span> cuanto más fuerte el ácido, más débil su base conjugada.</p></div>

**Ácido débil**

<span class="nw">\(K_a = \frac{c\,\alpha^2}{1-\alpha}\)</span> · <span class="nw">\([\ce{H3O+}] \approx \sqrt{K_a\,c}\)</span> si <span class="nw">\(\alpha < 5\ \%\).</span> Al diluir, \(\alpha\) aumenta.
<!-- columna -->
**Hidrólisis**

Solo se hidrolizan los iones conjugados de ácidos o bases débiles. <span class="nw">\(\ce{NH4+}\):</span> ácida · <span class="nw">\(\ce{CH3COO-}\),</span> <span class="nw">\(\ce{CO3^{2-}}\),</span> <span class="nw">\(\ce{CN-}\),</span> <span class="nw">\(\ce{ClO-}\):</span> básica · <span class="nw">\(\ce{NaCl}\):</span> neutra.

**Reguladoras**

Ácido débil + su base conjugada (o al revés): el pH apenas cambia al añadir algo de ácido o de base.

**Neutralización**

<span class="nw">\(a\,c_a V_a = b\,c_b V_b\).</span> En una mezcla, lo que sobra entre el volumen total.

Indicador: que vire cerca del pH del punto de equivalencia.

**Ideas que suelen preguntar**

- \(\ce{H3O+}\) y \(\ce{OH-}\) no son un par conjugado.
- Diluir un ácido sube el pH.
- Una sal no tiene por qué ser neutra.
- Una base nunca da pH < 7.
{{< /resumen >}}
