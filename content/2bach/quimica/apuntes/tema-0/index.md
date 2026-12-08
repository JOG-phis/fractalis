---
title: "Tema 0: Formulación y cálculos químicos"
description: "Tema 0 de Química de 2º de Bachillerato (repaso de 1º): formulación inorgánica según la IUPAC 2005, el mol, los gases, las disoluciones, la estequiometría (reactivo limitante, riqueza y rendimiento) y cómo lo pregunta la PAU de Andalucía."
summary: "Repaso de 1º: formulación inorgánica, mol, gases, disoluciones y cálculos con reacciones, con ejercicios de la PAU."
date: 2026-12-01
weight: 1                           # el tema 0 no puede llevar weight 0 (Hugo lo trata como «sin peso» y lo manda al final)
tema: 0
materia: ["quimica"]
pdf: "apuntes-formulacion-calculos.pdf"
paginas: 18
tags: ["formulación inorgánica", "mol", "gases", "disoluciones", "estequiometría"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Repaso de 1º de Bachillerato"
  pregunta: "¿Cuánto ácido clorhídrico comercial hay que medir para preparar un cuarto de litro de disolución 0,5 molar?"
  texto: "Antes de hablar de átomos, enlaces o equilibrios hay que saber dos cosas: escribir y leer las fórmulas, y contar partículas en moles. Con eso se resuelve la mitad de cualquier problema de química."
  figura: "apertura.svg"
  figura_alt: "Arriba, un frasco de ácido clorhídrico comercial (37 %, 1,19 g/mL), una pipeta con la que se miden 10,4 mL y un matraz aforado de 250 mL con la disolución 0,5 M. Abajo, la ruta de los moles: gramos de A, entre la masa molar, moles de A; con los coeficientes, moles de B; por la masa molar, gramos de B."
  cita:
    texto: "Nada se crea, ni en las operaciones del arte ni en las de la naturaleza, y puede establecerse como principio que en toda operación hay una cantidad igual de materia antes y después de la operación."
    autor: "Antoine Lavoisier"
    obra: "*Tratado elemental de química*, 1789"
  pau:
    n: 42
    de: 42
    texto: "exámenes de Andalucía desde 2020 piden nombrar o formular compuestos inorgánicos. Y casi todos los problemas empiezan con un cálculo de moles."
---

{{< katex >}}

## 0.1 Formulación inorgánica

{{< margen pau >}}Hasta 2024, la pregunta A1 o A2: seis compuestos, casi siempre cuatro inorgánicos y dos orgánicos. Desde 2025, el último apartado de la pregunta 5. Practícalo con P1 a P6.{{< /margen >}}

En la PAU se nombra y se formula según las recomendaciones de la IUPAC de 2005. Este apartado es un repaso de lo que ya sabes de 4º de ESO y de 1º de Bachillerato, ordenado para consultarlo rápido: primero los números de oxidación, después las tres formas de nombrar y, por último, cada familia de compuestos.

### Números de oxidación

El **número de oxidación** de un elemento en un compuesto es la carga que tendría cada átomo si todos los enlaces fueran iónicos. Para calcularlo se aplican cuatro reglas:

- En las sustancias simples <span class="nw">(\(\ce{Fe}\),</span> <span class="nw">\(\ce{O2}\),</span> <span class="nw">\(\ce{P4}\))</span> vale cero.
- El oxígeno actúa con <span class="nw">\(-2\),</span> salvo en los peróxidos \((-1)\) y frente al flúor.
- El hidrógeno actúa con \(+1\) frente a los no metales y con \(-1\) en los hidruros metálicos.
- La suma de los números de oxidación es cero en un compuesto neutro e igual a la carga en un ion.

{{< margen error >}}Confundir el número de oxidación del átomo central con la carga del ion. En \(\ce{SO4^2-}\) el azufre actúa con <span class="nw">\(+6\);</span> la carga del ion es <span class="nw">\(2-\).</span>{{< /margen >}}
{{< margen >}}Con estas reglas, en <span class="nw">\(\ce{K2Cr2O7}\):</span> <span class="nw">\(2(+1) + 2x + 7(-2) = 0\),</span> así que el cromo actúa con <span class="nw">\(x = +6\).</span>{{< /margen >}}

Los números de oxidación más habituales en la PAU son estos:

| Metales | | N.º de oxidación |
| :--- | :--- | :--- |
| **Grupo 1 y plata** | <span class="nw">\(\ce{Li}\),</span> <span class="nw">\(\ce{Na}\),</span> <span class="nw">\(\ce{K}\),</span> <span class="nw">\(\ce{Rb}\),</span> <span class="nw">\(\ce{Cs}\),</span> \(\ce{Ag}\) | \(+1\) |
| **Grupo 2, cinc y cadmio** | <span class="nw">\(\ce{Be}\),</span> <span class="nw">\(\ce{Mg}\),</span> <span class="nw">\(\ce{Ca}\),</span> <span class="nw">\(\ce{Sr}\),</span> <span class="nw">\(\ce{Ba}\),</span> <span class="nw">\(\ce{Zn}\),</span> \(\ce{Cd}\) | \(+2\) |
| **Aluminio** | \(\ce{Al}\) | \(+3\) |
| **Cobre y mercurio** | <span class="nw">\(\ce{Cu}\),</span> \(\ce{Hg}\) | <span class="nw">\(+1\),</span> \(+2\) |
| **Oro** | \(\ce{Au}\) | <span class="nw">\(+1\),</span> \(+3\) |
| **Hierro, cobalto, níquel** | <span class="nw">\(\ce{Fe}\),</span> <span class="nw">\(\ce{Co}\),</span> \(\ce{Ni}\) | <span class="nw">\(+2\),</span> \(+3\) |
| **Estaño, plomo, platino** | <span class="nw">\(\ce{Sn}\),</span> <span class="nw">\(\ce{Pb}\),</span> \(\ce{Pt}\) | <span class="nw">\(+2\),</span> \(+4\) |
| **Cromo** | \(\ce{Cr}\) | <span class="nw">\(+2\),</span> <span class="nw">\(+3\),</span> \(+6\) |
| **Manganeso** | \(\ce{Mn}\) | <span class="nw">\(+2\),</span> <span class="nw">\(+3\),</span> <span class="nw">\(+4\),</span> <span class="nw">\(+6\),</span> \(+7\) |

| No metales | | Negativo · positivos |
| :--- | :--- | :--- |
| **Halógenos** | \(\ce{F}\) (solo <span class="nw">\(-1\));</span> <span class="nw">\(\ce{Cl}\),</span> <span class="nw">\(\ce{Br}\),</span> \(\ce{I}\) | \(-1\) · <span class="nw">\(+1\),</span> <span class="nw">\(+3\),</span> <span class="nw">\(+5\),</span> \(+7\) |
| **Anfígenos** | \(\ce{O}\) <span class="nw">\((-2)\);</span> <span class="nw">\(\ce{S}\),</span> <span class="nw">\(\ce{Se}\),</span> \(\ce{Te}\) | \(-2\) · <span class="nw">\(+4\),</span> \(+6\) |
| **Nitrogenoideos** | <span class="nw">\(\ce{N}\);</span> <span class="nw">\(\ce{P}\),</span> <span class="nw">\(\ce{As}\),</span> \(\ce{Sb}\) | \(-3\) · <span class="nw">\(+3\),</span> \(+5\) |
| **Carbonoideos** | <span class="nw">\(\ce{C}\),</span> \(\ce{Si}\) | \(-4\) · \(+4\) |
| **Boro** | \(\ce{B}\) | \(-3\) · \(+3\) |

### Tres maneras de nombrar

{{< margen pau >}}En la PAU vale cualquier nombre correcto de la IUPAC. Si el enunciado da un nombre, escribe solo la fórmula; si da la fórmula, basta un nombre.{{< /margen >}}

La IUPAC admite tres nomenclaturas para los compuestos binarios y los hidróxidos. Las tres describen el mismo compuesto; lo que cambia es cómo se indica la proporción de los elementos:

| Nomenclatura | Cómo indica la proporción | \(\ce{Fe2O3}\) |
| :--- | :--- | :--- |
| **De composición** | Prefijos multiplicadores: mono-, di-, tri-, tetra-, penta-, hexa-, hepta-… | trióxido de dihierro |
| **Con número de oxidación** | Número de oxidación del elemento en romanos, entre paréntesis y sin espacio | óxido de hierro(III) |
| **Con número de carga** | Carga del catión en arábigos, con su signo | óxido de hierro(3+) |

Las dos últimas solo se usan si el elemento que se escribe a la izquierda es un metal, y si el metal tiene un solo número de oxidación no se indica: \(\ce{Al2O3}\) es *óxido de aluminio*. Para los compuestos entre dos no metales se usan los prefijos: \(\ce{N2O5}\) es *pentaóxido de dinitrógeno*.

**El orden de escritura.** En la fórmula se escribe primero el elemento menos electronegativo; en el nombre se lee al revés: *cloruro de sodio*, <span class="nw">\(\ce{NaCl}\).</span> La IUPAC fija el orden con una secuencia de electronegatividades en la que el oxígeno va detrás de los halógenos, que son más electronegativos que él. Por eso las combinaciones de oxígeno y halógeno son *haluros de oxígeno*: <span class="nw">\(\ce{OF2}\),</span> <span class="nw">\(\ce{O3Cl2}\).</span>

### Compuestos binarios

{{< margen pau >}}\(\ce{O3Cl2}\) y \(\ce{O3I2}\) han salido en P4 y P3: se nombran como haluros de oxígeno.{{< /margen >}}

| Tipo | Fórmula | Ejemplos |
| :--- | :--- | :--- |
| **Óxidos** | \(\mathrm{X_2O}_n\) | <span class="nw">\(\ce{Fe2O3}\):</span> óxido de hierro(III); <span class="nw">\(\ce{PbO2}\):</span> óxido de plomo(IV); <span class="nw">\(\ce{N2O5}\):</span> pentaóxido de dinitrógeno; <span class="nw">\(\ce{Mn2O7}\):</span> óxido de manganeso(VII) |
| **Haluros de oxígeno** | \(\mathrm{O}_m\mathrm{X}_n\) | <span class="nw">\(\ce{OF2}\):</span> difluoruro de oxígeno; <span class="nw">\(\ce{O3Cl2}\):</span> dicloruro de trioxígeno; <span class="nw">\(\ce{O5Br2}\):</span> dibromuro de pentaoxígeno |
| **Peróxidos** | \(\mathrm{M_2(O_2)}_n\) | <span class="nw">\(\ce{H2O2}\):</span> peróxido de hidrógeno; <span class="nw">\(\ce{Na2O2}\):</span> peróxido de sodio; <span class="nw">\(\ce{BaO2}\):</span> peróxido de bario |
| **Hidruros metálicos** | \(\mathrm{MH}_n\) | <span class="nw">\(\ce{CaH2}\):</span> hidruro de calcio; <span class="nw">\(\ce{PbH4}\):</span> hidruro de plomo(IV) o tetrahidruro de plomo |
| **Hidruros de los grupos 13, 14 y 15** | \(\mathrm{XH}_n\) | <span class="nw">\(\ce{NH3}\):</span> amoniaco (azano); <span class="nw">\(\ce{CH4}\):</span> metano; <span class="nw">\(\ce{PH3}\):</span> fosfano; <span class="nw">\(\ce{SiH4}\):</span> silano; <span class="nw">\(\ce{BH3}\):</span> borano |
| **Haluros y calcogenuros de hidrógeno** | <span class="nw">\(\ce{HX}\),</span> \(\ce{H2X}\) | <span class="nw">\(\ce{HCl}\):</span> cloruro de hidrógeno; <span class="nw">\(\ce{H2S}\):</span> sulfuro de hidrógeno; <span class="nw">\(\ce{H2Se}\):</span> selenuro de hidrógeno. En disolución: ácido clorhídrico, ácido sulfhídrico |
| **Sales binarias** | \(\mathrm{M}_a\mathrm{X}_b\) | <span class="nw">\(\ce{FeCl3}\):</span> cloruro de hierro(III); <span class="nw">\(\ce{Sb2S5}\):</span> sulfuro de antimonio(V); <span class="nw">\(\ce{Ag2Se}\):</span> selenuro de plata; <span class="nw">\(\ce{PCl5}\):</span> pentacloruro de fósforo; <span class="nw">\(\ce{SF6}\):</span> hexafluoruro de azufre |

{{< margen error >}}Simplificar un peróxido. El grupo \(\ce{O2^2-}\) no se rompe: \(\ce{BaO2}\) no se simplifica a <span class="nw">\(\ce{BaO}\),</span> y \(\ce{Na2O2}\) no es <span class="nw">\(\ce{NaO}\).</span>{{< /margen >}}

Para formular con números de oxidación se intercambian: el número de oxidación de cada elemento pasa a ser el subíndice del otro y, si se puede, se simplifica. Sulfuro de antimonio(V): \(\ce{Sb^{5+}}\) y \(\ce{S^{2-}}\) dan <span class="nw">\(\ce{Sb2S5}\).</span> Óxido de plomo(IV): <span class="nw">\(\ce{Pb2O4}\),</span> que se simplifica a <span class="nw">\(\ce{PbO2}\).</span>

### Hidróxidos

{{< margen >}}El mercurio(I) es el catión doble <span class="nw">\(\ce{Hg2^2+}\):</span> el cloruro de mercurio(I) es \(\ce{Hg2Cl2}\) y el sulfato de mercurio(I), <span class="nw">\(\ce{Hg2SO4}\).</span>{{< /margen >}}

Son compuestos de un catión metálico con el anión hidróxido, <span class="nw">\(\ce{OH-}\).</span> La fórmula es <span class="nw">\(\mathrm{M(OH)}_n\),</span> con tantos grupos \(\ce{OH}\) como indica el número de oxidación del metal, y se nombran como los binarios: <span class="nw">\(\ce{Cr(OH)3}\),</span> *hidróxido de cromo(III)* o *trihidróxido de cromo*; <span class="nw">\(\ce{Sn(OH)4}\),</span> *hidróxido de estaño(IV)*; <span class="nw">\(\ce{Cd(OH)2}\),</span> *hidróxido de cadmio*.

### Oxoácidos

{{< margen nota "Otros nombres" >}}La IUPAC también admite la nomenclatura de hidrógeno: \(\ce{H2SO4}\) es *dihidrogeno(tetraoxidosulfato)*. En la PAU basta el nombre tradicional.{{< /margen >}}

Están formados por hidrógeno, oxígeno y un no metal (o un metal de transición con número de oxidación alto). La IUPAC acepta sus nombres tradicionales, que indican el número de oxidación del elemento central con prefijos y sufijos:

| Elemento | N.º ox. | Fórmula | Nombre |
| :--- | :--- | :--- | :--- |
| <span class="nw">\(\ce{Cl}\),</span> <span class="nw">\(\ce{Br}\),</span> \(\ce{I}\) | \(+1\) / \(+3\) | \(\ce{HClO}\) / \(\ce{HClO2}\) | ácido hipocloroso / ácido cloroso |
| | \(+5\) / \(+7\) | \(\ce{HClO3}\) / \(\ce{HClO4}\) | ácido clórico / ácido perclórico <span class="nw">(\(\ce{HIO4}\):</span> peryódico) |
| <span class="nw">\(\ce{S}\),</span> \(\ce{Se}\) | \(+4\) / \(+6\) | \(\ce{H2SO3}\) / \(\ce{H2SO4}\) | ácido sulfuroso / ácido sulfúrico |
| \(\ce{N}\) | \(+3\) / \(+5\) | \(\ce{HNO2}\) / \(\ce{HNO3}\) | ácido nitroso / ácido nítrico |
| <span class="nw">\(\ce{P}\),</span> \(\ce{As}\) | \(+3\) / \(+5\) | \(\ce{H3PO3}\) / \(\ce{H3PO4}\) | ácido fosforoso / ácido fosfórico <span class="nw">(\(\ce{H3AsO4}\):</span> arsénico) |
| \(\ce{C}\) | \(+4\) | \(\ce{H2CO3}\) | ácido carbónico |
| \(\ce{B}\) | \(+3\) | \(\ce{H3BO3}\) | ácido bórico |
| \(\ce{Cr}\) | \(+6\) | \(\ce{H2CrO4}\) / \(\ce{H2Cr2O7}\) | ácido crómico / ácido dicrómico |
| \(\ce{Mn}\) | \(+6\) / \(+7\) | \(\ce{H2MnO4}\) / \(\ce{HMnO4}\) | ácido mangánico / ácido permangánico |

**Cómo formularlos.** Si el número de oxidación \(n\) del elemento central es impar, el ácido lleva un hidrógeno: <span class="nw">\(\mathrm{HXO}_{(n+1)/2}\).</span> Si es par, lleva dos: <span class="nw">\(\mathrm{H_2XO}_{(n+2)/2}\).</span> El fósforo, el arsénico y el boro llevan tres: <span class="nw">\(\mathrm{H_3XO}_{(n+3)/2}\).</span> Por ejemplo, ácido peryódico: yodo con <span class="nw">\(+7\),</span> <span class="nw">\(\ce{HIO4}\);</span> ácido arsénico: arsénico con <span class="nw">\(+5\),</span> <span class="nw">\(\ce{H3AsO4}\).</span>

### Oxoaniones y oxisales

{{< margen error >}}Olvidar los paréntesis: el nitrato de hierro(III) es <span class="nw">\(\ce{Fe(NO3)3}\),</span> no <span class="nw">\(\mathrm{FeNO_{33}}\).</span>{{< /margen >}}

Cuando un oxoácido pierde sus hidrógenos queda un **oxoanión**, con tantas cargas negativas como hidrógenos ha perdido. El sufijo cambia: *-oso* pasa a *-ito* e *-ico* pasa a *-ato*. Una **oxisal** es la combinación de un catión metálico (o el amonio, <span class="nw">\(\ce{NH4+}\))</span> con un oxoanión, y se nombra «oxoanión de metal»:

{{< formula >}}\begin{aligned}\ce{HClO3} &\to \ce{ClO3-}\ \text{(clorato)}\\ \ce{H2SO4} &\to \ce{SO4^2-}\ \text{(sulfato)}\\ \ce{H3PO4} &\to \ce{PO4^3-}\ \text{(fosfato)}\end{aligned}{{< /formula >}}

Para formular, se cruzan las cargas del catión y del anión, como en los binarios. Si hay más de un oxoanión, va entre paréntesis.

**Sales ácidas.** Si el ácido pierde solo parte de sus hidrógenos, el anión los conserva y se nombran con el prefijo *hidrogeno-*: <span class="nw">\(\ce{HCO3-}\),</span> hidrogenocarbonato; <span class="nw">\(\ce{HSO4-}\),</span> hidrogenosulfato; <span class="nw">\(\ce{H2PO4-}\),</span> dihidrogenofosfato.

{{< margen >}}En una sal, la carga del oxoanión es el número de hidrógenos que tenía el ácido: \(\ce{H2SO4}\) → <span class="nw">\(\ce{SO4^2-}\).</span>{{< /margen >}}

{{< resuelto "0.1" "De nombre a fórmula, y al revés" >}}
Formula o nombra: *a)* sulfato de hierro(III); *b)* bromato de aluminio; *c)* hidrogenocarbonato de sodio; *d)* <span class="nw">\(\ce{Cu(BrO2)2}\);</span> *e)* <span class="nw">\(\ce{K2Cr2O7}\).</span>
<!-- resolucion -->
*a)* \(\ce{Fe^{3+}}\) y <span class="nw">\(\ce{SO4^2-}\):</span> se cruzan las cargas y queda <span class="nw">\(\ce{Fe2(SO4)3}\).</span>

