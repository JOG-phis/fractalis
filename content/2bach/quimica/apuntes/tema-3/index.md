---
title: "Tema 3: El enlace químico"
description: "Tema 3 de Química de 2º de Bachillerato: enlace iónico y ciclo de Born-Haber, estructuras de Lewis, geometría por la TRPECV, hibridación, polaridad, fuerzas intermoleculares, enlace metálico, propiedades de las sustancias y cómo lo pregunta la PAU de Andalucía."
summary: "Iónico, covalente y metálico: Born-Haber, Lewis, TRPECV, hibridación, polaridad y fuerzas intermoleculares, con cuestiones de la PAU."
date: 2026-12-01
weight: 30
tema: 3
materia: ["quimica"]
pdf: "apuntes-enlace.pdf"
paginas: 22
tags: ["enlace iónico", "enlace covalente", "geometría molecular", "hibridación", "fuerzas intermoleculares"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque A de la PAU"
  pregunta: "¿Por qué el agua, cuyas moléculas pesan menos de la mitad que las de dióxido de carbono, es un líquido y el CO₂ es un gas?"
  texto: "Porque las propiedades de una sustancia no dependen solo de cómo se unen sus átomos, sino también de la forma de sus moléculas y de cómo se atraen entre ellas. El CO₂ es lineal y apolar; el agua es angular, polar, y sus moléculas se unen por enlaces de hidrógeno."
  figura: "apertura.png"
  figura_alt: "Cristal de cloruro de sodio en perspectiva: esferas grandes violetas (iones cloruro) y pequeñas anaranjadas (iones sodio) alternadas en una red cúbica."
  cita:
    texto: "Hay un enlace químico entre dos átomos cuando las fuerzas que actúan entre ellos forman un agregado lo bastante estable para que convenga considerarlo una especie independiente."
    autor: "Linus Pauling"
    obra: "*La naturaleza del enlace químico*, 1939"
  pau:
    n: 37
    de: 42
    texto: "exámenes de Andalucía desde 2020 tienen una cuestión de enlace: geometría, hibridación y polaridad, o propiedades de las sustancias. Es la opción más habitual de la pregunta 1."
---

{{< katex >}}

## 3.1 ¿Por qué se unen los átomos?

Salvo los gases nobles, los átomos casi nunca se encuentran aislados: se unen entre sí formando moléculas o cristales. Se unen porque el conjunto tiene **menos energía** que los átomos separados.

{{< margen >}}La energía de enlace del \(\ce{H2}\) es 436 kJ/mol: es la energía que hay que aportar para romper un mol de enlaces, y la que se desprende al formarlos.{{< /margen >}}

Cuando dos átomos de hidrógeno se acercan, cada núcleo atrae al electrón del otro y la energía disminuye; si se acercan demasiado, predomina la repulsión entre los núcleos y la energía aumenta. Entre ambas situaciones hay una distancia en la que la energía es mínima: es la **longitud de enlace**, y la energía que se libera, la **energía de enlace**.

{{< figura src="curva-h.svg" alt="Gráfica de la energía frente a la distancia entre los núcleos de dos átomos de hidrógeno: a distancias cortas la energía sube mucho (repulsión entre los núcleos), tiene un mínimo de −436 kJ/mol a 74 pm (la molécula de H2) y tiende a cero cuando los átomos están separados." ancho="340" pie="Energía de dos átomos de hidrógeno según la distancia entre sus núcleos. El mínimo, a 74 pm, es la molécula de \(\ce{H2}\)." >}}

### La regla del octeto

{{< margen nota "Lewis y Kossel, 1916" >}}Propusieron que los átomos se unen para adquirir la configuración de un gas noble: Kossel para los compuestos iónicos y Lewis para los covalentes.{{< /margen >}}

Los gases nobles, con la capa de valencia completa <span class="nw">\((n\mathrm{s^2}\,n\mathrm{p^6})\),</span> apenas reaccionan. Los demás átomos tienden a **ganar, perder o compartir electrones** hasta tener ocho en su capa de valencia (dos el hidrógeno). Es una regla, no una ley: tiene excepciones, que veremos en el apartado 3.3.

### Tres tipos de enlace

{{< margen pau >}}Decidir el tipo de enlace es el primer paso de las cuestiones de propiedades: P15 b), P16 a), P21, P24 a) y P26 a).{{< /margen >}}

El tipo de enlace depende de la electronegatividad de los átomos que se unen:

| Se unen | Enlace | Qué hacen los electrones |
| :--- | :--- | :--- |
| **Metal y no metal** | Iónico | El metal los cede y el no metal los capta: se forman iones. |
| **No metal y no metal** | Covalente | Se comparten por pares. |
| **Metal y metal** | Metálico | Se deslocalizan por todo el cristal. |

{{< margen >}}Orientativamente, si la diferencia de electronegatividad supera 1,7, el enlace es predominantemente iónico. No hay una frontera neta: los enlaces covalentes entre átomos distintos tienen cierto carácter iónico.{{< /margen >}}

Los tres son enlaces fuertes, que unen átomos o iones. Además, entre las moléculas actúan **fuerzas intermoleculares**, mucho más débiles, de las que dependen el estado físico y la solubilidad de las sustancias moleculares (apartado 3.7).

## 3.2 El enlace iónico

Cuando un metal de energía de ionización baja se encuentra con un no metal de afinidad electrónica alta, el metal cede sus electrones de valencia y el no metal los capta. Los dos quedan con configuración de gas noble:

\[
\begin{aligned}
&\ce{Na}\ \mathrm{([Ne]\,3s^1)} \longrightarrow \ce{Na+}\ \mathrm{([Ne])} + \ce{e-}\\
&\ce{Cl}\ \mathrm{([Ne]\,3s^2\,3p^5)} + \ce{e-} \longrightarrow \ce{Cl-}\ \mathrm{([Ar])}
\end{aligned}
\]

El **enlace iónico** es la atracción electrostática entre los iones de signo contrario que se forman.

### Las redes iónicas

{{< margen >}}Por eso la fórmula de un compuesto iónico, \(\ce{NaCl}\) o <span class="nw">\(\ce{CaF2}\),</span> no representa una molécula: indica la proporción entre los iones.{{< /margen >}}

