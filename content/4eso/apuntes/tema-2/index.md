---
title: "Tema 2: El enlace químico"
description: "Resumen del tema: enlace y energía, enlace iónico y redes cristalinas, enlace covalente y estructuras de Lewis, polaridad, fuerzas intermoleculares, redes covalentes y enlace metálico."
summary: "Enlace iónico, covalente y metálico, estructuras de Lewis, polaridad, fuerzas intermoleculares y propiedades de las sustancias."
date: 2026-12-02
weight: 20
tema: 2
materia: ["quimica"]
pdf: "apuntes-enlace-quimico.pdf"
tags: ["enlace iónico", "enlace covalente", "enlace metálico", "estructuras de lewis", "fuerzas intermoleculares"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. El enlace químico

Los átomos se unen para alcanzar una configuración más estable, normalmente con 8 electrones en su capa de valencia (**regla del octeto**).

{{< caja idea "Enlace químico:" >}}
fuerza que mantiene unidos a los átomos. Se forma porque los átomos unidos tienen **menos energía** que separados.
{{< /caja >}}

{{< figura src="curva-energia.png" alt="Gráfica de la energía de dos átomos frente a la distancia entre sus núcleos: lejos no interaccionan, al acercarse predominan las atracciones y la energía baja hasta un mínimo (distancia de enlace); más cerca predominan las repulsiones" pie="El enlace se forma a la distancia en la que la energía es mínima." ancho="500" >}}

| Elementos que se unen | Enlace | Qué pasa con los electrones |
| :--- | :--- | :--- |
| **Metal + no metal** | Iónico | Se **transfieren** del metal al no metal. |
| **No metal + no metal** | Covalente | Se **comparten**. |
| **Metal + metal** | Metálico | Quedan **deslocalizados** por todo el metal. |

## 2. El enlace iónico

El metal cede electrones y forma un **catión**; el no metal los gana y forma un **anión**. Los iones de signo opuesto se atraen.

{{< figura src="lif.png" alt="Formación del fluoruro de litio: el litio (1s2 2s1) cede su electrón de valencia al flúor (1s2 2s2 2p5); quedan el ion Li+ (1s2) y el ion F− (1s2 2s2 2p6)" ancho="560" >}}

En el cloruro de calcio, cada calcio cede 2 electrones, uno a cada cloro: \(\ce{Ca^2+}\) y dos <span class="nw">\(\ce{Cl-}\),</span> es decir, <span class="nw">\(\ce{CaCl2}\).</span>

Los iones no forman moléculas, sino **redes cristalinas**. El **índice de coordinación** es el número de iones de signo contrario que rodean a cada ion: 6 en el \(\ce{NaCl}\) y 8 en el <span class="nw">\(\ce{CsCl}\).</span>

{{< figura src="nacl.png" alt="Red cristalina del cloruro de sodio: modelo de bolas y varillas y modelo compacto, con iones Na+ pequeños y Cl− grandes alternados" pie="Red del NaCl: bolas y varillas (izquierda) y modelo compacto (derecha)." ancho="420" >}}

{{< figtexto lado="derecha" src="fractura.png" alt="Fractura de un cristal iónico: al aplicar una fuerza, una capa de iones se desplaza, quedan enfrentados iones del mismo signo y el cristal se rompe por la repulsión" ancho="300" >}}
**Propiedades de las sustancias iónicas:**
- Sólidas, **duras** pero **frágiles**: un golpe enfrenta iones del mismo signo y el cristal se rompe.
- Temperaturas de fusión **altas**.
- Muchas son **solubles en agua**.
- Conducen la electricidad solo **fundidas o disueltas**, cuando los iones pueden moverse.
{{< /figtexto >}}

## 3. El enlace covalente

Dos no metales **comparten** pares de electrones para completar el octeto. Así se forman **moléculas**. Si comparten 1, 2 o 3 pares, el enlace es simple, doble o triple: cuanto más múltiple, más fuerte.

{{< figura src="multiples.svg" alt="Estructuras de Lewis del Cl2 (enlace simple), el O2 (enlace doble) y el N2 (enlace triple), a partir de las configuraciones electrónicas de los átomos" ancho="440" >}}

### Estructuras de Lewis paso a paso

1. **Esqueleto:** el átomo central suele ser el menos electronegativo; el H siempre va en un extremo.
2. **Electrones de valencia** <span class="nw">\(N_v\):</span> se suman los de todos los átomos.
3. **Electrones para completar el octeto:** \(N_{\text{máx}} = 8 \cdot (\text{átomos que no son H}) + 2 \cdot (\text{átomos de H})\)
4. **Electrones enlazantes:** <span class="nw">\(N_e = N_{\text{máx}} - N_v\).</span> Pares enlazantes: <span class="nw">\(N_e / 2\).</span>
5. **Electrones no enlazantes:** <span class="nw">\(N_{ne} = N_v - N_e\).</span> Pares solitarios: <span class="nw">\(N_{ne} / 2\).</span>

{{< caja ejemplo "agua (H₂O)" >}}
<span class="nw">\(N_v = 6 + 2 \cdot 1 = 8\);</span> <span class="nw">\(N_{\text{máx}} = 8 + 2 \cdot 2 = 12\);</span> \(N_e = 12 - 8 = 4\) (2 enlaces); \(N_{ne} = 8 - 4 = 4\) (2 pares solitarios en el O).
{{< /caja >}}

{{< figura src="lewis.svg" alt="Estructuras de Lewis del agua (H–O–H con dos pares solitarios en el oxígeno), del dióxido de carbono (O=C=O), del amoniaco (N con tres H y un par solitario) y del metano (C con cuatro H)" ancho="480" >}}

## 4. La polaridad

Si los dos átomos tienen distinta **electronegatividad**, el más electronegativo atrae más los electrones del enlace y aparecen cargas parciales \(\delta^+\) y <span class="nw">\(\delta^-\).</span>

{{< figura src="escala-polaridad.png" alt="Escala de polaridad del enlace: Cl–Cl covalente apolar, H–Cl covalente polar con cargas parciales y Na+ Cl− iónico" ancho="500" >}}

| Diferencia de electronegatividad | Enlace |
| :--- | :--- |
| \(\Delta EN \approx 0\) | Covalente apolar |
| \(0 < \Delta EN < 1{,}7\) | Covalente polar |
| \(\Delta EN \geq 1{,}7\) | Iónico |

Una molécula con enlaces polares es **apolar si es simétrica**, porque las polaridades se anulan <span class="nw">(\(\ce{CO2}\),</span> <span class="nw">\(\ce{CH4}\)),</span> y **polar si no lo es** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{NH3}\)).</span>