*b)* El bromo del bromato actúa con <span class="nw">\(+5\):</span> ácido brómico <span class="nw">\(\ce{HBrO3}\),</span> anión <span class="nw">\(\ce{BrO3-}\).</span> Con <span class="nw">\(\ce{Al^{3+}}\):</span> <span class="nw">\(\ce{Al(BrO3)3}\).</span>

*c)* Ácido carbónico <span class="nw">\(\ce{H2CO3}\);</span> si pierde un hidrógeno, <span class="nw">\(\ce{HCO3-}\).</span> Con <span class="nw">\(\ce{Na+}\):</span> <span class="nw">\(\ce{NaHCO3}\).</span>

*d)* El anión \(\ce{BrO2-}\) tiene carga <span class="nw">\(1-\);</span> hay dos, así que el cobre actúa con <span class="nw">\(+2\).</span> El bromo actúa con <span class="nw">\(+3\):</span> ácido bromoso, anión bromito. Es el *bromito de cobre(II)*.

*e)* El cromo actúa con \(+6\) en un anión con dos cromos, <span class="nw">\(\ce{Cr2O7^2-}\):</span> es el *dicromato de potasio*.
{{< /resuelto >}}

## 0.2 La cantidad de sustancia: el mol

Los átomos y las moléculas son tan pequeños que no se pueden contar uno a uno. En química se cuentan por montones: el **mol** es la cantidad de sustancia que contiene \(6{,}022\cdot 10^{23}\) entidades elementales (átomos, moléculas, iones…). Ese número es la **constante de Avogadro**:

{{< formula >}}N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}{{< /formula >}}

### Masa atómica, masa molecular y masa molar

{{< margen >}}Desde 2019, el mol se define fijando el valor exacto de la constante de Avogadro: <span class="nw">\(N_A = 6{,}022\,140\,76\cdot 10^{23}\ \mathrm{mol^{-1}}\).</span>{{< /margen >}}

La **masa atómica relativa** de un elemento es la masa media de sus átomos en unidades de masa atómica (u). La **masa molecular** de un compuesto es la suma de las masas atómicas de los átomos de su fórmula: para <span class="nw">\(\ce{H2SO4}\),</span> <span class="nw">\(2\cdot 1 + 32 + 4\cdot 16 = 98\ \mathrm{u}\).</span>

La **masa molar** \(M\) es la masa de un mol. Tiene el mismo número que la masa molecular, pero en gramos por mol: <span class="nw">\(M(\ce{H2SO4}) = 98\ \mathrm{g\,mol^{-1}}\).</span> Con ella se pasa de gramos a moles y de moles a partículas:

{{< formula >}}n = \frac{m}{M} \qquad\qquad N = n\cdot N_A{{< /formula >}}

{{< margen error >}}Confundir moléculas y átomos. Un mol de \(\ce{H2O}\) tiene \(N_A\) moléculas, pero \(3\,N_A\) átomos y \(2\,N_A\) átomos de hidrógeno.{{< /margen >}}
{{< margen pau >}}Cuestiones de moles, moléculas y átomos: P7, P8 y P9.{{< /margen >}}