La atracción entre iones no tiene una dirección preferente: cada ion atrae a todos los de signo contrario que lo rodean. Por eso no se forman moléculas, sino **redes cristalinas**, en las que los iones se ordenan en tres dimensiones. El número de iones de signo contrario que rodean a cada ion es el **índice de coordinación**: 6 en el cloruro de sodio, 8 en el cloruro de cesio. Depende sobre todo de la relación entre los radios de los iones.

### La energía reticular

{{< margen pau >}}Energía reticular y Born-Haber: P14; comparar energías reticulares: P10 c), P16 c), P17 a) y c).{{< /margen >}}

La **energía reticular**, <span class="nw">\(U\),</span> es la energía que se desprende al formarse un mol de cristal iónico a partir de sus iones en estado gaseoso:

\[
\ce{Na^+(g) + Cl^-(g) -> NaCl(s)} \qquad U = -786\ \mathrm{kJ\,mol^{-1}}
\]

{{< margen >}}Algunos libros la definen al revés, como la energía necesaria para separar el cristal en sus iones gaseosos, y le dan signo positivo. El valor absoluto es el mismo.{{< /margen >}}

Mide la estabilidad del cristal: cuanto mayor es en valor absoluto, más fuertemente unidos están los iones. Como la fuerza entre los iones es la de Coulomb, la energía reticular es mayor cuanto **mayor es la carga** de los iones y **menor la distancia** entre ellos, es decir, cuanto más pequeños son:

{{< formula >}}|U| \propto \frac{z_+ \cdot z_-}{r_+ + r_-}{{< /formula >}}

donde \(z_+\) y \(z_-\) son las cargas de los iones (en valor absoluto) y \(r_+\) y <span class="nw">\(r_-\),</span> sus radios. También depende del tipo de red.

{{< margen >}}Del fluoruro al yoduro crece el radio del anión y la energía reticular disminuye. El <span class="nw">\(\ce{MgO}\),</span> con iones de carga \(2+\) y <span class="nw">\(2-\),</span> tiene una energía reticular unas cinco veces mayor que la del <span class="nw">\(\ce{NaCl}\).</span>{{< /margen >}}

|  | \(\ce{NaF}\) | \(\ce{NaCl}\) | \(\ce{NaBr}\) | \(\ce{NaI}\) | \(\ce{MgO}\) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **\(U\) (kJ/mol)** | −923 | −786 | −747 | −704 | ≈ −3800 |
| **Punto de fusión (°C)** | 993 | 801 | 747 | 661 | 2852 |

Así, al ordenar <span class="nw">\(\ce{NaCl}\),</span> \(\ce{NaF}\) y \(\ce{MgO}\) (ejemplo 3.1 del PDF): el \(\ce{NaF}\) supera al \(\ce{NaCl}\) porque el <span class="nw">\(\ce{F-}\),</span> con una capa menos, es más pequeño; el \(\ce{MgO}\) tiene iones de carga doble (producto de cargas 4 en lugar de 1) y pequeños. Cuanto mayor es la energía reticular, más cuesta separar los iones y más alto es el punto de fusión: <span class="nw">\(\ce{NaCl} < \ce{NaF} < \ce{MgO}\).</span>

### El ciclo de Born-Haber

La energía reticular no se puede medir directamente, porque no se pueden obtener los iones gaseosos aislados. Se calcula con el **ciclo de Born-Haber**: la formación del cristal a partir de los elementos se descompone en etapas cuya energía sí se conoce. Como la energía no depende del camino (es la ley de Hess, que se estudia en el tema 4), la entalpía de formación es la suma de las etapas:

{{< formula >}}\Delta H_f = \Delta H_{\text{sub}} + \tfrac{1}{2}\,\Delta H_{\text{dis}} + EI + AE + U{{< /formula >}}

{{< figura src="born-haber.svg" alt="Diagrama de niveles de energía del ciclo de Born-Haber del KCl: desde K(s) + ½ Cl2(g), subidas por sublimación (+89), media disociación (+121) e ionización (+419), una bajada por la afinidad electrónica (−349) hasta K+(g) + Cl−(g) y la gran bajada de la energía reticular U hasta KCl(s); la entalpía de formación, −437, va directamente de los elementos al KCl(s)." ancho="360" pie="Ciclo de Born-Haber del cloruro de potasio. Las energías están en kJ/mol. La entalpía de formación (naranja) es igual a la suma de las cinco etapas." >}}

{{< margen >}}Para formar un mol de \(\ce{KCl}\) solo hace falta medio mol de <span class="nw">\(\ce{Cl2}\):</span> se toma la mitad de la energía de disociación.{{< /margen >}}

{{< resuelto "3.2" "Energía reticular del cloruro de potasio" >}}
Calcula la energía reticular del \(\ce{KCl}\) con estos datos (en kJ/mol): entalpía de sublimación del potasio, 89; energía de disociación del <span class="nw">\(\ce{Cl2}\),</span> 242; energía de ionización del potasio, 419; afinidad electrónica del cloro, −349; entalpía de formación del <span class="nw">\(\ce{KCl(s)}\),</span> −437.
<!-- resolucion -->
Las etapas son: sublimar el potasio, <span class="nw">\(\ce{K(s) -> K(g)}\);</span> disociar medio mol de cloro, <span class="nw">\(\ce{1/2 Cl2(g) -> Cl(g)}\);</span> ionizar el potasio, <span class="nw">\(\ce{K(g) -> K^+(g) + e-}\);</span> formar el anión, <span class="nw">\(\ce{Cl(g) + e- -> Cl^-(g)}\);</span> y unir los iones, <span class="nw">\(\ce{K^+(g) + Cl^-(g) -> KCl(s)}\).</span> Despejando <span class="nw">\(U\):</span>

\[
\begin{aligned}
U &= \Delta H_f - \Delta H_{\text{sub}} - \tfrac{1}{2}\Delta H_{\text{dis}} - EI - AE\\
&= -437 - 89 - 121 - 419 + 349 = -717\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
\]
{{< /resuelto >}}

### Propiedades de los compuestos iónicos

{{< margen pau >}}Propiedades de los compuestos iónicos: P20 a) y c), P21 a), P24, P25 b) y c), P30 y P31.{{< /margen >}}

- Son **sólidos** a temperatura ambiente, con **puntos de fusión y ebullición altos**: para fundirlos hay que vencer la atracción entre los iones de toda la red.
- Son **duros** (cuesta rayarlos) pero **frágiles**: un golpe desplaza un plano de iones y enfrenta iones del mismo signo, que se repelen.
- Muchos son **solubles en agua**: las moléculas de agua, polares, rodean a los iones y los arrancan de la red (interacción ion-dipolo). No se disuelven en disolventes apolares.
- **No conducen la electricidad en estado sólido**, porque los iones están fijos en la red. **Conducen fundidos o disueltos**, cuando los iones pueden moverse.

