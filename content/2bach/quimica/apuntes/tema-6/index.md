---
title: "Tema 6: Equilibrio químico"
description: "Tema 6 de Química de 2º de Bachillerato: equilibrio dinámico, constante de equilibrio Kc y Kp, cociente de reacción, grado de disociación, equilibrios heterogéneos, principio de Le Chatelier, producto de solubilidad, precipitación, ion común y cómo lo pregunta la PAU de Andalucía."
summary: "Por qué una reacción no se completa y cómo desplazarla: Kc y Kp, grado de disociación, Le Chatelier y equilibrios de solubilidad, con problemas de la PAU."
date: 2026-12-01
weight: 60
tema: 6
materia: ["quimica"]
pdf: "apuntes-equilibrio.pdf"
paginas: 19
tags: ["equilibrio químico", "constante de equilibrio", "Le Chatelier", "grado de disociación", "producto de solubilidad"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "Si una reacción se deja el tiempo suficiente, ¿por qué no se gastan del todo los reactivos?"
  texto: "Porque los productos también reaccionan entre sí y vuelven a formar los reactivos. Llega un momento en que las dos reacciones van a la misma velocidad y las concentraciones dejan de cambiar: el sistema está en equilibrio. La constante de equilibrio dice dónde se para, y el principio de Le Chatelier, cómo desplazarlo para obtener más producto."
  figura: "apertura.svg"
  figura_alt: "Gráfica de concentración frente al tiempo: la de los reactivos baja y la de los productos sube hasta que las dos se hacen horizontales. A partir de ahí, en una franja sombreada, el sistema está en equilibrio."
  cita:
    texto: "Todo sistema en equilibrio químico experimenta, por la variación de uno de los factores que lo determinan, un cambio en un sentido tal que, si se produjera solo, provocaría una variación de signo contrario del factor considerado."
    autor: "Henry Le Chatelier"
    obra: "1884"
  pau:
    n: 41
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen alguna pregunta de este tema. Hasta 2024 salían casi siempre dos problemas, uno de equilibrio entre gases y otro de solubilidad."
---

{{< katex >}}

## 6.1 El equilibrio químico

Hasta ahora hemos tratado las reacciones como si terminaran cuando se agota un reactivo. Muchas no lo hacen: son **reversibles**. Los productos, a medida que se forman, reaccionan entre sí y regeneran los reactivos:

\[
\ce{H2(g) + I2(g) <=> 2 HI(g)}
\]

{{< margen nota "La doble flecha" >}}\(\ce{<=>}\) indica que la reacción ocurre en los dos sentidos. Se llama directa a la que va hacia la derecha e inversa a la que va hacia la izquierda.{{< /margen >}}

Al principio solo hay reactivos y la reacción directa es rápida. A medida que se consumen, se frena; a la vez, al formarse productos, la reacción inversa va acelerándose. Llega un momento en que las dos velocidades se igualan: a partir de ahí las concentraciones ya no cambian. Se ha alcanzado el **equilibrio químico**.

{{< figura src="velocidades.svg" alt="Gráfica de velocidad frente al tiempo: la velocidad de la reacción directa empieza alta y baja; la de la inversa empieza en cero y sube. Las dos curvas se juntan y a partir de ahí, marcado con una línea discontinua, son iguales: es el equilibrio." ancho="360" pie="La velocidad de la reacción directa disminuye y la de la inversa aumenta hasta que se igualan." >}}

{{< clave "Un equilibrio dinámico" >}}
En el equilibrio, la reacción **no se detiene**: las reacciones directa e inversa siguen ocurriendo, a la misma velocidad. Por eso las concentraciones permanecen constantes, aunque no tienen por qué ser iguales entre sí.
{{< /clave >}}

{{< margen pau >}}El equilibrio es dinámico: P7 c).{{< /margen >}}

Al mismo equilibrio se llega partiendo de los reactivos o de los productos: si se calienta \(\ce{HI}\) puro en un recipiente cerrado, se descompone en parte hasta alcanzar las mismas proporciones.

## 6.2 La constante de equilibrio

### La ley de acción de masas

{{< margen nota "Guldberg y Waage, 1864" >}}Los noruegos Cato Guldberg y Peter Waage enunciaron la ley de acción de masas estudiando la esterificación.{{< /margen >}}

Para una reacción reversible en equilibrio

\[
a\,\ce{A} + b\,\ce{B} \ce{<=>} c\,\ce{C} + d\,\ce{D}
\]

se cumple, a una temperatura dada, que

{{< formula >}}K_c = \frac{[\ce{C}]^c\,[\ce{D}]^d}{[\ce{A}]^a\,[\ce{B}]^b}{{< /formula >}}

donde las concentraciones (en mol·L⁻¹) son las del equilibrio. \(K_c\) es la **constante de equilibrio** en función de las concentraciones. Aquí los exponentes *sí* son los coeficientes de la ecuación ajustada.

{{< margen error >}}Confundir la constante de equilibrio con la ecuación de velocidad. En \(K_c\) los exponentes son siempre los coeficientes; en la ecuación de velocidad, los órdenes experimentales.{{< /margen >}}

- \(K_c\) **solo depende de la temperatura**. No cambia con las concentraciones iniciales, la presión ni la presencia de un catalizador.
- Si \(K_c\) es muy **grande**, en el equilibrio hay sobre todo productos: la reacción está muy desplazada hacia la derecha. Si es muy **pequeña**, apenas hay productos.
- Si se invierte la ecuación, la constante pasa a ser <span class="nw">\(1/K_c\);</span> si se multiplican los coeficientes por <span class="nw">\(n\),</span> la constante se eleva a <span class="nw">\(n\).</span>