Los subíndices de la fórmula dicen cuántos átomos de cada elemento hay en cada molécula, y por tanto cuántos moles de átomos hay en cada mol de compuesto.

{{< figura src="mol.svg" alt="El mol, en un círculo en el centro, unido con flechas de doble sentido a cuatro recuadros: la masa (n = m/M), las partículas (n = N/NA), el gas con su presión, volumen y temperatura (n = pV/RT) y el volumen de una disolución (n = c·V)." ancho="470" pie="El mol es el centro de todos los cálculos. Cada flecha se recorre en los dos sentidos: multiplicando o dividiendo." >}}

{{< margen nota "Ejemplo 0.2" >}}¿Cuántos átomos de hidrógeno hay en 5 g de amoniaco? Con <span class="nw">\(M(\ce{NH3}) = 17\ \mathrm{g\,mol^{-1}}\),</span> son 0,294 mol de moléculas y, como cada una lleva tres átomos de hidrógeno, <span class="nw">\(N_{\mathrm{H}} = 3\cdot 0{,}294\cdot 6{,}022\cdot 10^{23} = 5{,}31\cdot 10^{23}\).</span>{{< /margen >}}

### Composición centesimal y fórmula empírica

La **composición centesimal** da el porcentaje en masa de cada elemento en un compuesto. Se obtiene dividiendo la masa de cada elemento en un mol entre la masa molar.

{{< margen >}}Si en el último paso sale un número como 1,5 o 2,5, se multiplica todo por 2; si sale 1,33, por 3.{{< /margen >}}

Al revés, a partir de la composición se obtiene la **fórmula empírica**, que da la proporción más sencilla de átomos:

1. Se toman 100 g de compuesto: los porcentajes pasan a ser gramos.
2. Se dividen entre la masa atómica de cada elemento: moles de átomos.
3. Se dividen todos entre el menor, para obtener números enteros.

La **fórmula molecular** es un múltiplo de la empírica, <span class="nw">\((\text{empírica})_k\).</span> Para hallar \(k\) hace falta la masa molar, que se divide entre la masa de la fórmula empírica. Por ejemplo (ejemplo 0.3 del PDF), un hidrocarburo con un 85,7 % de carbono y un 14,3 % de hidrógeno tiene \(7{,}14\) mol de C por cada \(14{,}3\) mol de H: proporción <span class="nw">\(1 : 2\),</span> fórmula empírica \(\ce{CH2}\) (14 g/mol). Si su masa molar es 56 g/mol, \(k = 56/14 = 4\) y la fórmula molecular es <span class="nw">\(\ce{C4H8}\).</span>

## 0.3 Los gases

### La ecuación de los gases ideales

{{< margen pau >}}Casi todos los problemas con gases piden un volumen a una presión y una temperatura dadas: P18 y P19. En el tema 6 la necesitarás para pasar de \(K_c\) a <span class="nw">\(K_p\).</span>{{< /margen >}}

El estado de un gas queda fijado por su presión, su volumen, su temperatura y la cantidad de sustancia. Las cuatro magnitudes están relacionadas por la **ecuación de estado de los gases ideales**:

{{< formula >}}p\,V = n\,R\,T{{< /formula >}}

{{< margen >}}Para pasar de mmHg a atm se divide entre 760: 720 mmHg son 0,947 atm.{{< /margen >}}