{{< figura src="fragil.svg" alt="Arriba, dos filas de iones positivos y negativos alternados; tras desplazar una fila, quedan enfrentados iones del mismo signo, que se repelen. Abajo, dos filas de cationes metálicos en una nube de electrones; tras el desplazamiento, la nube los sigue uniendo." ancho="420" pie="Un golpe desplaza los planos de iones. En un cristal iónico enfrenta iones del mismo signo y el cristal se rompe; en un metal, los cationes siguen rodeados de electrones y el metal se deforma sin romperse." >}}

## 3.3 El enlace covalente: estructuras de Lewis

Cuando se unen dos no metales, ninguno cede electrones al otro: los dos tienen energías de ionización altas. Lo que hacen es **compartir pares de electrones**, de modo que cada uno completa su octeto. En la molécula de cloro, cada átomo tiene siete electrones de valencia y comparte uno con el otro:

{{< figura src="lewis-cl2.svg" alt="Estructura de Lewis del cloro: Cl–Cl, con tres pares solitarios en cada átomo." ancho="85" >}}

{{< margen >}}Un par compartido se representa con una raya. Los pares que no participan en el enlace son **pares solitarios** (o no enlazantes).{{< /margen >}}

Si se comparten dos o tres pares, el enlace es **doble** o **triple**: <span class="nw">\(\ce{O=O}\),</span> <span class="nw">\(\ce{N#N}\).</span>

### Cómo se dibuja una estructura de Lewis

{{< margen pau >}}Estructuras de Lewis: P5 a) y P9 a). Son también el primer paso para aplicar la TRPECV.{{< /margen >}}

1. Suma los electrones de valencia de todos los átomos (añade uno por cada carga negativa de un ion y quita uno por cada positiva).
2. Elige el **átomo central**: el menos electronegativo, sin contar el hidrógeno, que nunca es central.
3. Une los átomos externos al central con enlaces simples.
4. Completa el octeto de los átomos externos con pares solitarios (el hidrógeno solo tiene dos electrones).
5. Coloca los electrones que sobren en el átomo central.
6. Si el átomo central no tiene ocho electrones, convierte pares solitarios de los átomos vecinos en enlaces dobles o triples.

{{< resuelto "3.3" "Estructuras de Lewis del CO₂ y del HCN" >}}
Dibuja las estructuras de Lewis del dióxido de carbono y del cianuro de hidrógeno.
<!-- resolucion -->
<span class="nw">\(\ce{CO2}\):</span> \(4 + 2 \cdot 6 = 16\) electrones, 8 pares. El carbono es el central. Con dos enlaces simples y tres pares solitarios en cada oxígeno se usan los 8 pares, pero el carbono se queda con cuatro electrones: cada oxígeno convierte un par solitario en un segundo enlace.

<span class="nw">\(\ce{HCN}\):</span> \(1 + 4 + 5 = 10\) electrones, 5 pares. El central es el carbono. Con los enlaces H–C y C–N y tres pares en el nitrógeno se usan los 5 pares; el carbono tiene cuatro electrones, así que dos pares del nitrógeno pasan a formar un triple enlace:

![Estructuras de Lewis: O=C=O con dos pares solitarios en cada oxígeno, y H–C≡N con un par solitario en el nitrógeno.](lewis-co2-hcn.svg)
{{< /resuelto >}}

### Excepciones a la regla del octeto

- **Octeto incompleto.** El boro y el berilio forman moléculas en las que el átomo central tiene menos de ocho electrones: en el <span class="nw">\(\ce{BF3}\),</span> el boro tiene seis; en el <span class="nw">\(\ce{BeCl2}\),</span> el berilio tiene cuatro.
- **Octeto expandido.** Los elementos del tercer periodo y siguientes pueden tener más de ocho electrones, porque disponen de orbitales d vacíos: el fósforo en el \(\ce{PCl5}\) tiene diez; el azufre en el <span class="nw">\(\ce{SF6}\),</span> doce.

{{< figura src="lewis-octeto.svg" alt="Estructuras de Lewis del BF3 (boro con tres enlaces y sin pares solitarios) y del BeCl2 (Cl–Be–Cl, berilio sin pares solitarios)." ancho="240" >}}

{{< margen >}}En el ion amonio, <span class="nw">\(\ce{NH4+}\),</span> el nitrógeno pone los dos electrones del cuarto enlace, que se une al <span class="nw">\(\ce{H+}\).</span> Una vez formado, es igual que los otros tres.{{< /margen >}}

**Enlace covalente coordinado.** A veces los dos electrones del par compartido proceden del mismo átomo: es un **enlace covalente coordinado** (o dativo), como el que forma el amoníaco con un ion <span class="nw">\(\ce{H+}\).</span>

### Longitud y energía de enlace

{{< margen pau >}}Enlaces múltiples y longitud de enlace: P10 a) y P27 c).{{< /margen >}}

Cuantos más pares comparten dos átomos (mayor **orden de enlace**), más unidos están: el enlace es más corto y más fuerte.

| Enlace | Ejemplo | Longitud (pm) | Energía (kJ/mol) |
| :--- | :--- | ---: | ---: |
| **Simple, \(\ce{C-C}\)** | etano, \(\ce{CH3-CH3}\) | 154 | 347 |
| **Doble, \(\ce{C=C}\)** | eteno, \(\ce{CH2=CH2}\) | 134 | 614 |
| **Triple, \(\ce{C#C}\)** | etino, \(\ce{CH#CH}\) | 120 | 839 |

## 3.4 La geometría de las moléculas: TRPECV

La estructura de Lewis dice qué átomos están unidos, pero no la forma de la molécula. Para predecirla se usa la **teoría de repulsión de los pares de electrones de la capa de valencia** (TRPECV):

{{< clave "La idea de la TRPECV" >}}
Los pares de electrones de la capa de valencia del átomo central, **enlazantes y solitarios**, se repelen y se colocan **lo más lejos posible** unos de otros. Un enlace doble o triple cuenta como una sola dirección, igual que un enlace simple.
{{< /clave >}}

{{< margen pau >}}Geometría según la TRPECV: P1 a), P2 b), P3 b), P5 b), P7 a), P9 b), P11 b) y P12 a).{{< /margen >}}