{{< margen >}}\(K_c\) se suele escribir sin unidades. Si el enunciado las pide, salen de mol·L⁻¹ elevado a <span class="nw">\(\Delta n\).</span>{{< /margen >}}

**Equilibrios en disolución.** La misma ley vale para las reacciones en disolución acuosa, como <span class="nw">\(\ce{Fe^{3+}(aq) + SCN^-(aq) <=> FeSCN^{2+}(aq)}\),</span> cuya constante es <span class="nw">\(K_c = [\ce{FeSCN^{2+}}]/([\ce{Fe^{3+}}][\ce{SCN-}])\).</span> El agua, el disolvente, no aparece.

### El cociente de reacción

Si las concentraciones no son las de equilibrio, la misma expresión se llama **cociente de reacción**, <span class="nw">\(Q\).</span> Comparándolo con \(K_c\) se sabe hacia dónde evolucionará el sistema:

{{< margen pau >}}Cociente de reacción: P10 a).{{< /margen >}}

- <span class="nw">\(Q < K_c\):</span> hay pocos productos; la reacción avanza **hacia la derecha**.
- <span class="nw">\(Q > K_c\):</span> hay demasiados productos; avanza **hacia la izquierda**.
- <span class="nw">\(Q = K_c\):</span> el sistema está en equilibrio.

{{< margen nota "Ejemplo 6.1" >}}Para <span class="nw">\(\ce{H2 + I2 <=> 2 HI}\),</span> \(K_c = 50\) a 448 °C. Con 0,10 mol de <span class="nw">\(\ce{H2}\),</span> 0,10 de \(\ce{I2}\) y 0,50 de \(\ce{HI}\) en 1 L, <span class="nw">\(Q = 0{,}50^2/(0{,}10 \cdot 0{,}10) = 25 < K_c\):</span> se formará más \(\ce{HI}\) hasta que el cociente valga 50.{{< /margen >}}

## 6.3 Cálculos en el equilibrio

### La tabla de equilibrio

{{< margen pau >}}Problemas de equilibrio: P10 a P16.{{< /margen >}}

Casi todos los problemas se resuelven igual: se escribe debajo de la ecuación una tabla con las cantidades (o concentraciones) **iniciales**, lo que **cambia** según la estequiometría y lo que hay en el **equilibrio**. Lo que reacciona se llama <span class="nw">\(x\),</span> con los coeficientes delante.

{{< resuelto "6.2" "Concentraciones en el equilibrio" >}}
En un recipiente de 2 L se introducen 1,0 mol de \(\ce{H2}\) y 1,0 mol de \(\ce{I2}\) a 448 °C <span class="nw">(\(K_c = 50\)).</span> Calcula las concentraciones en el equilibrio.
<!-- resolucion -->
Las concentraciones iniciales son 0,50 M. Si reaccionan \(x\) mol·L⁻¹ de <span class="nw">\(\ce{H2}\):</span>

|  | \(\ce{H2}\) | \(\ce{I2}\) | \(\ce{2 HI}\) |
| :--- | :---: | :---: | :---: |
| Inicial (M) | 0,50 | 0,50 | 0 |
| Cambio | \(-x\) | \(-x\) | \(+2x\) |
| Equilibrio | \(0{,}50 - x\) | \(0{,}50 - x\) | \(2x\) |

Los dos lados tienen forma de cuadrado, así que basta con hacer la raíz cuadrada:

\[
50 = \frac{(2x)^2}{(0{,}50 - x)^2} \;\Rightarrow\; \frac{2x}{0{,}50 - x} = \sqrt{50} = 7{,}07 \;\Rightarrow\; x = 0{,}390\ \mathrm{M}
\]

En el equilibrio: \([\ce{HI}] = 0{,}780\ \mathrm{M}\) y <span class="nw">\([\ce{H2}] = [\ce{I2}] = 0{,}110\ \mathrm{M}\).</span> Comprobación: <span class="nw">\(0{,}780^2/0{,}110^2 \approx 50\).</span>
{{< /resuelto >}}

{{< margen >}}Si los dos lados no tienen la forma de un cuadrado, hay que resolver una ecuación de segundo grado.{{< /margen >}}

### El grado de disociación

{{< margen pau >}}Grado de disociación: P11 b), P12 b), P13 y P15 a).{{< /margen >}}

Cuando un compuesto se disocia, es útil el **grado de disociación**, <span class="nw">\(\alpha\):</span> la fracción de cada mol inicial que se ha disociado (si se disocia el 20 %, <span class="nw">\(\alpha = 0{,}20\)).</span> Si inicialmente hay \(c_0\) mol·L⁻¹, se disocian \(c_0\alpha\) y quedan <span class="nw">\(c_0(1-\alpha)\).</span>

{{< margen nota "Ejemplo 6.3" >}}Se introducen 0,20 mol de \(\ce{COCl2}\) en 2 L y se disocia un 20 %: <span class="nw">\(\ce{COCl2 <=> CO + Cl2}\).</span> Con <span class="nw">\(c_0 = 0{,}10\ \mathrm{M}\),</span> en el equilibrio quedan 0,080 M de \(\ce{COCl2}\) y hay 0,020 M de cada producto: <span class="nw">\(K_c = 0{,}020^2/0{,}080 = 5{,}0\cdot 10^{-3}\).</span>{{< /margen >}}

Con el grado de disociación no hace falta llamar \(x\) a lo que reacciona: es <span class="nw">\(c_0\alpha\).</span>