Con la presión en atmósferas, el volumen en litros y la temperatura en kelvin, <span class="nw">\(R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\).</span> En el SI, <span class="nw">\(R = 8{,}314\ \mathrm{J\,mol^{-1}\,K^{-1}}\).</span>

{{< margen error >}}Dejar la temperatura en grados Celsius. En <span class="nw">\(pV = nRT\),</span> \(T\) va siempre en kelvin: <span class="nw">\(T = t + 273\).</span>{{< /margen >}}

En **condiciones normales** (0 °C y 1 atm), un mol de cualquier gas ocupa 22,4 L. Ese dato solo vale en esas condiciones; a otra presión o temperatura hay que usar la ecuación.

**Densidad y masa molar.** Como <span class="nw">\(n = m/M\),</span> la ecuación también puede escribirse con la densidad del gas, <span class="nw">\(d = m/V\):</span>

\[
p\,V = \frac{m}{M}\,R\,T \quad\Longrightarrow\quad d = \frac{p\,M}{R\,T}
\]

A la misma presión y temperatura, el gas más denso es el de mayor masa molar.

### Mezclas de gases: ley de Dalton

{{< margen nota "En el tema 6" >}}Las presiones parciales son las que aparecen en la constante \(K_p\) de los equilibrios entre gases.{{< /margen >}}

En una mezcla, cada gas se comporta como si estuviera solo en el recipiente. La **presión parcial** \(p_i\) de un gas es la que ejercería él solo en el mismo volumen y a la misma temperatura. La presión total es la suma de las parciales, y cada una es proporcional a la **fracción molar** \(x_i\) de ese gas:

{{< formula >}}p_{\text{total}} = \sum p_i \qquad p_i = x_i\,p_{\text{total}} \qquad x_i = \frac{n_i}{n_{\text{total}}}{{< /formula >}}

{{< margen nota "Ejemplo 0.4" >}}1 mol de \(\ce{H2}\) y 1 mol de \(\ce{O2}\) en 10 L a 27 °C: <span class="nw">\(p_{\text{total}} = 2\cdot 0{,}082\cdot 300/10 = 4{,}92\ \mathrm{atm}\),</span> y cada gas tiene la mitad, 2,46 atm.{{< /margen >}}

En una mezcla de gases, el porcentaje en volumen coincide con el porcentaje en moles: el aire, con un 21 % en volumen de <span class="nw">\(\ce{O2}\),</span> tiene <span class="nw">\(x_{\ce{O2}} = 0{,}21\).</span>

## 0.4 Las disoluciones

Una disolución es una mezcla homogénea de un **soluto** en un **disolvente**, que en este curso casi siempre es el agua. Su **concentración** indica cuánto soluto hay en una cantidad de disolución.

### Formas de expresar la concentración

| Concentración | Definición | Unidad |
| :--- | :--- | :--- |
| **Molaridad** | \(c = \dfrac{n_{\text{soluto}}}{V_{\text{disolución}}}\) | \(\mathrm{mol\,L^{-1}}\) (M) |
| **Masa por volumen** | \(\dfrac{m_{\text{soluto}}}{V_{\text{disolución}}}\) | \(\mathrm{g\,L^{-1}}\) |
| **Porcentaje en masa (riqueza)** | \(\dfrac{m_{\text{soluto}}}{m_{\text{disolución}}}\cdot 100\) | % |
| **Porcentaje en volumen** | \(\dfrac{V_{\text{soluto}}}{V_{\text{disolución}}}\cdot 100\) | % |
| **Molalidad** | \(\dfrac{n_{\text{soluto}}}{m_{\text{disolvente}}\ (\text{kg})}\) | \(\mathrm{mol\,kg^{-1}}\) |
| **Fracción molar** | \(x_s = \dfrac{n_{\text{soluto}}}{n_{\text{total}}}\) | sin unidades |

{{< margen error >}}Confundir la densidad de la disolución con su concentración. La densidad (g/mL) relaciona la masa y el volumen de toda la disolución; la concentración en g/L se refiere solo al soluto.{{< /margen >}}

La **densidad** de la disolución, <span class="nw">\(d = m_{\text{disolución}}/V_{\text{disolución}}\),</span> no es una concentración, pero hace falta para pasar de una concentración en masa (el porcentaje) a una en volumen (la molaridad).

### Disoluciones comerciales

{{< margen pau >}}El problema más repetido de este apartado: calcular qué volumen de disolución comercial hay que medir. Lo piden P12, P14 y P15.{{< /margen >}}

Los ácidos y las bases se venden concentrados. La etiqueta del frasco da la **riqueza** (porcentaje en masa) y la **densidad**. Para saber cuántos moles hay en un volumen de disolución comercial se encadenan tres pasos: el volumen y la densidad dan la masa de disolución; la riqueza, la masa de soluto; y la masa molar, los moles.

{{< formula >}}V \xrightarrow{\ \times\, d\ } m_{\text{dis}} \xrightarrow{\ \times\,\text{riqueza}\ } m_{\text{soluto}} \xrightarrow{\ \div\, M\ } n{{< /formula >}}

Tomando 1 L de disolución comercial se obtiene directamente su molaridad.

### Preparar una disolución diluida

Al añadir agua a una disolución, la cantidad de soluto no cambia. Si un volumen \(V_1\) de concentración \(c_1\) se diluye hasta un volumen <span class="nw">\(V_2\):</span>

{{< formula >}}c_1\,V_1 = c_2\,V_2{{< /formula >}}

{{< margen pau >}}Desde 2025, la pregunta 5 puede pedir el material de laboratorio: P13.{{< /margen >}}

Para preparar una disolución diluida a partir de una comercial:

1. Se calcula el volumen de disolución comercial que contiene los moles necesarios.
2. Se mide con una **pipeta** y se vierte en un **matraz aforado** del volumen que se quiere preparar, que ya tiene algo de agua.
3. Se añade agua hasta que el menisco toque la marca de aforo (*enrasar*), con un frasco lavador o un cuentagotas, y se agita.

{{< figura src="dilucion.svg" alt="Tres pasos: 1, una pipeta toma disolución de un frasco comercial; 2, la pipeta vierte la disolución en un matraz aforado con algo de agua; 3, se enrasa el matraz con un frasco lavador." ancho="440" pie="Preparación de una disolución diluida: medir con la pipeta, verter en el matraz aforado y enrasar." >}}

{{< margen error >}}Echar agua sobre el ácido concentrado. Con el ácido sulfúrico se desprende tanto calor que puede salpicar: siempre el ácido sobre el agua.{{< /margen >}}