Para aplicarla: *1)* dibuja la estructura de Lewis; *2)* cuenta las direcciones alrededor del átomo central (pares solitarios más átomos unidos); *3)* el número de direcciones da la disposición de los pares, y *4)* la geometría molecular se describe solo con la posición de los átomos.

{{< margen >}}Pares: enlazantes + solitarios del átomo central. En los dibujos, la cuña sale hacia el lector y el trazo discontinuo va hacia atrás; los lóbulos violetas son los pares solitarios.{{< /margen >}}

| Pares (disposición) | Geometría | Ángulo | Ejemplos |
| :--- | :--- | :---: | :--- |
| 2 + 0<br><small>lineal</small> | **lineal** | 180° | <span class="nw">\(\ce{BeCl2}\),</span> \(\ce{CO2}\)<br>{{< mini src="mol-becl2.svg" alt="BeCl2 lineal" ancho="66" >}} |
| 3 + 0<br><small>trigonal plana</small> | **trigonal plana** | 120° | \(\ce{BF3}\)<br>{{< mini src="mol-bf3.svg" alt="BF3 trigonal plana" ancho="58" >}} |
| 2 + 1<br><small>trigonal plana</small> | **angular** | < 120° | \(\ce{SO2}\)<br>{{< mini src="mol-so2.svg" alt="SO2 angular, con un par solitario en el azufre" ancho="58" >}} |
| 4 + 0<br><small>tetraédrica</small> | **tetraédrica** | 109,5° | <span class="nw">\(\ce{CH4}\),</span> \(\ce{CCl4}\)<br>{{< mini src="mol-ch4.svg" alt="CH4 tetraédrica" ancho="60" >}} |
| 3 + 1<br><small>tetraédrica</small> | **pirámide trigonal** | 107° | \(\ce{NH3}\)<br>{{< mini src="mol-nh3.svg" alt="NH3 en pirámide trigonal, con un par solitario en el nitrógeno" ancho="60" >}} |
| 2 + 2<br><small>tetraédrica</small> | **angular** | 104,5° | \(\ce{H2O}\)<br>{{< mini src="mol-h2o.svg" alt="H2O angular, con dos pares solitarios en el oxígeno" ancho="55" >}} |

{{< margen error >}}Decir que el \(\ce{NH3}\) es «tetraédrico». Sus cuatro pares sí se disponen en tetraedro, pero la geometría de la molécula, que solo cuenta los átomos, es una pirámide trigonal.{{< /margen >}}

**Los pares solitarios cierran los ángulos.** Un par solitario está atraído solo por un núcleo y ocupa más espacio que uno enlazante. Las repulsiones son mayores cuanto más pares solitarios intervienen:

\[
\text{solitario–solitario} > \text{solitario–enlazante} > \text{enlazante–enlazante}
\]

Por eso el ángulo pasa de 109,5° en el metano (ningún par solitario) a 107° en el amoníaco (uno) y a 104,5° en el agua (dos).

{{< margen nota "Ejemplo 3.4" >}}<span class="nw">\(\ce{AsH3}\):</span> el arsénico (grupo 15, como el nitrógeno) forma tres enlaces y le queda un par solitario: pirámide trigonal. <span class="nw">\(\ce{CS2}\):</span> <span class="nw">\(\ce{S=C=S}\),</span> sin pares solitarios en el carbono: lineal, 180°.{{< /margen >}}

{{< ampliacion "Cinco y seis pares" >}}
Con octeto expandido hay más direcciones. Cinco pares enlazantes, como en el <span class="nw">\(\ce{PCl5}\),</span> se disponen en una bipirámide trigonal (ángulos de 90° y 120°); seis, como en el <span class="nw">\(\ce{SF6}\),</span> en un octaedro (90°). En la PAU de Andalucía no se han preguntado.
{{< /ampliacion >}}

## 3.5 Enlace de valencia e hibridación

La teoría de Lewis no explica qué son los pares compartidos. La **teoría del enlace de valencia** (TEV) dice que un enlace covalente se forma cuando **se solapan dos orbitales atómicos** semiocupados, cada uno con un electrón, de espines opuestos. El par compartido ocupa la zona de solapamiento, entre los dos núcleos.

### Enlaces σ y π

- El **enlace \(\sigma\)** (sigma) se forma por **solapamiento frontal**, a lo largo del eje que une los núcleos. Todo enlace simple es <span class="nw">\(\sigma\).</span>
- El **enlace \(\pi\)** (pi) se forma por **solapamiento lateral** de dos orbitales p paralelos, por encima y por debajo del eje. Es más débil que el \(\sigma\) e impide que la molécula gire alrededor del enlace.

{{< margen >}}El enlace del \(\ce{N2}\) es triple: un enlace \(\sigma\) y dos <span class="nw">\(\pi\),</span> formados con los tres orbitales 2p semiocupados de cada nitrógeno.{{< /margen >}}

Un enlace doble está formado por un enlace \(\sigma\) y uno <span class="nw">\(\pi\);</span> un enlace triple, por uno \(\sigma\) y dos <span class="nw">\(\pi\).</span>

### La hibridación

{{< margen nota "Promoción" >}}El carbono, <span class="nw">\(\mathrm{1s^2\,2s^2\,2p^2}\),</span> tiene dos electrones desapareados. Un electrón 2s pasa al orbital 2p vacío y quedan cuatro: el carbono puede formar cuatro enlaces.{{< /margen >}}

El metano tiene cuatro enlaces C–H iguales a 109,5°, pero los orbitales del carbono (un 2s y tres 2p, a 90° entre sí) no son iguales ni tienen esas direcciones. La TEV lo explica con la **hibridación**: los orbitales de valencia del átomo central se combinan y forman el mismo número de **orbitales híbridos**, iguales entre sí y orientados según la TRPECV.

{{< figura src="hibridos.svg" alt="Tres dibujos de orbitales híbridos: sp3, cuatro lóbulos a 109,5°; sp2, tres lóbulos a 120° en un plano y un orbital p perpendicular; sp, dos lóbulos opuestos a 180° y dos orbitales p perpendiculares." ancho="380" pie="Orbitales híbridos (violeta) y orbitales p sin hibridar (verde). Los orbitales p que quedan forman los enlaces \(\pi\)." >}}

{{< margen pau >}}Hibridación del átomo central: P1 b), P2 c), P3 d), P4 c), P6 a), P7 b), P9 c), P11 c), P12 b), P13 a) y P18 c).{{< /margen >}}

