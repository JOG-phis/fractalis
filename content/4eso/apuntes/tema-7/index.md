---
title: "Tema 7: Dinámica"
description: "Resumen del tema: la fuerza como vector, fuerza resultante y descomposición, leyes de Newton, peso, normal, rozamiento y tensión, plano inclinado, máquina de Atwood y ley de gravitación universal."
summary: "Fuerzas y resultantes, leyes de Newton, fuerzas cotidianas, plano inclinado, máquina de Atwood y gravitación universal."
date: 2026-12-02
weight: 70
tema: 7
materia: ["fisica"]
pdf: "apuntes-dinamica.pdf"
tags: ["fuerzas", "leyes de newton", "rozamiento", "plano inclinado", "gravitación"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Las fuerzas

La **dinámica** estudia el movimiento y sus causas: las fuerzas.

{{< caja idea "Fuerza:" >}}
causa capaz de cambiar el estado de reposo o de movimiento de un cuerpo, o de deformarlo. Puede actuar por **contacto** o **a distancia**. Se mide en **newtons** (N).
{{< /caja >}}

La fuerza es una **magnitud vectorial**: para describirla no basta con un número.

{{< figura src="vector.svg" alt="Elementos de un vector: punto de aplicación, módulo (su longitud), dirección (la recta sobre la que está) y sentido (hacia dónde apunta la flecha)" ancho="420" >}}

## 2. La fuerza resultante

Si sobre un cuerpo actúan varias fuerzas, se pueden sustituir por una sola, la **resultante** <span class="nw">\(\vec{F}_R\),</span> que produce el mismo efecto.

{{< figura src="mismo-sentido.svg|opuestos.svg" alt="Dos fuerzas de 3 N y 5 N en el mismo sentido: resultante de 8 N|Dos fuerzas de 3 N y 6 N en sentidos opuestos: resultante de 3 N en el sentido de la mayor" ancho="270|270" rotulos="Mismo sentido: \({F_R = F_1 + F_2}\)|Sentidos opuestos: \({F_R = \lvert F_1 - F_2 \rvert}\)" >}}

{{< figura src="perpendiculares.svg|descomposicion.svg" alt="Dos fuerzas perpendiculares: la resultante es la diagonal del rectángulo que forman|Descomposición de una fuerza F que forma un ángulo α con el eje X en sus componentes Fx y Fy" ancho="180|210" rotulos="Perpendiculares: \({F_R = \sqrt{F_1^2 + F_2^2}}\)|Componentes: \({F_x = F \cos\alpha}\), \({F_y = F \operatorname{sen}\alpha}\)" >}}

{{< caja nota "Fuerzas oblicuas:" >}}
se descompone cada fuerza en sus componentes \(x\) e <span class="nw">\(y\),</span> se suman las de cada eje y, al final, se aplica Pitágoras.
{{< /caja >}}

## 3. Las leyes de Newton

{{< caja idea "1.ª ley (principio de inercia):" >}}
si la fuerza resultante es **cero**, un cuerpo en reposo sigue en reposo y uno en movimiento sigue con MRU: <span class="nw">\(\Sigma\vec{F} = 0\).</span>
{{< /caja >}}

{{< caja idea "2.ª ley (principio fundamental):" >}}
la fuerza resultante produce una **aceleración** en su misma dirección y sentido. La masa es la constante de proporcionalidad:
{{< /caja >}}

{{< formula >}}\vec{F}_R = m \cdot \vec{a}{{< /formula >}}

{{< figura src="segunda-ley.svg" alt="Una fuerza resultante FR sobre un cuerpo de masa m le produce una aceleración a en la misma dirección y sentido" ancho="240" >}}

{{< caja idea "3.ª ley (acción y reacción):" >}}
si un cuerpo A ejerce una fuerza sobre B, B ejerce sobre A otra fuerza igual en módulo y dirección y de sentido contrario: <span class="nw">\(\vec{F}_{AB} = -\vec{F}_{BA}\).</span>
{{< /caja >}}

{{< figura src="accion-reaccion.svg" alt="Dos cuerpos sobre hielo: A empuja a B con la fuerza de acción F_AB y B empuja a A con la reacción F_BA, igual y de sentido contrario" ancho="400" >}}

{{< caja cuidado "¡Cuidado! Un error muy común." >}}
la acción y la reacción **no se anulan**, porque actúan sobre **cuerpos distintos**.
{{< /caja >}}

## 4. Fuerzas cotidianas

| Fuerza | Dirección y sentido | Cálculo |
| :--- | :--- | :--- |
| **Peso** \(\vec{P}\) | Vertical, hacia el centro del planeta. | \({P = m \cdot g}\) |
| **Normal** \(\vec{N}\) | Perpendicular a la superficie de apoyo, hacia fuera de ella. | En una superficie horizontal, \({N = P}\) |
| **Rozamiento** \(\vec{F}_r\) | En la superficie de contacto; siempre se **opone** al movimiento. | \({F_r = \mu \cdot N}\) |
| **Tensión** \(\vec{T}\) | A lo largo de la cuerda, tirando del cuerpo. | Con la 2.ª ley |

{{< caja cuidado "Masa ≠ peso." >}}
la **masa** es la cantidad de materia (kg) y no cambia; el **peso** es una fuerza (N) y depende del planeta. En la Tierra, \(g \approx 9{,}8\) m/s²; un cuerpo de 10 kg pesa 98 N.
{{< /caja >}}

{{< figura src="normal.svg|rozamiento.svg|tension.svg" alt="Cuerpo apoyado en una mesa: el peso P hacia abajo y la normal N hacia arriba|Cuerpo arrastrado por una fuerza motriz F: el rozamiento Fr apunta en sentido contrario al movimiento|Cuerpo colgado de una cuerda: la tensión T hacia arriba y el peso P hacia abajo" ancho="160|300|120" rotulos="**Normal**|**Rozamiento**|**Tensión**" >}}

El **coeficiente de rozamiento** \(\mu\) no tiene unidades y depende de las dos superficies en contacto.

## 5. El plano inclinado

Se toman los ejes inclinados: \(X\) paralelo al plano e \(Y\) perpendicular a él. El peso se descompone en:

{{< figtexto lado="derecha" src="plano-rozamiento.svg" alt="Cuerpo en un plano inclinado un ángulo α: el peso P se descompone en Px, paralela al plano, y Py, perpendicular; la normal N equilibra a Py y el rozamiento Fr se opone al movimiento" ancho="250" >}}
\(P_x = m \cdot g \cdot \operatorname{sen}\alpha\) (hace bajar el cuerpo)

\(P_y = m \cdot g \cdot \cos\alpha = N\)

**Sin rozamiento:** \(a = g \cdot \operatorname{sen}\alpha\)

**Con rozamiento:** <span class="nw">\(F_r = \mu \cdot m \cdot g \cdot \cos\alpha\),</span> y si el cuerpo baja:
{{< /figtexto >}}

{{< formula >}}a = g \cdot (\operatorname{sen}\alpha - \mu \cdot \cos\alpha){{< /formula >}}

{{< caja nota "Conclusión fundamental:" >}}
la aceleración **no depende de la masa** del cuerpo.
{{< /caja >}}

## 6. La máquina de Atwood

Dos masas colgadas de los extremos de una cuerda que pasa por una polea.

{{< figtexto src="atwood.svg" alt="Máquina de Atwood: dos masas m1 y m2 cuelgan a ambos lados de una polea; sobre cada una actúan su peso hacia abajo y la tensión T hacia arriba; el sentido positivo es el del movimiento" ancho="150" >}}
1. Se toma como **positivo** el sentido en que se mueve el sistema. Las dos masas tienen la misma \(a\) y la cuerda, la misma <span class="nw">\(T\).</span>
2. Se aplica la 2.ª ley a cada cuerpo: <span class="nw">\(T - P_1 = m_1 \cdot a\);</span> <span class="nw">\(P_2 - T = m_2 \cdot a\).</span>
3. Se **suman** las dos ecuaciones: <span class="nw">\(P_2 - P_1 = (m_1 + m_2) \cdot a\).</span>
4. Se sustituye \(a\) en una de ellas para hallar <span class="nw">\(T\).</span>
{{< /figtexto >}}

## 7. La ley de gravitación universal

{{< caja idea "Ley de gravitación universal (Newton):" >}}
dos cuerpos cualesquiera se atraen con una fuerza proporcional al producto de sus masas e inversamente proporcional al cuadrado de la distancia entre sus centros.
{{< /caja >}}

{{< formula >}}F = G \cdot \frac{m_1 \cdot m_2}{d^2}{{< /formula >}}

con \(G = 6{,}67 \cdot 10^{-11}\) N·m²/kg².

{{< figura src="gravitacion.png" alt="Dos esferas de masas m1 y m2 separadas una distancia d entre sus centros; cada una atrae a la otra con una fuerza igual y de sentido contrario" ancho="420" >}}

Entre dos personas de 60 y 70 kg separadas 2 m, la fuerza es solo \(7{,}0 \cdot 10^{-8}\) N: por eso no la notamos. Si igualamos el peso con esta ley, la **gravedad de un planeta** es:

{{< formula >}}g = G \cdot \frac{M}{R^2}{{< /formula >}}

No depende de la masa del objeto que cae, solo de la masa \(M\) y el radio \(R\) del planeta.