Si el soluto es un sólido, se pesa en un **vidrio de reloj** o en un vaso con una **espátula** y una balanza, se disuelve en un **vaso de precipitados** con poca agua y se pasa al matraz aforado. La bureta, el matraz de fondo redondo o el embudo de decantación no se usan para preparar disoluciones.

{{< resuelto "0.5" "Del frasco comercial a la disolución" >}}
Se quiere preparar 250 mL de disolución de \(\ce{HCl}\) 0,5 M a partir de un ácido clorhídrico comercial del 37 % en masa y densidad 1,19 g/mL. Calcula la molaridad del ácido comercial y el volumen que hay que tomar. Masas atómicas: H = 1; Cl = 35,5.
<!-- resolucion -->
Un litro de ácido comercial pesa <span class="nw">\(1000\cdot 1{,}19 = 1190\ \mathrm{g}\),</span> de los que el 37 % es <span class="nw">\(\ce{HCl}\):</span>

\[
c_1 = \frac{1190\cdot 0{,}37/36{,}5}{1} = 12{,}1\ \mathrm{M}
\]

La disolución que se quiere preparar contiene \(n = c_2V_2 = 0{,}5\cdot 0{,}250 = 0{,}125\ \mathrm{mol}\) de <span class="nw">\(\ce{HCl}\),</span> y esos moles están en

\[
\begin{aligned}
V_1 = \frac{c_2\,V_2}{c_1} &= \frac{0{,}125}{12{,}1} = 0{,}0104\ \mathrm{L}\\
&= 10{,}4\ \mathrm{mL}\ \text{de ácido comercial}
\end{aligned}
\]

Se miden con una pipeta, se vierten en un matraz aforado de 250 mL con agua y se enrasa.

Otra forma, sin calcular la molaridad: 0,125 mol son 4,56 g de <span class="nw">\(\ce{HCl}\),</span> que están en \(4{,}56/0{,}37 = 12{,}3\ \mathrm{g}\) de disolución comercial, es decir, en <span class="nw">\(12{,}3/1{,}19 = 10{,}4\ \mathrm{mL}\).</span>
{{< /resuelto >}}

## 0.5 Cálculos con reacciones químicas

### La ecuación ajustada

Una ecuación química ajustada tiene el mismo número de átomos de cada elemento a los dos lados de la flecha. Sus **coeficientes** dan la proporción en moles en que reaccionan y se forman las sustancias:

\[
\ce{CaCO3 + 2 HCl -> CaCl2 + CO2 + H2O}
\]

{{< margen >}}Los coeficientes son proporciones de moles, no de masas: 100 g de \(\ce{CaCO3}\) no reaccionan con 2 g de <span class="nw">\(\ce{HCl}\),</span> sino con 73 g.{{< /margen >}}

Un mol de carbonato de calcio reacciona con dos moles de ácido clorhídrico y forma un mol de dióxido de carbono. Para pasar de una sustancia a otra siempre se pasa por los moles, como en la ruta de la apertura: gramos de A, moles de A, moles de B (con los coeficientes) y lo que se pida de B.

### Reactivo limitante

{{< margen pau >}}Reactivo limitante: P16 y P17.{{< /margen >}}

Si se mezclan cantidades de reactivos que no están en la proporción de la ecuación, uno se acaba antes. Ese es el **reactivo limitante**: determina cuánto producto se forma. El otro está **en exceso** y sobra una parte.

{{< figura src="limitante.svg" alt="A la izquierda, un recipiente con cinco moléculas de hidrógeno y dos de oxígeno; una flecha; a la derecha, cuatro moléculas de agua y una de hidrógeno que sobra." ancho="390" pie="Cinco moléculas de \(\ce{H2}\) y dos de \(\ce{O2}\). Según \(\ce{2 H2 + O2 -> 2 H2O}\), las dos de \(\ce{O2}\) solo pueden reaccionar con cuatro de \(\ce{H2}\): el oxígeno es el limitante y sobra una molécula de hidrógeno." >}}

{{< margen error >}}Elegir como limitante el reactivo del que hay menos moles. Hay que comparar teniendo en cuenta los coeficientes: en el ejemplo hay menos <span class="nw">\(\ce{O2}\),</span> pero sería igual aunque hubiera más \(\ce{O2}\) que <span class="nw">\(\ce{H2}\).</span>{{< /margen >}}

Para encontrarlo, se calculan los moles de cada reactivo y se comparan con los que pide la ecuación. Una forma rápida: se divide el número de moles de cada reactivo entre su coeficiente; el menor cociente corresponde al limitante.

### Pureza de los reactivos y rendimiento

{{< margen pau >}}Muestras impuras y rendimiento: P16 a P19. En los problemas de redox (tema 8) es el apartado b) de casi todos.{{< /margen >}}

Los reactivos reales no son puros. Si una muestra tiene una **riqueza** del 80 %, solo el 80 % de su masa es la sustancia que reacciona; el resto son impurezas que no intervienen.

Tampoco se obtiene siempre todo el producto que predice la ecuación (el *rendimiento teórico*): hay reacciones incompletas, reacciones secundarias o pérdidas al recoger el producto. El **rendimiento** compara lo que se obtiene con lo que se debería obtener:

{{< formula >}}\text{rendimiento} = \frac{\text{cantidad obtenida}}{\text{cantidad teórica}}\cdot 100{{< /formula >}}

{{< margen error >}}Aplicar la riqueza o el rendimiento dos veces, o al revés. La riqueza se aplica a los *reactivos* al principio; el rendimiento, a los *productos* al final.{{< /margen >}}
{{< margen >}}Si el enunciado da los moles reales de producto y pide la riqueza del reactivo, el rendimiento se supone del 100 %.{{< /margen >}}

Al revés, si se conoce cuánto producto se ha obtenido, se puede calcular la riqueza de la muestra (ejemplo 0.7 del PDF): 2,5 g de cinc impuro que desprenden 0,70 L de hidrógeno a 20 °C y 1 atm son \(n = pV/RT = 0{,}0291\ \mathrm{mol}\) de <span class="nw">\(\ce{H2}\).</span> Por <span class="nw">\(\ce{Zn + 2 HCl -> ZnCl2 + H2}\),</span> han reaccionado 0,0291 mol de cinc, es decir, 1,91 g: la riqueza es del 76,2 %.