## 6.4 Equilibrios entre gases: K<sub>p</sub>

### Presiones parciales

{{< margen nota "Ley de Dalton" >}}La presión total de una mezcla de gases es la suma de sus presiones parciales: <span class="nw">\(p_T = \sum p_i\).</span>{{< /margen >}}

En una mezcla de gases, la **presión parcial** de cada gas es la que ejercería si ocupara él solo todo el recipiente:

{{< formula >}}p_i = \frac{n_i\,R\,T}{V} = c_i\,R\,T \qquad p_i = \chi_i\,p_T{{< /formula >}}

donde \(\chi_i = n_i / n_T\) es la fracción molar.

### La constante K<sub>p</sub>

Para los equilibrios entre gases se puede escribir la constante con las presiones parciales, en atmósferas:

{{< formula >}}K_p = \frac{p_{\ce{C}}^c\,p_{\ce{D}}^d}{p_{\ce{A}}^a\,p_{\ce{B}}^b}{{< /formula >}}

{{< margen pau >}}Relación entre \(K_p\) y <span class="nw">\(K_c\):</span> P7 a), P9 a) y casi todos los problemas P10 a P19.{{< /margen >}}

Sustituyendo \(p_i = c_i RT\) se obtiene la relación entre las dos constantes:

{{< formula >}}K_p = K_c\,(R\,T)^{\Delta n}{{< /formula >}}

donde \(\Delta n\) es la variación del número de moles **de gas** (productos menos reactivos) y <span class="nw">\(R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span> Si <span class="nw">\(\Delta n = 0\),</span> <span class="nw">\(K_p = K_c\).</span>

{{< margen nota "Ejemplo 6.4" >}}Para <span class="nw">\(\ce{COCl2(g) <=> CO(g) + Cl2(g)}\),</span> \(K_c = 5{,}0\cdot 10^{-3}\) a 600 K. Como <span class="nw">\(\Delta n = 1\),</span> <span class="nw">\(K_p = K_c\,RT\)</span> <span class="nw">\(= 5{,}0\cdot 10^{-3} \cdot 0{,}082 \cdot 600 = 0{,}246\).</span> La temperatura, siempre en kelvin.{{< /margen >}}

### Problemas con la presión total

Muchos problemas dan la presión total en el equilibrio. Como la presión es proporcional al número de moles de gas, sirve para calcular cuánto ha reaccionado. Con el grado de disociación, para <span class="nw">\(\ce{A(g) <=> B(g) + C(g)}\):</span>

|  | \(\ce{A}\) | \(\ce{B}\) | \(\ce{C}\) | Total |
| :--- | :---: | :---: | :---: | :---: |
| Moles en el equilibrio | \(n_0(1-\alpha)\) | \(n_0\alpha\) | \(n_0\alpha\) | \(n_0(1+\alpha)\) |
| Fracción molar | \(\dfrac{1-\alpha}{1+\alpha}\) | \(\dfrac{\alpha}{1+\alpha}\) | \(\dfrac{\alpha}{1+\alpha}\) | 1 |

{{< resuelto "6.5" "K<sub>p</sub> con la presión total" >}}
A 600 K y 2,0 atm de presión total, el \(\ce{COCl2}\) está disociado un 20 %. Calcula <span class="nw">\(K_p\).</span>
<!-- resolucion -->
Con las fracciones molares de la tabla y <span class="nw">\(\alpha = 0{,}20\):</span>

\[
K_p = \frac{p_{\ce{CO}}\,p_{\ce{Cl2}}}{p_{\ce{COCl2}}} = \frac{\left(\frac{\alpha}{1+\alpha}\,p_T\right)^2}{\frac{1-\alpha}{1+\alpha}\,p_T} = \frac{\alpha^2\,p_T}{1-\alpha^2}
\]

\[
K_p = \frac{0{,}04 \cdot 2{,}0}{0{,}96} = 0{,}083
\]
{{< /resuelto >}}

## 6.5 Equilibrios heterogéneos

{{< margen pau >}}Equilibrios heterogéneos: P2, P6, P9 c) y P17 a P19.{{< /margen >}}

En un **equilibrio heterogéneo** intervienen sustancias en fases distintas, por ejemplo sólidos y gases:

\[
\ce{CaCO3(s) <=> CaO(s) + CO2(g)}
\]

La concentración de un sólido o un líquido puro es constante (depende solo de su densidad), así que **los sólidos y los líquidos puros no aparecen en la constante**:

\[
K_c = [\ce{CO2}] \qquad K_p = p_{\ce{CO2}}
\]

{{< margen error >}}Incluir los sólidos en \(K_c\) o en <span class="nw">\(\Delta n\).</span> En la relación \(K_p = K_c(RT)^{\Delta n}\) solo cuentan los moles de gas.{{< /margen >}}

A una temperatura dada, la presión de \(\ce{CO2}\) en equilibrio con el carbonato es siempre la misma, haya mucho o poco sólido, siempre que quede algo de cada uno.

{{< resuelto "6.6" "Descomposición del hidrogenosulfuro de amonio" >}}
Para <span class="nw">\(\ce{NH4HS(s) <=> NH3(g) + H2S(g)}\),</span> \(K_p = 0{,}11\) a 25 °C. Si se coloca \(\ce{NH4HS}\) en un recipiente vacío, ¿cuál es la presión total en el equilibrio? Calcula <span class="nw">\(K_c\).</span>
<!-- resolucion -->
Los dos gases se forman mol a mol, así que <span class="nw">\(p_{\ce{NH3}} = p_{\ce{H2S}} = p\):</span>