| Pares del central | Hibridación | Disposición | Ejemplos |
| :---: | :---: | :--- | :--- |
| 2 | sp | lineal, 180° | <span class="nw">\(\ce{BeCl2}\);</span> el carbono en el \(\ce{CO2}\) y en el etino |
| 3 | sp² | trigonal plana, 120° | <span class="nw">\(\ce{BF3}\);</span> el carbono en el eteno |
| 4 | sp³ | tetraédrica, 109,5° | <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{NH3}\),</span> \(\ce{H2O}\) |

{{< margen error >}}Contar los enlaces \(\pi\) al decidir la hibridación. Solo cuentan los enlaces \(\sigma\) y los pares solitarios: el carbono del \(\ce{CO2}\) tiene dos dobles enlaces y es sp.{{< /margen >}}

La hibridación se deduce del número de pares del átomo central, contando los pares solitarios y cada átomo unido una sola vez. Los pares solitarios también ocupan híbridos: el nitrógeno del amoníaco y el oxígeno del agua son sp³.

{{< margen nota "Ejemplo 3.5" >}}En el propino, <span class="nw">\(\ce{CH#C-CH3}\),</span> los dos carbonos del triple enlace son sp y el del <span class="nw">\(\ce{CH3}\),</span> sp³. Tiene \(4 + 1 + 1 = 6\) enlaces \(\sigma\) y 2 enlaces \(\pi\) (los del triple enlace).{{< /margen >}}

## 3.6 La polaridad de las moléculas

### Enlaces polares

{{< margen >}}Electronegatividades de Pauling: H 2,20; C 2,55; S 2,58; N 3,04; Cl 3,16; O 3,44; F 3,98.{{< /margen >}}

Si los dos átomos de un enlace covalente son iguales, el par se comparte por igual: el enlace es **apolar** <span class="nw">(\(\ce{H2}\),</span> <span class="nw">\(\ce{Cl2}\)).</span> Si son distintos, el más electronegativo atrae más el par y adquiere una carga parcial negativa, <span class="nw">\(\delta^-\);</span> el otro queda con una carga parcial positiva, <span class="nw">\(\delta^+\).</span> El enlace es **polar**, y lo es más cuanto mayor es la diferencia de electronegatividad.

{{< margen nota "Momento dipolar" >}}<span class="nw">\(\vec\mu = q\,\vec d\).</span> Se mide en debyes: 1 D = \(3{,}34\cdot 10^{-30}\) C·m. El del agua es 1,85 D.{{< /margen >}}

La polaridad de un enlace se mide con el **momento dipolar**, <span class="nw">\(\vec\mu\),</span> un vector que va a lo largo del enlace. En los dibujos lo representaremos con una flecha que apunta hacia el átomo más electronegativo.

### Moléculas polares y apolares

{{< margen pau >}}Polaridad de la molécula: P1 c), P2 d), P3 c), P4 a), P5 c), P6 b), P7 c), P8, P12 c), P13 b) y P15 c).{{< /margen >}}

El momento dipolar de la molécula es la **suma vectorial** de los de sus enlaces, así que depende de la geometría:

- Si la molécula es **simétrica** y todos los átomos unidos al central son iguales, los momentos se anulan: la molécula es **apolar** aunque sus enlaces sean polares <span class="nw">(\(\ce{CO2}\),</span> <span class="nw">\(\ce{BF3}\),</span> <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{CCl4}\)).</span>
- Si el átomo central tiene **pares solitarios** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{NH3}\))</span> o los átomos unidos son **distintos** <span class="nw">(\(\ce{CH3Cl}\)),</span> los momentos no se anulan: la molécula es **polar**.

{{< figura src="polaridad.svg" alt="Cuatro moléculas con los momentos de enlace: CO2, lineal, los dos momentos opuestos se anulan (apolar); H2O, angular, momento resultante hacia arriba (polar); BF3, trigonal plana, se anulan (apolar); NH3, pirámide trigonal, momento resultante (polar)." ancho="440" pie="Momentos dipolares de enlace (flechas finas) y momento resultante de la molécula (flecha gruesa). La geometría decide si se anulan." >}}

{{< margen error >}}Pensar que una molécula con enlaces polares tiene que ser polar, o que una molécula tetraédrica es siempre apolar. El \(\ce{CO2}\) tiene enlaces polares y es apolar; el \(\ce{CH3Cl}\) es tetraédrico y polar.{{< /margen >}}

{{< resuelto "3.6" "Tetracloruro de carbono y triclorometano" >}}
Justifica si son polares las moléculas \(\ce{CCl4}\) y <span class="nw">\(\ce{CHCl3}\).</span>
<!-- resolucion -->
En las dos, el carbono tiene cuatro pares enlazantes y ningún solitario: son tetraédricas, con el carbono sp³. Los enlaces \(\ce{C-Cl}\) son polares (3,16 frente a 2,55).

En el <span class="nw">\(\ce{CCl4}\),</span> los cuatro momentos son iguales y están dirigidos hacia los vértices de un tetraedro regular: se anulan y la molécula es **apolar**. En el <span class="nw">\(\ce{CHCl3}\),</span> uno de los enlaces es <span class="nw">\(\ce{C-H}\),</span> mucho menos polar que los <span class="nw">\(\ce{C-Cl}\):</span> los momentos no se compensan y la molécula es **polar**.
{{< /resuelto >}}

## 3.7 Las fuerzas intermoleculares

{{< margen >}}Un enlace covalente tiene entre 150 y 1000 kJ/mol; un enlace de hidrógeno, entre 10 y 40; las fuerzas de Van der Waals, unos pocos.{{< /margen >}}

Las moléculas se atraen entre sí con fuerzas mucho más débiles que los enlaces. Cuando una sustancia molecular funde o hierve, **no se rompen los enlaces covalentes**, sino estas **fuerzas intermoleculares**. Por eso de ellas dependen los puntos de fusión y ebullición de las sustancias moleculares y su solubilidad.

### Fuerzas de Van der Waals

- **Dipolo-dipolo.** Entre moléculas polares: el extremo \(\delta^+\) de una atrae el \(\delta^-\) de la vecina <span class="nw">(\(\ce{HCl}\),</span> <span class="nw">\(\ce{CH3Cl}\)).</span>
- **Fuerzas de dispersión** (de London). El movimiento de los electrones crea en cada instante pequeños dipolos, que inducen otros en las moléculas vecinas. Actúan entre **todas las moléculas** y son las únicas entre las apolares. Son **mayores cuanto más grande es la molécula**: tiene más electrones y su nube se deforma con más facilidad.