{{< resuelto "0.6" "Reactivo limitante y rendimiento" >}}
Se hacen reaccionar 10 g de carbonato de calcio con 50 mL de ácido clorhídrico 2 M. Calcula el volumen de <span class="nw">\(\ce{CO2}\),</span> en condiciones normales, que se obtiene si el rendimiento es del 90 %. Masas atómicas: Ca = 40; C = 12; O = 16.
<!-- resolucion -->
\(n_{\ce{CaCO3}} = 10/100 = 0{,}10\ \mathrm{mol}\) y <span class="nw">\(n_{\ce{HCl}} = 2\cdot 0{,}050 = 0{,}10\ \mathrm{mol}\).</span> Dividiendo entre los coeficientes: \(0{,}10/1\) para el \(\ce{CaCO3}\) y \(0{,}10/2 = 0{,}05\) para el <span class="nw">\(\ce{HCl}\).</span> El limitante es el <span class="nw">\(\ce{HCl}\):</span>

\[
\begin{aligned}
n_{\ce{CO2}} &= \frac{0{,}10}{2}\cdot 0{,}90 = 0{,}045\ \mathrm{mol}\\
V &= 0{,}045\cdot 22{,}4 = 1{,}01\ \mathrm{L}
\end{aligned}
\]

El \(\ce{CaCO3}\) está en exceso: reaccionan solo 0,05 mol de los 0,10 mol, y sobran 5 g.
{{< /resuelto >}}

## 0.6 Cómo resolver un problema de cálculos

Los cálculos de este tema aparecen en casi todos los problemas de la PAU, aunque el problema sea de equilibrio, de ácidos o de redox. Los criterios de corrección valoran el planteamiento tanto como el resultado.

{{< margen nota "Criterios de la PAU" >}}Un resultado sin unidades o con unidades incorrectas pierde el 25 % del apartado; un error de cálculo, el 10 %. Si un apartado depende del anterior, un error en el primero solo afecta al 25 % de los siguientes.{{< /margen >}}
{{< margen error >}}Redondear demasiado pronto. Arrastra tres o cuatro cifras en los cálculos intermedios y redondea solo el resultado.{{< /margen >}}

1. **Ecuación ajustada.** Escríbela aunque no la pidan: los criterios piden escribir las reacciones en las que se basan los cálculos.
2. **Datos en moles.** Pasa a moles todo lo que dé el enunciado: masas, volúmenes de gas, volúmenes de disolución.
3. **Riqueza y limitante.** Aplica la riqueza a los reactivos impuros y busca el reactivo limitante si te dan cantidades de dos reactivos.
4. **Proporción de la ecuación.** Con los coeficientes, pasa de los moles del dato a los moles de lo que se pide.
5. **Resultado.** Aplica el rendimiento si lo hay, pasa a la unidad pedida y escribe el resultado con sus unidades.

### Las cuestiones razonadas

{{< margen pau >}}Las cuestiones P10 y P11 son de este tipo.{{< /margen >}}

Algunas cuestiones no piden un número, sino comparar cantidades: qué recipiente tiene más moléculas, más átomos o más masa. Se resuelven con dos ideas:

- A la misma presión y temperatura, volúmenes iguales de gases contienen el mismo número de moléculas (**hipótesis de Avogadro**). El número de moléculas es proporcional al volumen.
- El número de átomos es el de moléculas multiplicado por los átomos de cada molécula; la masa, el número de moles por la masa molar.

{{< resuelto "0.8" "Una cuestión razonada" >}}
Razone si es cierta la afirmación: «Un litro de \(\ce{CO2}\) y un litro de <span class="nw">\(\ce{O2}\),</span> medidos en las mismas condiciones de presión y temperatura, tienen la misma masa».
<!-- resolucion -->
Por la hipótesis de Avogadro, los dos recipientes contienen el mismo número de moléculas, es decir, el mismo número de moles: \(n = pV/RT\) es igual para los dos. Pero la masa es <span class="nw">\(m = n\,M\),</span> y las masas molares son distintas: 44 g/mol el \(\ce{CO2}\) y 32 g/mol el <span class="nw">\(\ce{O2}\).</span> El litro de \(\ce{CO2}\) tiene más masa. **La afirmación es falsa.**
{{< /resuelto >}}

## Así lo pregunta la PAU {.pau}

Cinco de los 19 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. La formulación y las disoluciones comerciales son de los exámenes desde 2020; las cuestiones de moles y algunos problemas de estequiometría, de convocatorias anteriores, en las que este tema tenía su propia pregunta. Los enunciados están copiados del examen. Inténtalos antes de abrir la solución.

{{< pau n="4" ref="Julio 2023 · Titular" apartado="Pregunta A2 a), b), d), e)" >}}
Formule o nombre los siguientes compuestos: *a)* Peróxido de rubidio; *b)* Hidrogenocarbonato de sodio; *d)* <span class="nw">\(\ce{O3Cl2}\);</span> *e)* <span class="nw">\(\ce{H2SO3}\).</span>
<!-- solucion -->
*a)* <span class="nw">\(\ce{Rb2O2}\);</span> *b)* <span class="nw">\(\ce{NaHCO3}\);</span> *d)* dicloruro de trioxígeno (un haluro de oxígeno, no un óxido); *e)* ácido sulfuroso.
{{< /pau >}}

{{< pau n="10" ref="Junio 2013 · Reserva B" apartado="Opción B, cuestión 2" datos="\text{Masas atómicas: O} = 16 | \text{C} = 12 | \text{H} = 1" >}}
Se tienen en dos recipientes del mismo volumen y a la misma temperatura 1 mol de \(\ce{O2}\) y 1 mol de <span class="nw">\(\ce{CH4}\),</span> respectivamente. Conteste razonadamente a las siguientes cuestiones: *a)* ¿En cuál de los dos recipientes será mayor la presión? *b)* ¿En qué recipiente la densidad del gas será mayor? *c)* ¿Dónde habrá más átomos?
<!-- solucion -->
*a)* En ninguno: con los mismos <span class="nw">\(n\),</span> \(V\) y <span class="nw">\(T\),</span> \(p = nRT/V\) es igual. *b)* En el de <span class="nw">\(\ce{O2}\):</span> en el mismo volumen hay 32 g de \(\ce{O2}\) frente a 16 g de <span class="nw">\(\ce{CH4}\).</span> *c)* En el de <span class="nw">\(\ce{CH4}\):</span> cada molécula tiene 5 átomos, frente a 2 la de <span class="nw">\(\ce{O2}\).</span>
{{< /pau >}}