\[
K_p = p^2 = 0{,}11 \;\Rightarrow\; p = 0{,}33\ \mathrm{atm} \qquad p_T = 2p = 0{,}66\ \mathrm{atm}
\]

Con <span class="nw">\(\Delta n = 2\):</span> \(K_c = K_p / (RT)^2\) <span class="nw">\(= 0{,}11 / (0{,}082 \cdot 298)^2 = 1{,}8\cdot 10^{-4}\).</span>
{{< /resuelto >}}

## 6.6 El principio de Le Chatelier

{{< clave "Principio de Le Chatelier" >}}
Si en un sistema en equilibrio se modifica alguno de los factores que lo determinan (concentración, presión o temperatura), el sistema evoluciona en el sentido que contrarresta esa modificación, hasta alcanzar un nuevo equilibrio.
{{< /clave >}}

{{< margen pau >}}Le Chatelier: P1 a P6, P8, P9 b) y c).{{< /margen >}}

### Cambios de concentración

Si se **añade** un reactivo o se **retira** un producto, el equilibrio se desplaza hacia la derecha, consumiendo parte de lo añadido o reponiendo lo retirado. Al revés, si se añade un producto o se retira un reactivo. \(K_c\) no cambia: el sistema se reajusta hasta que el cociente vuelve a valer <span class="nw">\(K_c\).</span>

{{< figura src="lechatelier.svg" alt="Gráfica de concentraciones frente al tiempo para H2, I2 y HI en equilibrio. En un instante, marcado con una línea discontinua, la concentración de H2 sube de golpe; después baja un poco, la de I2 baja y la de HI sube, hasta que las tres vuelven a ser constantes." ancho="390" pie="Al añadir \(\ce{H2}\) al equilibrio \(\ce{H2 + I2 <=> 2 HI}\), parte del \(\ce{H2}\) añadido reacciona con \(\ce{I2}\) y se forma más \(\ce{HI}\), hasta alcanzar un nuevo equilibrio." >}}

### Cambios de presión o de volumen

{{< margen >}}En un equilibrio heterogéneo solo se cuentan los moles de gas: en <span class="nw">\(\ce{3 Fe(s) + 4 H2O(g) <=> Fe3O4(s) + 4 H2(g)}\),</span> <span class="nw">\(\Delta n = 0\).</span>{{< /margen >}}

Al **reducir el volumen** (aumentar la presión) a temperatura constante, el equilibrio se desplaza hacia donde hay **menos moles de gas**, porque así disminuye la presión. Al aumentar el volumen, hacia donde hay más. Si los dos miembros tienen los mismos moles de gas <span class="nw">(\(\Delta n = 0\)),</span> no se desplaza.

{{< margen error >}}Pensar que añadir un gas inerte a volumen constante desplaza el equilibrio. Aumenta la presión total, pero no las presiones parciales ni las concentraciones de los gases que reaccionan: no pasa nada.{{< /margen >}}

**Gas inerte.** Si se añade un gas que no reacciona (helio, argón) a volumen constante, las concentraciones no cambian y el equilibrio no se desplaza.

### Cambios de temperatura

Es el único factor que **cambia el valor de la constante**. Al **aumentar la temperatura**, el equilibrio se desplaza en el sentido **endotérmico**, que absorbe calor; al enfriar, en el sentido exotérmico.

- Reacción directa endotérmica <span class="nw">(\(\Delta H > 0\)):</span> al calentar, \(K\) aumenta y se forman más productos.
- Reacción directa exotérmica <span class="nw">(\(\Delta H < 0\)):</span> al calentar, \(K\) disminuye y se forman menos productos.

### Catalizadores

Un catalizador acelera por igual la reacción directa y la inversa: hace que el equilibrio se alcance antes, pero **no lo desplaza** ni cambia la constante.

| Cambio | El equilibrio se desplaza | ¿Cambia \(K\)? |
| :--- | :--- | :---: |
| Añadir un reactivo o retirar un producto | hacia los productos | no |
| Añadir un producto o retirar un reactivo | hacia los reactivos | no |
| Reducir el volumen (más presión) | hacia menos moles de gas | no |
| Aumentar el volumen (menos presión) | hacia más moles de gas | no |
| Calentar | en el sentido endotérmico | sí |
| Enfriar | en el sentido exotérmico | sí |
| Catalizador o gas inerte a \(V\) constante | no se desplaza | no |

{{< resuelto "6.7" "El método de contacto" >}}
El ácido sulfúrico se fabrica oxidando el <span class="nw">\(\ce{SO2}\):</span> <span class="nw">\(\ce{2 SO2(g) + O2(g) <=> 2 SO3(g)}\),</span> <span class="nw">\(\Delta H < 0\).</span> Razona qué condiciones favorecen la formación de <span class="nw">\(\ce{SO3}\).</span>
<!-- resolucion -->
*Temperatura*: la reacción directa es exotérmica, así que el rendimiento es mayor a temperatura baja. *Presión*: se pasa de 3 a 2 moles de gas; una presión alta la desplaza hacia el <span class="nw">\(\ce{SO3}\).</span> *Concentraciones*: un exceso de oxígeno (aire) y retirar el \(\ce{SO3}\) a medida que se forma también desplazan el equilibrio hacia la derecha. *Catalizador* <span class="nw">(\(\ce{V2O5}\)):</span> no cambia el rendimiento, pero permite trabajar a unos 450 °C, temperatura a la que la reacción es lo bastante rápida.
{{< /resuelto >}}

### Equilibrio y velocidad en la industria