{{< margen pau >}}Tamaño y fuerzas de dispersión: P18 a), P20 d), P22 c) y P28 b) y c).{{< /margen >}}

Por eso, a temperatura ambiente, el flúor y el cloro son gases, el bromo es líquido y el yodo, sólido; y en los alcanos el punto de ebullición aumenta con el número de carbonos.

### El enlace de hidrógeno

{{< margen error >}}Creer que hay enlace de hidrógeno en cualquier molécula con hidrógeno. El \(\ce{CH4}\) y el \(\ce{H2S}\) no lo forman: el hidrógeno tiene que estar unido a F, O o N.{{< /margen >}}

Cuando el hidrógeno está unido a un átomo **muy electronegativo y pequeño (F, O o N)**, queda casi sin electrones y atrae con fuerza un par solitario de un átomo de F, O o N de otra molécula. Es el **enlace de hidrógeno** (o puente de hidrógeno), la más fuerte de las fuerzas intermoleculares.

{{< figura src="ebullicion.svg" alt="Gráfica de los puntos de ebullición de los hidruros de los grupos 14 a 17 en los periodos 2 a 5. En el grupo 14 (de CH4 a SnH4) aumentan siempre; en los grupos 15, 16 y 17, el primero (NH3, H2O y HF) es mucho más alto que el siguiente: el H2O hierve a 100 °C." ancho="300" pie="Puntos de ebullición de los hidruros de los grupos 14 a 17. En cada grupo aumentan con el tamaño, salvo el \(\ce{NH3}\), el \(\ce{H2O}\) y el \(\ce{HF}\), que forman enlaces de hidrógeno." >}}

{{< margen pau >}}Enlace de hidrógeno: P17 b), P19 d), P20 b), P22 a) y b), P26, P27 b), P28 a) y P29 a) y b).{{< /margen >}}

Explica el comportamiento anómalo del agua: sin enlaces de hidrógeno herviría hacia −80 °C, como cabría esperar por su tamaño; hierve a 100 °C. También es fundamental en los seres vivos: mantiene unidas las dos hebras del ADN (dos enlaces entre adenina y timina, tres entre guanina y citosina) y da forma a las proteínas.

{{< ampliacion "Por qué el hielo flota" >}}
En el hielo, cada molécula de agua forma cuatro enlaces de hidrógeno dirigidos en tetraedro, y las moléculas quedan en una red abierta, con huecos. Al fundir, parte de esos enlaces se rompen y las moléculas se acercan: el agua líquida (1,00 g/cm³) es más densa que el hielo (0,92 g/cm³). Por eso los lagos se hielan por arriba y la vida sigue debajo.
{{< /ampliacion >}}

### Cómo comparar puntos de ebullición

{{< clave "Comparar sustancias moleculares" >}}
Si las moléculas tienen un **tamaño parecido**, decide el tipo de fuerza:

\[
\text{enlace de hidrógeno} > \text{dipolo-dipolo} > \text{solo dispersión}
\]

Si tienen el **mismo tipo de fuerzas**, decide el tamaño: la molécula mayor tiene fuerzas de dispersión más intensas.
{{< /clave >}}

{{< margen >}}El etanol y el dimetil éter tienen la misma fórmula molecular, <span class="nw">\(\ce{C2H6O}\):</span> son isómeros (tema 9).{{< /margen >}}

{{< resuelto "3.7" "Tres sustancias de masa parecida" >}}
El etanol, <span class="nw">\(\ce{CH3CH2OH}\),</span> y el dimetil éter, <span class="nw">\(\ce{CH3OCH3}\),</span> tienen la misma masa molar, 46 g/mol; la del propano, <span class="nw">\(\ce{CH3CH2CH3}\),</span> es 44 g/mol. Explica por qué sus puntos de ebullición son, respectivamente, 78 °C, −24 °C y −42 °C.
<!-- resolucion -->
Como el tamaño es parecido, las fuerzas de dispersión son parecidas, y la diferencia la marca el tipo de fuerza. El propano es apolar: solo tiene fuerzas de dispersión, y es el que hierve más bajo. El dimetil éter es polar (el oxígeno tiene dos pares solitarios y la molécula es angular en torno a él): suma fuerzas dipolo-dipolo. El etanol tiene un hidrógeno unido al oxígeno y sus moléculas forman **enlaces de hidrógeno**: es el de punto de ebullición más alto, y el único líquido a temperatura ambiente.
{{< /resuelto >}}

### La solubilidad

{{< margen pau >}}Solubilidad en agua: P1 d), P4 b), P6 c), P13 c), P18 b), P19 c), P21 a) y d), P24 c), P26 c) y P30 a).{{< /margen >}}

Una sustancia se disuelve en un disolvente cuando las nuevas atracciones entre sus partículas y las del disolvente compensan las que se rompen. En la práctica, **lo semejante disuelve a lo semejante**:

- En el **agua**, polar, se disuelven los compuestos iónicos (ion-dipolo) y las sustancias que forman enlaces de hidrógeno con ella (metanol, etanol, amoníaco). Las moléculas polares pequeñas se disuelven algo.
- Las sustancias **apolares** <span class="nw">(\(\ce{I2}\),</span> <span class="nw">\(\ce{CCl4}\),</span> aceites) no se disuelven en agua, pero sí en disolventes apolares, como el hexano.

## 3.8 El enlace metálico

### El modelo del gas electrónico

{{< margen pau >}}Enlace metálico y propiedades de los metales: P20 c), P21 b), P23 b), P30 c) y P31 b).{{< /margen >}}

Los metales tienen pocos electrones de valencia y energías de ionización bajas. En un cristal metálico, cada átomo cede sus electrones de valencia, que quedan **deslocalizados**: no pertenecen a ningún átomo, sino a todo el cristal. El metal es una **red de cationes** inmersa en una **nube** (o gas) **de electrones**, que los mantiene unidos.

{{< figura src="metal.svg" alt="Tres filas de cationes metálicos con signo + dentro de una nube de puntos que representan electrones deslocalizados." ancho="300" pie="Modelo del gas electrónico. En un metal no hay aniones: solo cationes y electrones." >}}

### La teoría de bandas