{{< figura src="polaridad-molecular.png" alt="CO2, molécula lineal: los dos dipolos son iguales y opuestos y se anulan (apolar). H2O, molécula angular: los dipolos no se anulan y hay un dipolo total (polar)" ancho="460" >}}

{{< caja cuidado "¡Cuidado! El valor 1,7 es orientativo." >}}
y la estructura de Lewis no indica la forma de la molécula: el agua se dibuja recta, pero es angular.
{{< /caja >}}

## 5. Fuerzas intermoleculares

Dentro de cada molécula hay enlaces covalentes; **entre** moléculas actúan fuerzas mucho más débiles. Cuanto más intensas, más altas son las temperaturas de fusión y ebullición.

{{< figtexto lado="derecha" src="puente-h.png" alt="Enlace de hidrógeno entre dos moléculas de agua: el H (δ+) de una se une al O (δ−) de la otra" ancho="200" >}}
De más a menos intensas:
1. **Enlaces de hidrógeno:** entre un H unido a N, O o F y un átomo de N, O o F de otra molécula. Explican que el agua sea líquida a 25 °C.
2. **Dipolo-dipolo:** entre moléculas polares.
3. **Dispersión (London):** en todas las moléculas; aumentan con su tamaño.
{{< /figtexto >}}

## 6. Sustancias covalentes y metales

**Sustancias moleculares** <span class="nw">(\(\ce{H2O}\),</span> <span class="nw">\(\ce{CO2}\),</span> <span class="nw">\(\ce{CH4}\)):</span> las moléculas se separan fácilmente, así que funden a temperaturas **bajas** y muchas son gases o líquidos. No conducen la electricidad.

**Redes covalentes:** millones de átomos unidos por enlaces covalentes. Son sólidos muy duros, con temperaturas de fusión altísimas e insolubles: diamante, cuarzo <span class="nw">(\(\ce{SiO2}\)).</span> El **grafito** es la excepción: sus capas se deslizan (es blando) y conduce la electricidad a lo largo de ellas.

{{< figura src="diamante.png|grafito.png" alt="Estructura del diamante: cada carbono unido a otros cuatro en una red tridimensional|Estructura del grafito: capas de anillos hexagonales de carbono apiladas" ancho="200|220" rotulos="**Diamante**<br>4 enlaces por átomo|**Grafito**<br>capas que se deslizan" >}}

{{< caja idea "Enlace metálico:" >}}
red de **cationes** del metal rodeada por un «mar» de **electrones deslocalizados**, que se mueven libremente y mantienen unida la red.
{{< /caja >}}

{{< figura src="mar-electrones.png|maleable.png" alt="Modelo del mar de electrones: cationes Cu+ ordenados y electrones libres entre ellos|Al aplicar una fuerza, las capas de cationes se desplazan pero los electrones las siguen uniendo: el metal se deforma sin romperse" ancho="250|340" >}}

Por eso los metales son **buenos conductores**, brillantes, **maleables y dúctiles** (se deforman sin romperse) y forman aleaciones.

## Resumen: tipos de sustancias

| Sustancia | Partículas | Propiedades |
| :--- | :--- | :--- |
| **Iónicas**<br><small><span class="nw">\(\ce{NaCl}\),</span> \(\ce{MgO}\)</small> | Iones | Sólidas, duras y frágiles; fusión alta; conducen fundidas o disueltas. |
| **Moleculares**<br><small><span class="nw">\(\ce{H2O}\),</span> \(\ce{CO2}\)</small> | Moléculas | Gases, líquidas o sólidas; fusión baja; no conducen. |
| **Redes covalentes**<br><small>diamante, \(\ce{SiO2}\)</small> | Átomos | Sólidas y muy duras; fusión muy alta; no conducen (salvo el grafito). |
| **Metales**<br><small><span class="nw">\(\ce{Cu}\),</span> \(\ce{Fe}\)</small> | Cationes y electrones | Sólidos (salvo el Hg); maleables; conducen muy bien. |