{{< margen nota "Fritz Haber" >}}Recibió el premio Nobel en 1918 por la síntesis del amoníaco. Hoy la mitad de los fertilizantes del mundo se fabrican con su proceso.{{< /margen >}}

En la síntesis del amoníaco, <span class="nw">\(\ce{N2(g) + 3 H2(g) <=> 2 NH3(g)}\),</span> con <span class="nw">\(\Delta H < 0\),</span> el equilibrio se ve favorecido por una presión alta (de 4 a 2 moles de gas) y una temperatura baja. Pero a temperatura baja la reacción es lentísima. El **proceso Haber-Bosch** busca un compromiso: unos 450 °C, presiones de 200 atm o más, un catalizador de hierro y la retirada continua del amoníaco, que se licúa y se separa, mientras el \(\ce{N2}\) y el \(\ce{H2}\) sin reaccionar vuelven al reactor.

{{< ampliacion "La constante de equilibrio y la energía de Gibbs" >}}
La constante de equilibrio está relacionada con la energía de Gibbs estándar del tema 4: <span class="nw">\(\Delta G^\circ = -RT\ln K\).</span> Si <span class="nw">\(\Delta G^\circ < 0\),</span> \(K > 1\) y en el equilibrio predominan los productos; si <span class="nw">\(\Delta G^\circ > 0\),</span> \(K < 1\) y predominan los reactivos. Por eso una reacción «no espontánea» en condiciones estándar también produce algo de producto: lo que dice \(\Delta G^\circ\) es hacia dónde está desplazado el equilibrio.
{{< /ampliacion >}}

## 6.7 Equilibrios de solubilidad

### Solubilidad y producto de solubilidad

La **solubilidad**, <span class="nw">\(s\),</span> de una sustancia es la máxima cantidad que se puede disolver en una cantidad de disolvente a una temperatura dada. Se expresa en g·L⁻¹ o en mol·L⁻¹ (solubilidad molar). Una disolución que contiene esa cantidad está **saturada**.

{{< figura src="saturada.svg" alt="Un vaso con sólido sin disolver en el fondo e iones positivos y negativos repartidos por la disolución. Dos flechas opuestas indican la disolución del sólido y la precipitación de los iones." ancho="310" pie="En una disolución saturada, el sólido se disuelve y los iones precipitan a la misma velocidad: es un equilibrio heterogéneo." >}}

Las sales poco solubles, como el cloruro de plata, se disocian en iones cuando se disuelven. En la disolución saturada se establece un equilibrio heterogéneo entre el sólido y los iones:

\[
\ce{AgCl(s) <=> Ag^+(aq) + Cl^-(aq)} \qquad K_s = [\ce{Ag+}][\ce{Cl-}]
\]

{{< margen pau >}}Expresión de \(K_s\) y relación con <span class="nw">\(s\):</span> P20 a), P21 a) y P23 b).{{< /margen >}}

Su constante es el **producto de solubilidad**, <span class="nw">\(K_s\).</span> Como en cualquier equilibrio heterogéneo, el sólido no aparece. Solo depende de la temperatura.

### Relación entre s y K<sub>s</sub>

Si en un litro se disuelven \(s\) moles de sal, las concentraciones de los iones dependen de la fórmula:

| Tipo | Ejemplo | Iones | \(K_s\) |
| :--- | :--- | :--- | :--- |
| AB | \(\ce{AgCl}\) | <span class="nw">\(\ce{Ag+}\):</span> \(s\) · <span class="nw">\(\ce{Cl-}\):</span> \(s\) | \(s^2\) |
| AB₂ | <span class="nw">\(\ce{PbI2}\),</span> \(\ce{Mg(OH)2}\) | <span class="nw">\(\ce{Pb^{2+}}\):</span> \(s\) · <span class="nw">\(\ce{I-}\):</span> \(2s\) | \(4s^3\) |
| A₂B | \(\ce{Ag2CrO4}\) | <span class="nw">\(\ce{Ag+}\):</span> \(2s\) · <span class="nw">\(\ce{CrO4^{2-}}\):</span> \(s\) | \(4s^3\) |
| AB₃ | \(\ce{Al(OH)3}\) | <span class="nw">\(\ce{Al^{3+}}\):</span> \(s\) · <span class="nw">\(\ce{OH-}\):</span> \(3s\) | \(27s^4\) |

{{< margen error >}}Olvidar que la concentración de un ion es \(2s\) o <span class="nw">\(3s\),</span> o no elevarla al cuadrado o al cubo. En <span class="nw">\(\ce{PbI2}\),</span> \([\ce{I-}] = 2s\) y en \(K_s\) aparece <span class="nw">\((2s)^2\).</span>{{< /margen >}}

{{< resuelto "6.8" "Solubilidad a partir de K<sub>s</sub>" >}}
Calcula la solubilidad molar del \(\ce{AgCl}\) \((K_s = 1{,}8\cdot 10^{-10})\) y del \(\ce{Mg(OH)2}\) <span class="nw">\((K_s = 5{,}6\cdot 10^{-12})\).</span> ¿Cuál es más soluble?
<!-- resolucion -->
<span class="nw">\(\ce{AgCl}\):</span> <span class="nw">\(s^2 = 1{,}8\cdot 10^{-10}\),</span> así que <span class="nw">\(s = 1{,}3\cdot 10^{-5}\ \mathrm{M}\).</span>

<span class="nw">\(\ce{Mg(OH)2}\):</span> <span class="nw">\(4s^3 = 5{,}6\cdot 10^{-12}\),</span> así que <span class="nw">\(s = \sqrt[3]{1{,}4\cdot 10^{-12}} = 1{,}1\cdot 10^{-4}\ \mathrm{M}\).</span>