{{< margen >}}Los orbitales de \(N\) átomos forman \(N\) orbitales del cristal, con energías tan próximas que forman una banda continua.{{< /margen >}}

En un cristal, los orbitales de todos los átomos se combinan en **bandas de energía**. Los electrones de valencia ocupan la **banda de valencia**; por encima está la **banda de conducción**. Un sólido conduce la electricidad si hay electrones que pueden pasar a niveles vacíos cercanos y moverse por el cristal:

- En los **conductores** (los metales), la banda de valencia está semillena o se solapa con la de conducción.
- En los **aislantes**, las separa una zona de energía prohibida muy ancha.
- En los **semiconductores** (silicio, germanio), la separación es pequeña: con la temperatura o la luz algunos electrones saltan a la banda de conducción, y su conductividad aumenta al calentarlos, al revés que en los metales.

{{< figura src="bandas.svg" alt="Tres parejas de bandas de energía: en el conductor, la banda de valencia y la de conducción se solapan; en el semiconductor las separa un hueco pequeño; en el aislante, un hueco grande." ancho="340" pie="Bandas de valencia (violeta) y de conducción (claro). Lo que distingue un conductor, un semiconductor y un aislante es la separación entre ellas." >}}

{{< margen nota "Dopado" >}}Al añadir al silicio un poco de fósforo (cinco electrones de valencia) sobran electrones: semiconductor tipo n. Con boro (tres) faltan: tipo p.{{< /margen >}}

**Semiconductores y superconductores.** Los semiconductores son la base de la electrónica: transistores y chips, diodos LED y células solares. Los **superconductores** son materiales que, por debajo de una temperatura crítica, conducen la corriente sin ninguna resistencia; se usan en los imanes de los equipos de resonancia magnética y en los trenes de levitación magnética.

### Propiedades de los metales

- Son **buenos conductores** de la electricidad y del calor, en estado sólido y fundidos: los electrones deslocalizados se mueven con libertad.
- Son **dúctiles** (se estiran en hilos) y **maleables** (en láminas): al desplazar los planos de cationes, la nube de electrones los sigue uniendo (figura del apartado 3.2).
- Tienen **brillo** metálico: los electrones libres absorben y reemiten la luz.
- Sus puntos de fusión son muy variados: el mercurio funde a −39 °C, el sodio a 98 °C y el wolframio a 3422 °C. No se disuelven en agua.

## 3.9 Propiedades y tipo de sustancia

### Sustancias covalentes moleculares y redes covalentes

Las sustancias covalentes son de dos tipos muy distintos:

- **Moleculares** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{CO2}\),</span> <span class="nw">\(\ce{CH4}\),</span> <span class="nw">\(\ce{I2}\)):</span> los átomos forman moléculas, y las moléculas se unen por fuerzas intermoleculares débiles. Tienen puntos de fusión bajos (muchas son gases o líquidos) y no conducen la electricidad.
- **Redes covalentes** (diamante, grafito, sílice <span class="nw">\(\ce{SiO2}\)):</span> todos los átomos del cristal están unidos por enlaces covalentes; el cristal entero es una «molécula gigante». Para fundirlos hay que romper enlaces covalentes: sus puntos de fusión son altísimos (más de 3500 °C el diamante), son muy duros e insolubles.

{{< margen >}}El grafito, a diferencia del diamante, conduce la electricidad: cada carbono es sp² y los electrones de sus orbitales p están deslocalizados a lo largo de cada lámina.{{< /margen >}}

Por eso (ejemplo 3.8 del PDF) el \(\ce{CO2}\) es un gas y el \(\ce{SiO2}\) funde a unos 1700 °C, aunque el silicio y el carbono están en el mismo grupo: el carbono forma moléculas \(\ce{O=C=O}\) completas, lineales y apolares, unidas solo por fuerzas de dispersión; el silicio, más grande, no forma dobles enlaces con el oxígeno y se une con enlaces simples a cuatro oxígenos, formando una red covalente tridimensional.

| | Iónicas | Moleculares | Redes covalentes | Metálicas |
| :--- | :--- | :--- | :--- | :--- |
| **Partículas** | iones | moléculas | átomos | cationes y electrones |
| **Al fundir se rompen** | enlaces iónicos | fuerzas intermoleculares | enlaces covalentes | enlace metálico |
| **A 25 °C** | sólidas | gases, líquidas o sólidas blandas | sólidas | sólidas (salvo el Hg) |
| **Punto de fusión** | alto | bajo | muy alto | variable |
| **En agua** | muchas solubles | polares algo; apolares no | insolubles | insolubles |
| **Conductividad** | fundidas o disueltas | no | no (salvo el grafito) | sí, sólidas |
| **Mecánicas** | duras y frágiles | blandas | muy duras | dúctiles y maleables |
| **Ejemplos** | <span class="nw">\(\ce{NaCl}\),</span> \(\ce{CaO}\) | <span class="nw">\(\ce{H2O}\),</span> <span class="nw">\(\ce{I2}\),</span> \(\ce{CH4}\) | diamante, \(\ce{SiO2}\) | Fe, Cu, Na |

### Cómo justificar una propiedad

{{< margen nota "En la PAU" >}}Las cuestiones de propiedades piden siempre «atendiendo al tipo de enlace» o «justifique». No basta con decir «es iónico»: hay que decir qué se rompe o qué se mueve.{{< /margen >}}

La tabla resume las propiedades de los cuatro tipos de sustancias. Para justificar una propiedad: *1)* identifica el tipo de sustancia a partir de los elementos que la forman; *2)* di qué partículas la forman y qué las une (lo que hay que vencer para fundirla o disolverla, o lo que se mueve para conducir), y *3)* relaciónalo con la propiedad y concluye.

## Así lo pregunta la PAU {.pau}

Cinco de las 31 cuestiones de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="4" ref="Julio 2024 · Titular" apartado="Pregunta B3" >}}
Dadas las siguientes moléculas \(\ce{NCl3}\) y <span class="nw">\(\ce{BCl3}\):</span> *a)* Explique por qué el \(\ce{NCl3}\) presenta carácter polar y, sin embargo, el \(\ce{BCl3}\) es apolar. *b)* Justifique la solubilidad en agua de ambas sustancias. *c)* Indique la hibridación del átomo central en cada una de las moléculas.
<!-- solucion -->
*a)* El nitrógeno tiene tres pares enlazantes y uno solitario: el \(\ce{NCl3}\) es una pirámide trigonal y los momentos \(\ce{N-Cl}\) no se anulan. El boro tiene tres pares enlazantes y ninguno solitario: el \(\ce{BCl3}\) es trigonal plano y los tres momentos, iguales, se anulan. *b)* El <span class="nw">\(\ce{NCl3}\),</span> polar, es algo soluble; el <span class="nw">\(\ce{BCl3}\),</span> apolar, no. *c)* N: sp³; B: sp².
{{< /pau >}}