{{< pau n="14" ref="Julio 2025 · Suplente 2" apartado="Pregunta 3A a)" datos="\text{Masas atómicas relativas: N} = 14 | \text{H} = 1" >}}
Se dispone de amoniaco comercial del 30 % de riqueza en masa y densidad 0,897 g mL⁻¹ para preparar 250 mL de una disolución acuosa de amoniaco <span class="nw">(\(\ce{NH3}\))</span> de concentración 0,1 M. *a)* Determine el volumen de amoniaco comercial necesario para preparar dicha disolución.
<!-- solucion -->
Hacen falta \(n = 0{,}1\cdot 0{,}250 = 0{,}025\ \mathrm{mol}\) de <span class="nw">\(\ce{NH3}\),</span> es decir, 0,425 g, que están en \(0{,}425/0{,}30 = 1{,}42\ \mathrm{g}\) de amoniaco comercial: <span class="nw">\(V = 1{,}42/0{,}897 = 1{,}58\ \mathrm{mL}\).</span>
{{< /pau >}}

{{< pau n="16" ref="Julio 2025 · Suplente 2" apartado="Pregunta 5 b) y datos del texto" datos="\text{Masas atómicas relativas: Sn} = 119 | \text{C} = 12 | \text{O} = 16" >}}
El principal mineral para la obtención del estaño es la casiterita, cuya riqueza es del 76 % en <span class="nw">\(\ce{SnO2}\).</span> El estaño metálico se obtiene calentando la casiterita con carbón, según la reacción: <span class="nw">\(\ce{SnO2 + C -> Sn + CO2}\).</span> *b)* Se calienta una mezcla de 2500 kg de casiterita con 90 kg de carbono. Calcule la masa de estaño metálico que se obtendrá. Suponga que la reacción tiene un rendimiento del 100 %.
<!-- solucion -->
En la casiterita hay \(0{,}76\cdot 2500 = 1900\ \mathrm{kg}\) de <span class="nw">\(\ce{SnO2}\),</span> que son 12,6 kmol; de carbono hay <span class="nw">\(90/12 = 7{,}5\ \mathrm{kmol}\).</span> La proporción es 1 : 1, así que el limitante es el carbono: se obtienen 7,5 kmol de estaño, <span class="nw">\(7{,}5\cdot 119 = 892{,}5\ \mathrm{kg}\).</span>
{{< /pau >}}

{{< pau n="19" ref="2014 · Modelo 5" apartado="Opción A, problema 6" datos="\text{Masas atómicas: K} = 39 | \text{Cl} = 35{,}5 | \text{O} = 16 | R = 0{,}082\ \mathrm{atm\,L\,K^{-1}\,mol^{-1}}" >}}
La descomposición térmica de 5 g de \(\ce{KClO3}\) del 95 % de pureza da lugar a la formación de \(\ce{KCl}\) y <span class="nw">\(\ce{O2(g)}\).</span> Sabiendo que el rendimiento de la reacción es del 83 %, calcule: *a)* Los gramos de \(\ce{KCl}\) que se formarán. *b)* El volumen de <span class="nw">\(\ce{O2(g)}\),</span> medido a la presión de 720 mmHg y temperatura de 20 ºC, que se desprenderá durante la reacción.
<!-- solucion -->
<span class="nw">\(\ce{2 KClO3 -> 2 KCl + 3 O2}\).</span> Hay \(0{,}95\cdot 5 = 4{,}75\ \mathrm{g}\) de <span class="nw">\(\ce{KClO3}\),</span> 0,0388 mol. *a)* \(0{,}0388\cdot 0{,}83 = 0{,}0322\ \mathrm{mol}\) de <span class="nw">\(\ce{KCl}\):</span> 2,40 g. *b)* \(\tfrac32\cdot 0{,}0388\cdot 0{,}83 = 0{,}0483\ \mathrm{mol}\) de <span class="nw">\(\ce{O2}\);</span> con \(p = 720/760 = 0{,}947\ \mathrm{atm}\) y <span class="nw">\(T = 293\ \mathrm{K}\),</span> <span class="nw">\(V = nRT/p = 1{,}22\ \mathrm{L}\).</span>
{{< /pau >}}

Los 19 ejercicios de la PAU, 18 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Formulación**

Fórmula: primero el menos electronegativo. Nombre: al revés.

Tres nombres para <span class="nw">\(\ce{Fe2O3}\):</span> trióxido de dihierro · óxido de hierro(III) · óxido de hierro(3+).

Haluros de oxígeno: <span class="nw">\(\ce{OF2}\),</span> \(\ce{O3Cl2}\) (dicloruro de trioxígeno).

Peróxidos: <span class="nw">\(\ce{O2^2-}\),</span> no se simplifica.

Oxoácidos: \(n\) impar, \(\mathrm{HXO}_{(n+1)/2}\); \(n\) par, \(\mathrm{H_2XO}_{(n+2)/2}\); P, As y B, \(\mathrm{H_3XO}_{(n+3)/2}\)

-oso → -ito · -ico → -ato · hidrogeno- en las sales ácidas

**El mol**

\(n = m/M\)&emsp;\(N = n\,N_A\)&emsp;\(N_A = 6{,}022\cdot 10^{23}\ \mathrm{mol^{-1}}\)

Fórmula empírica: 100 g → moles → dividir entre el menor.

**Gases**

\(pV = nRT\) <span class="nw">(\(T\)</span> en K, <span class="nw">\(R = 0{,}082\ \mathrm{atm\,L\,mol^{-1}\,K^{-1}}\))</span>

Condiciones normales: 22,4 L/mol&emsp;\(d = pM/RT\)

Dalton: \(p_i = x_i\,p_{\text{total}}\)
<!-- columna -->
**Disoluciones**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Las tres ecuaciones del tema</p><p>\(n = \dfrac{m}{M}\)&emsp;\(p\,V = n\,R\,T\)&emsp;\(n = c\cdot V\)</p></div>

Comercial: \(V \xrightarrow{\times d} m_{\text{dis}} \xrightarrow{\times\text{riqueza}} m_{\text{soluto}} \xrightarrow{\div M} n\)

Dilución: \(c_1V_1 = c_2V_2\) (pipeta, matraz aforado, enrasar; ácido sobre agua)

**Estequiometría**

Siempre por moles: gramos A → moles A → moles B → lo que se pida.

Limitante: menor <span class="nw">\(n/\text{coeficiente}\).</span>

Riqueza, a los reactivos; rendimiento, a los productos.

**Ideas que suelen preguntar**

- 22,4 L/mol solo en condiciones normales.
- Volúmenes iguales de gases (misma \(p\) y <span class="nw">\(T\)):</span> mismo número de moléculas.
- Moléculas no es lo mismo que átomos.

**Estrategia para los problemas**

Ecuación ajustada → todo a moles → riqueza y reactivo limitante → coeficientes de la ecuación → rendimiento → resultado con unidades.
{{< /resumen >}}