El hidróxido de magnesio es casi diez veces más soluble, aunque su \(K_s\) es menor.
{{< /resuelto >}}

{{< margen >}}Solo se pueden comparar solubilidades a partir de los \(K_s\) si las sales son del mismo tipo (las dos AB, las dos AB₂…).{{< /margen >}}

## 6.8 Precipitación e ion común

### ¿Se forma precipitado?

{{< margen pau >}}Predecir la precipitación: P21 c) y P25 b).{{< /margen >}}

Al mezclar dos disoluciones que contienen los iones de una sal poco soluble, se calcula el **producto iónico**, <span class="nw">\(Q\),</span> con las concentraciones **después de mezclar** (cada una se diluye en el volumen total):

- <span class="nw">\(Q > K_s\):</span> la disolución está sobresaturada y **precipita** sal hasta que <span class="nw">\(Q = K_s\).</span>
- <span class="nw">\(Q \leq K_s\):</span> no se forma precipitado.

{{< resuelto "6.9" "¿Precipita el cloruro de plata?" >}}
Se mezclan 50 mL de \(\ce{AgNO3}\) \(1{,}0\cdot 10^{-4}\ \mathrm{M}\) con 50 mL de \(\ce{NaCl}\) <span class="nw">\(1{,}0\cdot 10^{-4}\ \mathrm{M}\).</span> ¿Se forma precipitado? <span class="nw">\(K_s(\ce{AgCl}) = 1{,}8\cdot 10^{-10}\).</span>
<!-- resolucion -->
Al mezclar, el volumen se duplica: <span class="nw">\([\ce{Ag+}] = [\ce{Cl-}] = 5{,}0\cdot 10^{-5}\ \mathrm{M}\).</span>

\[
Q = [\ce{Ag+}][\ce{Cl-}] = (5{,}0\cdot 10^{-5})^2 = 2{,}5\cdot 10^{-9} > K_s
\]

Se forma precipitado de <span class="nw">\(\ce{AgCl}\).</span>
{{< /resuelto >}}

{{< margen error >}}Olvidar la dilución: al mezclar volúmenes iguales, las concentraciones se reducen a la mitad.{{< /margen >}}

### El efecto del ion común

{{< margen pau >}}Ion común: P20 d), P21 b), P22 b), P23 a) y c), P24 b), P26 b), P27 b) y P28 b).{{< /margen >}}

Si a una disolución saturada de una sal se le añade otra sal soluble que tiene un ion en común (por ejemplo, \(\ce{NaCl}\) a una disolución de <span class="nw">\(\ce{AgCl}\)),</span> aumenta la concentración de ese ion y, según el principio de Le Chatelier, el equilibrio se desplaza hacia el sólido: precipita sal. **La solubilidad disminuye en presencia de un ion común**.

{{< margen nota "Ejemplo 6.10" >}}En \(\ce{NaCl}\) 0,10 M, <span class="nw">\([\ce{Cl-}] = 0{,}10 + s \approx 0{,}10\ \mathrm{M}\)</span> <span class="nw">(\(s\)</span> es despreciable; conviene comprobarlo al final). La solubilidad del \(\ce{AgCl}\) es <span class="nw">\(s = 1{,}8\cdot 10^{-10}/0{,}10 = 1{,}8\cdot 10^{-9}\ \mathrm{M}\):</span> unas diez mil veces menor que en agua pura.{{< /margen >}}

### El efecto del pH en los hidróxidos

{{< margen pau >}}pH y solubilidad: P21 d) y P24.{{< /margen >}}

La solubilidad de un hidróxido poco soluble depende del pH. Si se añade un ácido, los \(\ce{H3O+}\) neutralizan los <span class="nw">\(\ce{OH-}\),</span> su concentración disminuye y el equilibrio \(\ce{M(OH)2(s) <=> M^{2+}(aq) + 2 OH^-(aq)}\) se desplaza hacia la derecha: el hidróxido **se disuelve más a pH bajo**. Si se añade una base, el \(\ce{OH-}\) es un ion común y la solubilidad disminuye. Por eso el \(\ce{Mg(OH)2}\) de los antiácidos se disuelve en el ácido del estómago.

**Aplicaciones.** Los equilibrios de solubilidad explican la formación de estalactitas y de cálculos renales (de oxalato de calcio), la protección del esmalte dental con fluoruros (el fluoroapatito es menos soluble que la hidroxiapatita) y la eliminación de iones metálicos del agua haciéndolos precipitar.

## Así lo pregunta la PAU {.pau}

Seis de las 28 preguntas de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="1" ref="Junio 2026 · Suplente 2" apartado="Pregunta 2A" >}}
El proceso Haber-Bosch es uno de los más eficientes para la obtención de amoniaco, y se basa en el siguiente equilibrio: <span class="nw">\(\ce{3 H2(g) + N2(g) <=> 2 NH3(g)}\),</span> <span class="nw">\(\Delta H^\circ = -46\ \mathrm{kJ\,mol^{-1}}\).</span> Razone si cada una de las siguientes modificaciones del sistema favorece o no la producción de amoniaco: *a)* Una disminución del volumen del reactor a temperatura constante. *b)* La retirada de amoniaco. *c)* El aumento de la temperatura en el reactor. *d)* El aumento de la concentración de <span class="nw">\(\ce{H2(g)}\).</span>
<!-- solucion -->
*a)* Sí: el equilibrio se desplaza hacia menos moles de gas (de 4 a 2). *b)* Sí: se desplaza hacia la derecha para reponerlo. *c)* No: la reacción directa es exotérmica, así que se desplaza hacia la izquierda (y \(K\) disminuye). *d)* Sí: se desplaza hacia la derecha.
{{< /pau >}}