{{< pau n="14" ref="Julio 2021 · Suplente" apartado="Pregunta B3" >}}
*a)* ¿Qué es la energía reticular? Indique de qué factores depende. *b)* Realice un esquema del ciclo de Born-Haber para el NaCl. *c)* Calcule la energía reticular del NaCl a partir de los siguientes datos: entalpía de sublimación del Na(s) = 109 kJ/mol; entalpía de disociación del \(\ce{Cl2(g)}\) = 242 kJ/mol; energía de ionización del Na(g) = 496 kJ/mol; afinidad electrónica del Cl(g) = −348 kJ/mol; entalpía de formación del NaCl(s) = −411 kJ/mol.
<!-- solucion -->
*a)* Es la energía que se desprende al formarse un mol de cristal a partir de sus iones gaseosos; es mayor cuanto mayor es la carga de los iones y menor su tamaño. *b)* Como la figura del apartado 3.2, con sodio en lugar de potasio. *c)* <span class="nw">\(U = -411 - 109 - 121 - 496 + 348\)</span> <span class="nw">\(= -789\ \mathrm{kJ\,mol^{-1}}\).</span>
{{< /pau >}}

{{< pau n="16" ref="Julio 2023 · Titular" apartado="Pregunta B3" >}}
Responda a las siguientes cuestiones de manera razonada: *a)* Dados los compuestos \(\ce{CaF2}\) y <span class="nw">\(\ce{CO2}\),</span> identifique el tipo de enlace que predomina en cada uno de ellos. *b)* Ordene los compuestos <span class="nw">\(\ce{CaF2}\),</span> \(\ce{CO2}\) y \(\ce{H2O}\) de menor a mayor punto de ebullición. *c)* De los compuestos <span class="nw">\(\ce{NaF}\),</span> \(\ce{KF}\) y \(\ce{LiF}\) ¿cuál tiene mayor energía reticular?
<!-- solucion -->
*a)* <span class="nw">\(\ce{CaF2}\):</span> iónico (metal y no metal); <span class="nw">\(\ce{CO2}\):</span> covalente (dos no metales). *b)* <span class="nw">\(\ce{CO2} < \ce{H2O} < \ce{CaF2}\):</span> el \(\ce{CO2}\) es apolar (solo dispersión), el agua forma enlaces de hidrógeno y el \(\ce{CaF2}\) es una red iónica. *c)* El <span class="nw">\(\ce{LiF}\):</span> las cargas son iguales y el \(\ce{Li+}\) es el catión más pequeño.
{{< /pau >}}

{{< pau n="18" ref="Junio 2026 · Titular" apartado="Pregunta 1B" >}}
Justifique si son verdaderas o falsas las siguientes afirmaciones: *a)* El \(\ce{CH4}\) tiene un punto de fusión menor que el <span class="nw">\(\ce{CCl4}\).</span> *b)* El \(\ce{CCl4}\) no es soluble en agua. *c)* El átomo central del \(\ce{BF3}\) presenta una hibridación sp³. *d)* El \(\ce{BF3}\) es un buen conductor de la electricidad.
<!-- solucion -->
*a)* Verdadera: los dos son apolares, y el <span class="nw">\(\ce{CCl4}\),</span> mayor, tiene fuerzas de dispersión más intensas. *b)* Verdadera: es apolar. *c)* Falsa: tres pares enlazantes y ninguno solitario, sp². *d)* Falsa: es una sustancia molecular, sin cargas que puedan moverse.
{{< /pau >}}

{{< pau n="23" ref="Junio 2024 · Suplente" apartado="Pregunta B3" >}}
Justifique si las siguientes afirmaciones son verdaderas o falsas: *a)* Si una molécula es apolar no puede contener enlaces polares. *b)* En un sólido metálico los cationes y aniones ocupan posiciones fijas dentro de la red metálica. *c)* La molécula de \(\ce{BCl3}\) tiene geometría plana triangular.
<!-- solucion -->
*a)* Falsa: el \(\ce{CO2}\) o el \(\ce{CCl4}\) tienen enlaces polares y son apolares, porque los momentos se anulan por simetría. *b)* Falsa: en un metal no hay aniones, solo cationes y electrones deslocalizados. *c)* Verdadera: tres pares enlazantes, ninguno solitario, a 120°.
{{< /pau >}}

Las 31 cuestiones de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Tipos de enlace**

Metal + no metal: iónico · no metal + no metal: covalente · metal + metal: metálico

**Enlace iónico**

<span class="nw">\(|U| \propto z_+ z_-/(r_+ + r_-)\):</span> más carga y menos tamaño, más \(U\) y más punto de fusión.

Born-Haber: \(\Delta H_f = \Delta H_{\text{sub}} + \tfrac12\Delta H_{\text{dis}} + EI + AE + U\)

**Lewis y TRPECV**

Pares del central (enlazantes + solitarios): 2 lineal · 3 trigonal · 4 tetraédrica. Geometría: solo los átomos.

Solitarios cierran ángulos: 109,5° (CH₄), 107° (NH₃), 104,5° (H₂O).

**Hibridación**

2 pares sp · 3 sp² · 4 sp³. Doble: σ + π; triple: σ + 2π.
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Polaridad</p><p>Enlaces polares + geometría simétrica = molécula apolar. Pares solitarios o átomos distintos = polar.</p></div>

**Fuerzas intermoleculares**

Enlace de hidrógeno (H unido a F, O o N) > dipolo-dipolo > dispersión. Mismo tipo: decide el tamaño.

Lo semejante disuelve a lo semejante.

**Metálico**

Cationes en una nube de electrones: conductores, dúctiles y maleables. Bandas: conductor, semiconductor, aislante.

**Ideas que suelen preguntar**

- Al hervir una sustancia molecular no se rompen enlaces covalentes.
- Los iónicos conducen fundidos o disueltos, no sólidos.
- <span class="nw">\(\ce{NH3}\):</span> pirámide trigonal, no «tetraédrica».
- Redes covalentes: puntos de fusión altísimos.
{{< /resumen >}}