{{< pau n="7" ref="Julio 2023 · Titular" apartado="Pregunta B2" >}}
Justifique si las siguientes afirmaciones son verdaderas o falsas: *a)* En una reacción entre gases del tipo: <span class="nw">\(\ce{A(g) + 2 B(g) <=> 2 C(g)}\);</span> los valores de \(K_c\) y \(K_p\) son iguales. *b)* Para una reacción endotérmica en equilibrio, se produce un incremento de la cantidad de productos al aumentar la temperatura. *c)* Cuando una mezcla de reacción alcanza el equilibrio la formación de productos se detiene.
<!-- solucion -->
*a)* Falsa: <span class="nw">\(\Delta n = 2 - 3 = -1\),</span> así que <span class="nw">\(K_p = K_c\,(RT)^{-1}\).</span> *b)* Verdadera: al calentar, el equilibrio se desplaza en el sentido endotérmico, hacia los productos. *c)* Falsa: el equilibrio es dinámico; las reacciones directa e inversa siguen ocurriendo a la misma velocidad.
{{< /pau >}}

{{< pau n="13" ref="Julio 2024 · Titular" apartado="Pregunta C1" >}}
Se introduce 0,1 mol de \(\ce{PCl5}\) en un matraz cerrado de 0,5 L y se calienta a 525 ºC, disociándose un 48 % según la siguiente reacción: <span class="nw">\(\ce{PCl5(g) <=> PCl3(g) + Cl2(g)}\).</span> Calcule: *a)* Las concentraciones de los gases en el equilibrio y el valor de \(K_C\) a esa temperatura. *b)* La presión total en el interior del matraz cuando se alcanza el equilibrio y el valor de \(K_P\) a esa temperatura. Dato: <span class="nw">\(R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span>
<!-- solucion -->
*a)* \(c_0 = 0{,}1/0{,}5 = 0{,}20\ \mathrm{M}\) y <span class="nw">\(\alpha = 0{,}48\):</span> <span class="nw">\([\ce{PCl5}] = 0{,}20 \cdot 0{,}52 = 0{,}104\ \mathrm{M}\);</span> <span class="nw">\([\ce{PCl3}] = [\ce{Cl2}] = 0{,}20 \cdot 0{,}48 = 0{,}096\ \mathrm{M}\).</span> <span class="nw">\(K_C = 0{,}096^2/0{,}104 = 0{,}089\).</span>

*b)* \(n_T = 0{,}1\,(1 + 0{,}48) = 0{,}148\) mol y <span class="nw">\(T = 798\ \mathrm{K}\):</span> <span class="nw">\(p_T = 0{,}148 \cdot 0{,}082 \cdot 798/0{,}5 = 19{,}4\ \mathrm{atm}\).</span> Con <span class="nw">\(\Delta n = 1\):</span> <span class="nw">\(K_P = 0{,}089 \cdot 0{,}082 \cdot 798 = 5{,}8\).</span>
{{< /pau >}}

{{< pau n="19" ref="Junio 2024 · Suplente" apartado="Pregunta C1" >}}
Se introducen 2 g de \(\ce{CaCO3}\) en un recipiente de 2 L y se calienta a 800 ºC estableciéndose el siguiente equilibrio: <span class="nw">\(\ce{CaCO3(s) <=> CaO(s) + CO2(g)}\).</span> Calcule: *a)* Las constantes \(K_P\) y \(K_C\) a esa temperatura si la presión en el equilibrio es de 0,236 atm. *b)* Los gramos de \(\ce{CaCO3}\) y de \(\ce{CaO}\) que hay en el recipiente después de que se alcance el equilibrio. Datos: Masas atómicas relativas: Ca = 40; O = 16; C = 12; <span class="nw">\(R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span>
<!-- solucion -->
*a)* Solo el \(\ce{CO2}\) es gas: <span class="nw">\(K_P = p_{\ce{CO2}} = 0{,}236\).</span> Con \(\Delta n = 1\) y <span class="nw">\(T = 1073\ \mathrm{K}\):</span> <span class="nw">\(K_C = 0{,}236/(0{,}082 \cdot 1073) = 2{,}68\cdot 10^{-3}\).</span>

*b)* Moles de <span class="nw">\(\ce{CO2}\):</span> <span class="nw">\(2{,}68\cdot 10^{-3} \cdot 2 = 5{,}36\cdot 10^{-3}\) mol,</span> que son los de \(\ce{CaCO3}\) descompuestos y los de \(\ce{CaO}\) formados. Había 2/100 = 0,020 mol de <span class="nw">\(\ce{CaCO3}\):</span> quedan 0,0146 mol, 1,46 g. De \(\ce{CaO}\) hay <span class="nw">\(5{,}36\cdot 10^{-3} \cdot 56 = 0{,}30\) g.</span>
{{< /pau >}}

{{< pau n="21" ref="Julio 2025 · Titular" apartado="Pregunta 2B" >}}
La \(K_S\) del \(\ce{Ca(OH)2}\) a 25 °C es <span class="nw">\(5\cdot 10^{-6}\).</span> *a)* A partir del equilibrio correspondiente, escriba la expresión del producto de solubilidad en función de la solubilidad molar. *b)* Razone si la solubilidad del \(\ce{Ca(OH)2}\) en agua aumentará al añadir <span class="nw">\(\ce{CaCl2}\).</span> *c)* Justifique si se producirá precipitado de \(\ce{Ca(OH)2}\) en una disolución a 25 °C en la que \([\ce{Ca^{2+}}] = 10^{-1}\ \mathrm{M}\) y <span class="nw">\([\ce{OH-}] = 10^{-2}\ \mathrm{M}\).</span> *d)* Razone cómo varía la solubilidad al disminuir el pH de una disolución de <span class="nw">\(\ce{Ca(OH)2}\).</span>
<!-- solucion -->
*a)* <span class="nw">\(\ce{Ca(OH)2(s) <=> Ca^{2+}(aq) + 2 OH^-(aq)}\):</span> <span class="nw">\(K_S = s\,(2s)^2 = 4s^3\).</span> *b)* No: el \(\ce{Ca^{2+}}\) es un ion común; el equilibrio se desplaza hacia el sólido y la solubilidad disminuye. *c)* <span class="nw">\(Q = 10^{-1} \cdot (10^{-2})^2 = 10^{-5} > K_S\):</span> precipita. *d)* Aumenta: al bajar el pH, los \(\ce{H3O+}\) neutralizan los <span class="nw">\(\ce{OH-}\)</span> y el equilibrio se desplaza hacia la derecha.
{{< /pau >}}

{{< pau n="27" ref="Junio 2023 · Titular" apartado="Pregunta C2" >}}
A 25 °C, la constante del producto de solubilidad del \(\ce{PbSO4}\) es <span class="nw">\(K_s = 1{,}6\cdot 10^{-8}\).</span> Basándose en las reacciones químicas correspondientes, calcule: *a)* La solubilidad del \(\ce{PbSO4}\) en agua a 25 °C, expresada en mg·L⁻¹. *b)* La masa de \(\ce{PbSO4}\) que se podrá disolver como máximo en 2 L de una disolución acuosa de \(\ce{Na2SO4}\) 0,01 M a 25 °C. Datos: Masas atómicas relativas: Pb = 207,2; S = 32; O = 16.
<!-- solucion -->
*a)* <span class="nw">\(\ce{PbSO4(s) <=> Pb^{2+}(aq) + SO4^{2-}(aq)}\):</span> <span class="nw">\(K_s = s^2\),</span> <span class="nw">\(s = 1{,}26\cdot 10^{-4}\ \mathrm{M}\).</span> Con \(M = 303{,}2\) g/mol: <span class="nw">\(0{,}0384\ \mathrm{g\,L^{-1}} = 38{,}4\ \mathrm{mg\,L^{-1}}\).</span>

*b)* Ion común: <span class="nw">\([\ce{SO4^{2-}}] \approx 0{,}01\ \mathrm{M}\),</span> <span class="nw">\(s = 1{,}6\cdot 10^{-8}/0{,}01 = 1{,}6\cdot 10^{-6}\ \mathrm{M}\).</span> En 2 L: <span class="nw">\(3{,}2\cdot 10^{-6}\) mol</span> <span class="nw">\(\cdot\ 303{,}2 = 9{,}7\cdot 10^{-4}\) g,</span> unos 0,97 mg.
{{< /pau >}}

Las 28 preguntas de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Equilibrio dinámico**

Las reacciones directa e inversa ocurren a la misma velocidad; las concentraciones son constantes, no iguales.

**Constante de equilibrio**

<span class="nw">\(K_c = \frac{[\ce{C}]^c[\ce{D}]^d}{[\ce{A}]^a[\ce{B}]^b}\):</span> exponentes = coeficientes. Solo depende de <span class="nw">\(T\).</span>

Cociente <span class="nw">\(Q\):</span> <span class="nw">\(Q < K\),</span> hacia la derecha · <span class="nw">\(Q > K\),</span> hacia la izquierda.

Invertir la ecuación: <span class="nw">\(1/K\).</span> Multiplicar por <span class="nw">\(n\):</span> <span class="nw">\(K^n\).</span>

**Cálculos**

Tabla inicial · cambio · equilibrio. Grado de disociación: se disocian <span class="nw">\(c_0\alpha\),</span> quedan <span class="nw">\(c_0(1-\alpha)\).</span>

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Gases</p><p><span class="nw">\(p_i = c_i RT = \chi_i\,p_T\)</span> · <span class="nw">\(K_p = K_c\,(RT)^{\Delta n}\),</span> con \(\Delta n\) de moles de gas.</p></div>
<!-- columna -->
**Equilibrios heterogéneos**

Los sólidos y los líquidos puros no aparecen en \(K\) ni cuentan en <span class="nw">\(\Delta n\).</span>

**Le Chatelier**

El sistema contrarresta el cambio. Más reactivo → derecha · menos volumen → menos moles de gas · calentar → sentido endotérmico (y cambia <span class="nw">\(K\))</span> · catalizador o gas inerte a \(V\) constante → nada.

**Solubilidad**

AB: <span class="nw">\(K_s = s^2\)</span> · AB₂ y A₂B: <span class="nw">\(K_s = 4s^3\)</span> · AB₃: <span class="nw">\(K_s = 27s^4\).</span>

Precipita si <span class="nw">\(Q > K_s\),</span> con las concentraciones ya mezcladas.

**Ideas que suelen preguntar**

- El ion común disminuye la solubilidad.
- Los hidróxidos se disuelven más a pH bajo.
- Añadir más sólido a una disolución saturada no cambia nada.
- \(K_p\) es menor que \(K_c\) si \(\Delta n < 0\) (con <span class="nw">\(RT > 1\)).</span>
{{< /resumen >}}
