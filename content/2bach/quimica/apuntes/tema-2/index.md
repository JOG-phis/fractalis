---
title: "Tema 2: El sistema periódico"
description: "Tema 2 de Química de 2º de Bachillerato: historia de la tabla periódica, bloques y grupos, carga nuclear efectiva, radio atómico e iónico, energía de ionización, afinidad electrónica, electronegatividad y cómo lo pregunta la PAU de Andalucía."
summary: "La tabla como mapa: carga nuclear efectiva, radios, energía de ionización, afinidad electrónica y electronegatividad, con cuestiones de la PAU."
date: 2026-12-01
weight: 20
tema: 2
materia: ["quimica"]
pdf: "apuntes-sistema-periodico.pdf"
paginas: 15
tags: ["tabla periódica", "propiedades periódicas", "radio atómico", "energía de ionización", "electronegatividad"]
draft: false
showTableOfContents: false
showTaxonomies: true
apertura:
  etiqueta: "Bloque A de la PAU"
  pregunta: "¿Cómo pudo Mendeléiev describir, quince años antes de que se descubriera, un elemento que nadie había visto?"
  texto: "Porque la tabla no es una lista: es un mapa. La posición de un elemento dice cómo es su capa de valencia, y de ella dependen su tamaño, lo fácil que pierde o gana electrones y con quién se enlaza."
  figura: "apertura.svg"
  figura_alt: "Tabla periódica esquemática de 7 periodos, con las casillas coloreadas por bloques: el bloque s (grupos 1 y 2 y el helio), el d (grupos 3 a 12), el p (grupos 13 a 18) y, separado debajo, el f."
  cita:
    texto: "Los elementos, ordenados según sus pesos atómicos, muestran una periodicidad evidente en sus propiedades."
    autor: "Dmitri Mendeléiev"
    obra: "primera conclusión de su artículo de 1869"
  pau:
    n: 33
    de: 42
    texto: "exámenes de Andalucía desde 2020 preguntan por un radio, una energía de ionización o una electronegatividad, casi siempre junto con las configuraciones del tema 1."
---

{{< katex >}}

## 2.1 Historia de la tabla periódica

A principios del siglo XIX se conocían unos cincuenta elementos, y cada año se descubrían más. Los químicos buscaron una forma de ordenarlos que agrupara a los que se parecen.

- **Döbereiner (1829)** encontró *tríadas* de elementos parecidos (cloro, bromo y yodo; calcio, estroncio y bario) en las que la masa atómica del central es la media de las otras dos.
- **Newlands (1864)** ordenó los elementos por su masa atómica y observó que las propiedades se repetían cada ocho, como las notas de una escala: la *ley de las octavas*. Solo funcionaba con los más ligeros.
- **Mendeléiev (1869)**, y a la vez Meyer, ordenó los 63 elementos conocidos por su masa atómica en una tabla de filas y columnas, de modo que los de propiedades parecidas quedaran en la misma columna.

{{< margen nota "Moseley, 1913" >}}Con los espectros de rayos X de los elementos demostró que lo que crece de uno al siguiente es la carga del núcleo, el número atómico <span class="nw">\(Z\),</span> y no la masa.{{< /margen >}}

La genialidad de Mendeléiev fue dejar **huecos** para elementos aún no descubiertos y predecir sus propiedades, y cambiar el orden de algunas parejas (teluro y yodo) cuando las propiedades no encajaban con la masa. Hoy se ordenan por número atómico, y con ese criterio esas inversiones desaparecen.

{{< ampliacion "El eka-silicio" >}}
En 1871, Mendeléiev predijo un elemento bajo el silicio, al que llamó eka-silicio: una masa atómica de unos 72 y una densidad de unos 5,5 g/cm³. En 1886, Winkler descubrió el germanio, con una masa de 72,6 y una densidad de 5,3 g/cm³. Aquel acierto, y los del galio y el escandio, convencieron a los químicos de que la tabla periódica reflejaba algo real.
{{< /ampliacion >}}

## 2.2 La tabla actual

{{< margen pau >}}Situar un elemento desde su configuración: P1 a), P4 a) y P6 b). Repásalo en el apartado 1.7.{{< /margen >}}

La tabla tiene 7 filas, los **periodos**, y 18 columnas, los **grupos**. Como se vio en el tema 1, su forma es la del orden de llenado: el periodo es el número cuántico principal más alto, y el grupo depende de los electrones de la capa de valencia. Los elementos de un grupo tienen la misma configuración de valencia y, por eso, propiedades químicas parecidas.

{{< figura src="apertura.svg" alt="Tabla periódica esquemática con las casillas coloreadas por bloques: s en violeta, d en naranja, p en verde y f en gris." ancho="400" pie="Bloques de la tabla periódica: el último electrón entra en un orbital s (violeta), p (verde), d (naranja) o f (gris)." >}}

| Grupo | Nombre | Capa de valencia |
| :--- | :--- | :--- |
| **1** | Alcalinos (y el H) | \(n\mathrm{s^1}\) |
| **2** | Alcalinotérreos | \(n\mathrm{s^2}\) |
| **3 a 12** | Metales de transición | \(n\mathrm{s^2}\,(n-1)\mathrm{d}^{1\text{ a }10}\) |
| **13** | Térreos (boroideos) | \(n\mathrm{s^2}\,n\mathrm{p^1}\) |
| **14** | Carbonoideos | \(n\mathrm{s^2}\,n\mathrm{p^2}\) |
| **15** | Nitrogenoideos | \(n\mathrm{s^2}\,n\mathrm{p^3}\) |
| **16** | Anfígenos (calcógenos) | \(n\mathrm{s^2}\,n\mathrm{p^4}\) |
| **17** | Halógenos | \(n\mathrm{s^2}\,n\mathrm{p^5}\) |
| **18** | Gases nobles | \(n\mathrm{s^2}\,n\mathrm{p^6}\) (He: <span class="nw">\(\mathrm{1s^2}\))</span> |

{{< margen >}}Los lantánidos y los actínidos (bloque f) se llaman elementos de transición interna.{{< /margen >}}

Según sus propiedades, los elementos se clasifican en **metales** (a la izquierda y en el centro: brillan, conducen el calor y la electricidad y tienden a perder electrones), **no metales** (arriba a la derecha: tienden a ganar electrones) y **semimetales**, en la frontera entre ambos (B, Si, Ge, As, Sb, Te), con propiedades intermedias.

## 2.3 La carga nuclear efectiva

Todas las propiedades periódicas se explican con dos ideas: **lo lejos que está el electrón de valencia del núcleo** y **con qué fuerza lo atrae el núcleo**.

### Apantallamiento

{{< margen nota "Una estimación sencilla" >}}Si los electrones internos apantallan por completo y los de la misma capa nada: <span class="nw">\(Z_{\text{ef}} \approx Z - (\text{electrones internos})\).</span> Na: <span class="nw">\(11 - 10 = 1\);</span> Cl: <span class="nw">\(17 - 10 = 7\).</span>{{< /margen >}}

Un electrón de la capa de valencia no siente toda la carga del núcleo, <span class="nw">\(Z\):</span> los electrones de las capas internas se interponen y la *apantallan*. La carga que realmente lo atrae es la **carga nuclear efectiva**:

{{< formula >}}Z_{\text{ef}} = Z - S{{< /formula >}}

donde \(S\) es la constante de apantallamiento, que depende sobre todo de cuántos electrones internos hay.

### Cómo varía

{{< margen pau >}}La carga nuclear efectiva se pregunta directamente en P14 a), y es la justificación de casi todas las demás.{{< /margen >}}

- **En un periodo**, de izquierda a derecha, \(Z\) aumenta en una unidad de cada elemento al siguiente, pero el electrón nuevo entra en la misma capa, que apantalla poco. La **carga nuclear efectiva aumenta**, mientras que \(n\) no cambia.
- **En un grupo**, hacia abajo, cada elemento tiene una capa más: el electrón de valencia está en un nivel \(n\) mayor, **más lejos del núcleo**, y los electrones internos apantallan casi todo el aumento de <span class="nw">\(Z\).</span> La carga nuclear efectiva cambia poco.

{{< clave "Las dos claves" >}}
En un **periodo** manda la carga nuclear efectiva, que aumenta hacia la derecha. En un **grupo** manda la distancia, que aumenta hacia abajo porque crece <span class="nw">\(n\).</span> Con estas dos ideas se justifican el radio, la energía de ionización, la afinidad electrónica y la electronegatividad.
{{< /clave >}}

## 2.4 El radio atómico y el radio iónico

### El radio atómico

{{< margen pau >}}Comparar radios: P1 c), P3 a), P4 d), P6 c), P9 b), P17 c), P19 c) y P20 a).{{< /margen >}}

Como los orbitales no tienen un borde definido, el **radio atómico** se define como la mitad de la distancia entre los núcleos de dos átomos iguales unidos. Se mide en picómetros (1 pm = \(10^{-12}\) m).

- **Aumenta al bajar en un grupo**: cada periodo añade una capa, con un \(n\) mayor, y el electrón de valencia está más lejos del núcleo.
- **Disminuye al avanzar en un periodo**: los electrones entran en la misma capa, pero la carga nuclear efectiva aumenta y los atrae con más fuerza hacia el núcleo.

{{< figura src="radios.svg" alt="Círculos proporcionales a los radios atómicos, en picómetros, de los periodos 2, 3 y 4 y los grupos 1, 2 y 13 a 17: de Li 152 a F 72, de Na 186 a Cl 99 y de K 227 a Br 114." ancho="440" pie="Radios atómicos en pm. El radio crece al bajar en un grupo y disminuye al avanzar en un periodo; el más grande de la figura es el potasio y el más pequeño, el flúor." >}}

### El radio iónico

{{< margen error >}}Decir que un catión es más pequeño «porque tiene menos electrones», sin más. Hay que añadir el porqué: pierde la capa más externa y los electrones que quedan están más atraídos.{{< /margen >}}

- Un **catión** es más pequeño que su átomo: al perder los electrones de valencia suele perder la capa más externa, y los electrones que quedan, menos numerosos, son atraídos con más fuerza por la misma carga nuclear. \(\ce{Na}\) (186 pm) > \(\ce{Na+}\) (102 pm).
- Un **anión** es más grande que su átomo: al ganar electrones aumentan las repulsiones entre ellos con la misma carga nuclear, y la nube electrónica se expande. \(\ce{Cl}\) (99 pm) < \(\ce{Cl-}\) (181 pm).

**Especies isoelectrónicas.** Si varias especies tienen el mismo número de electrones, la de mayor \(Z\) es la más pequeña: con los mismos electrones, más protones los atraen con más fuerza.

{{< figura src="isoelectronica.svg" alt="Cinco círculos de tamaño decreciente: O2− (Z = 8, 140 pm), F− (9, 133 pm), Na+ (11, 102 pm), Mg2+ (12, 72 pm) y Al3+ (13, 54 pm)." ancho="390" pie="Una serie isoelectrónica: las cinco especies tienen 10 electrones \((\mathrm{1s^2\,2s^2\,2p^6})\). El radio disminuye al aumentar \(Z\)." >}}

{{< margen >}}Las cinco especies tienen la configuración del argón, <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^6}\).</span>{{< /margen >}}

{{< resuelto "2.1" "Ordenar radios" >}}
Ordena de menor a mayor radio: <span class="nw">\(\ce{K+}\),</span> <span class="nw">\(\ce{Cl-}\),</span> <span class="nw">\(\ce{S^{2-}}\),</span> \(\ce{Ca^{2+}}\) y <span class="nw">\(\ce{Ar}\).</span> Números atómicos: S = 16; Cl = 17; Ar = 18; K = 19; Ca = 20.
<!-- resolucion -->
Las cinco tienen 18 electrones: es una serie isoelectrónica. Con los mismos electrones, cuanto mayor es <span class="nw">\(Z\),</span> más atrae el núcleo y menor es el radio:

\[
\ce{Ca^{2+}} < \ce{K+} < \ce{Ar} < \ce{Cl-} < \ce{S^{2-}}
\]

con \(Z\) = 20, 19, 18, 17 y 16.
{{< /resuelto >}}

## 2.5 La energía de ionización

La **primera energía de ionización** es la energía mínima necesaria para arrancar el electrón más débilmente unido de un átomo en estado gaseoso y en su estado fundamental:

\[
\ce{X(g) -> X^+(g) + e^-} \qquad \Delta E = EI_1 > 0
\]

{{< margen >}}Siempre es positiva: hay que aportar energía para separar el electrón del núcleo que lo atrae.{{< /margen >}}

Se expresa en kJ/mol (para un mol de átomos) o en eV por átomo. Cuanto menor es, más fácil es formar el catión.

### Cómo varía

{{< margen pau >}}Comparar energías de ionización es lo más preguntado del tema: P2, P6 d), P7 c), P9 a), P10 b), P11 b), P13 a), P14 c), P15 a), P17 a), P18 y P19 a).{{< /margen >}}

- **Disminuye al bajar en un grupo**: el electrón está en un nivel más alto, más lejos del núcleo, y se arranca con menos energía.
- **Aumenta al avanzar en un periodo**: la carga nuclear efectiva aumenta y el electrón está más atraído. Los gases nobles tienen las energías de ionización más altas de su periodo, y los alcalinos, las más bajas.

{{< figura src="ei.svg" alt="Gráfica de la primera energía de ionización, en kJ/mol, frente al número atómico, de Z = 1 a 20: picos en He (2372), Ne (2081) y Ar (1521) y mínimos en Li (520), Na (496) y K (419)." ancho="440" pie="Primera energía de ionización de los 20 primeros elementos. Los máximos son los gases nobles y los mínimos, los alcalinos." >}}

{{< ampliacion "Dos pequeñas excepciones" >}}
En el segundo periodo, el boro (801 kJ/mol) tiene menor energía de ionización que el berilio (899) y el oxígeno (1314), menor que el nitrógeno (1402). El electrón del boro es el primero que entra en un orbital 2p, de más energía que el 2s. En el oxígeno, el electrón que se arranca es el primero que comparte orbital 2p con otro, y la repulsión entre los dos lo hace más fácil de arrancar. En el tercer periodo se repite lo mismo con el aluminio y el azufre.
{{< /ampliacion >}}

### Energías de ionización sucesivas

{{< margen error >}}Pensar que la segunda energía de ionización puede ser menor que la primera. Siempre es mayor: el segundo electrón se arranca de un ion positivo, que lo atrae más.{{< /margen >}}

Después del primer electrón se puede arrancar un segundo, un tercero… Cada uno cuesta más, porque se arranca de un ion cada vez más positivo. Pero el salto es enorme cuando se rompe una capa completa:

| Elemento | Configuración | \(EI_1\) | \(EI_2\) | \(EI_3\) |
| :--- | :--- | ---: | ---: | ---: |
| **Sodio** | \(\mathrm{[Ne]\,3s^1}\) | 496 | **4562** | 6910 |
| **Magnesio** | \(\mathrm{[Ne]\,3s^2}\) | 738 | 1451 | **7733** |

{{< margen >}}Valores en kJ/mol.{{< /margen >}}

El sodio pierde con facilidad su único electrón 3s y queda con la configuración del neón; el segundo hay que sacarlo de una capa completa, mucho más cerca del núcleo. Por eso el ion estable es \(\ce{Na+}\) y no <span class="nw">\(\ce{Na^{2+}}\).</span> En el magnesio, el salto llega al tercer electrón: su ion es <span class="nw">\(\ce{Mg^{2+}}\).</span> Las energías de ionización sucesivas dicen cuántos electrones de valencia tiene un elemento.

{{< margen nota "Ejemplo 2.2" >}}Si las primeras energías de ionización del Ne, el Na y el Mg son, sin orden, 496, 738 y 2081 kJ/mol: 2081 es del neón (capa completa, electrón en <span class="nw">\(n = 2\));</span> 738, del magnesio, y 496, del sodio (mismo periodo, menor <span class="nw">\(Z_{\text{ef}}\)).</span>{{< /margen >}}

## 2.6 La afinidad electrónica

La **afinidad electrónica** es la energía que se intercambia cuando un átomo en estado gaseoso y en su estado fundamental capta un electrón:

\[
\ce{X(g) + e^- -> X^-(g)} \qquad \Delta E = AE
\]

{{< margen error >}}Liarse con el signo. Decir que un elemento tiene «mayor afinidad electrónica» significa que desprende más energía al captar el electrón, aunque ese valor sea más negativo.{{< /margen >}}

Para la mayoría de los elementos se *desprende* energía y la afinidad es negativa: el anión es más estable que el átomo. Cuanta más energía se desprende, mayor es la tendencia a formar el anión. Los halógenos son los que más energía desprenden (cloro, −349 kJ/mol; flúor, −328), porque con un electrón más completan su octeto.

**Cómo varía.** En general, la afinidad electrónica (la energía desprendida) **aumenta al avanzar en un periodo**, porque aumenta la carga nuclear efectiva, y **disminuye al bajar en un grupo**, porque el electrón entra más lejos del núcleo. Hay muchas irregularidades: los gases nobles y los alcalinotérreos, con subniveles llenos, no tienen tendencia a captar electrones.

{{< margen >}}El flúor desprende algo menos energía que el cloro: es tan pequeño que el electrón que llega sufre una repulsión grande con los que ya hay.{{< /margen >}}
{{< margen pau >}}Afinidad electrónica: P13 b) y P17 b).{{< /margen >}}

La afinidad electrónica y la energía de ionización van en el mismo sentido: los elementos que retienen con fuerza sus electrones (arriba a la derecha) son también los que más tienden a captar otros.

## 2.7 La electronegatividad y el carácter metálico

### La electronegatividad

{{< margen pau >}}Electronegatividad: P4 c), P10 a) y P20 b).{{< /margen >}}

La **electronegatividad** es la tendencia de un átomo a atraer hacia sí los electrones del enlace cuando está unido a otro. A diferencia de la energía de ionización y de la afinidad, no es una energía que se mida directamente: se expresa en escalas relativas. La más usada es la de **Pauling**, que va de 0,7 (cesio, francio) a 4,0 (flúor).

- **Aumenta al avanzar en un periodo** y **disminuye al bajar en un grupo**, por las mismas razones que la energía de ionización.
- El **flúor** es el elemento más electronegativo (3,98), seguido del oxígeno (3,44) y el cloro (3,16). Los más electropositivos son los alcalinos de abajo: el cesio, 0,79.

{{< margen nota "En el tema 3" >}}Si dos elementos tienen electronegatividades muy distintas (un metal y un no metal), forman un enlace iónico; si son parecidas y altas (dos no metales), covalente.{{< /margen >}}

La electronegatividad decide el tipo de enlace y su polaridad, y es la que fija el orden de escritura en las fórmulas.

### El carácter metálico

El **carácter metálico** es la tendencia a perder electrones y formar cationes. Es el contrario de la electronegatividad: aumenta al bajar en un grupo y hacia la izquierda en un periodo. Por eso los metales más reactivos son los alcalinos de abajo (cesio, francio) y los no metales más reactivos, los halógenos de arriba (flúor, cloro).

{{< clave "Resumen de las variaciones" >}}
| | En un periodo (→) | En un grupo (↓) |
| :--- | :---: | :---: |
| **Radio atómico** | disminuye | aumenta |
| **Energía de ionización** | aumenta | disminuye |
| **Afinidad electrónica\*** | aumenta | disminuye |
| **Electronegatividad** | aumenta | disminuye |
| **Carácter metálico** | disminuye | aumenta |

\* Entendida como la energía que se desprende al captar el electrón.
{{< /clave >}}

## 2.8 Cómo justificar una propiedad periódica

{{< margen nota "Orientaciones de la PAU" >}}«No se considerará como justificación las flechas que indican el orden de variación de dichas propiedades». Decir «el radio aumenta hacia abajo» no basta: hay que decir por qué.{{< /margen >}}

Las cuestiones de este tema piden siempre «justifique» o «razone». La tabla de variaciones sirve para saber la respuesta, pero no para justificarla. Una justificación completa tiene tres pasos:

1. **Configuración y posición.** Escribe la configuración de cada elemento y di su periodo y su grupo.
2. **La causa.** Si están en el mismo periodo, compara la carga nuclear efectiva; si están en el mismo grupo, compara el nivel \(n\) del electrón de valencia (la distancia al núcleo). Si son iones isoelectrónicos, compara <span class="nw">\(Z\).</span>
3. **La consecuencia.** Relaciona la causa con la propiedad y concluye: «por tanto, el sodio tiene mayor radio».

{{< margen error >}}Comparar dos elementos que no están ni en el mismo periodo ni en el mismo grupo sin pensar. Si uno está arriba a la derecha y el otro abajo a la izquierda, las dos tendencias van en el mismo sentido; si no, compáralos a través de un tercero o con datos.{{< /margen >}}
{{< margen >}}Fíjate en que no aparecen flechas ni «porque está más a la izquierda»: la causa es siempre la carga nuclear efectiva o la distancia.{{< /margen >}}

{{< resuelto "2.3" "Una cuestión completa" >}}
Sean los elementos de número atómico 11 y 17. *a)* Justifique cuál tiene mayor radio atómico. *b)* Razone cuál tiene mayor energía de ionización. *c)* ¿Cuál será su ion más estable?
<!-- resolucion -->
Na <span class="nw">\((Z = 11)\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^1}\),</span> periodo 3, grupo 1. Cl <span class="nw">\((Z = 17)\):</span> <span class="nw">\(\mathrm{[Ne]\,3s^2\,3p^5}\),</span> periodo 3, grupo 17. Están en el mismo periodo: sus electrones de valencia están en el mismo nivel, <span class="nw">\(n = 3\),</span> pero el cloro tiene seis protones más y los electrones que se añaden en la misma capa apantallan poco, así que su carga nuclear efectiva es mucho mayor.

*a)* En el cloro, los electrones de valencia están más atraídos hacia el núcleo: el sodio tiene mayor radio.

*b)* Por la misma razón, arrancar un electrón del cloro cuesta más: el cloro tiene mayor energía de ionización.

*c)* El sodio pierde su electrón 3s y queda como el neón: <span class="nw">\(\ce{Na+}\).</span> El cloro gana un electrón y queda como el argón: <span class="nw">\(\ce{Cl-}\).</span>
{{< /resuelto >}}

## Así lo pregunta la PAU {.pau}

Cinco de las 21 cuestiones de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Algunas mezclan este tema con el anterior: repasa el apartado 1.7. Los enunciados están copiados del examen. Inténtalas antes de abrir la solución.

{{< pau n="2" ref="Julio 2026 · Titular" apartado="Pregunta 1B" >}}
Conteste a las siguientes cuestiones: *a)* Razone qué especie tiene un radio mayor: \(\ce{Cl-}\) o <span class="nw">\(\ce{K+}\).</span> *b)* Razone qué elemento del periodo 3 tiene menor energía de ionización. *c)* ¿Por qué la primera energía de ionización del Be es mayor que la del Ca? *d)* ¿Por qué el litio no tiene 4ª energía de ionización?
<!-- solucion -->
*a)* El <span class="nw">\(\ce{Cl-}\):</span> los dos tienen 18 electrones, y el <span class="nw">\(\ce{K+}\),</span> con 19 protones frente a 17, los atrae con más fuerza. *b)* El sodio: es el de menor carga nuclear efectiva del periodo. *c)* El electrón del Be está en <span class="nw">\(n = 2\),</span> más cerca del núcleo que el del Ca <span class="nw">\((n = 4)\).</span> *d)* Porque solo tiene 3 electrones.
{{< /pau >}}

{{< pau n="7" ref="Julio 2025 · Suplente 2" apartado="Pregunta 1B" >}}
Considerando las especies <span class="nw">\(\ce{N^{3-}}\),</span> \(\ce{Mg^{2+}}\) y Ar, explique si las siguientes afirmaciones son verdaderas o falsas: *a)* Las tres especies son isoelectrónicas. *b)* Las tres especies tienen el mismo número de electrones desapareados. *c)* El Ar tiene mayor energía de ionización que el <span class="nw">\(\ce{Mg^{2+}}\).</span> *d)* El radio iónico de \(\ce{N^{3-}}\) es mayor que el de <span class="nw">\(\ce{Mg^{2+}}\).</span>
<!-- solucion -->
*a)* Falso: \(\ce{N^{3-}}\) y \(\ce{Mg^{2+}}\) tienen 10 electrones y el Ar, 18. *b)* Verdadero: ninguno, las tres tienen capas completas. *c)* Falso: arrancar un electrón del \(\ce{Mg^{2+}}\) (capa completa de \(n = 2\) y carga +2) cuesta mucho más. *d)* Verdadero: son isoelectrónicos y el nitrógeno tiene menor <span class="nw">\(Z\).</span>
{{< /pau >}}

{{< pau n="9" ref="Junio 2024 · Reserva" apartado="Pregunta B2" >}}
Razone si las siguientes afirmaciones son verdaderas o falsas: *a)* La primera energía de ionización del Zn es mayor que la del Br. *b)* El radio atómico del Ni es menor que el del Ca. *c)* Es más difícil arrancar un electrón del ion \(\ce{Na+}\) que del átomo de Ne.
<!-- solucion -->
*a)* Falso: están en el mismo periodo y el Br tiene mayor carga nuclear efectiva. *b)* Verdadero: mismo periodo, el Ni tiene mayor <span class="nw">\(Z_{\text{ef}}\).</span> *c)* Verdadero: son isoelectrónicos, y el \(\ce{Na+}\) tiene mayor \(Z\) y además carga positiva.
{{< /pau >}}

{{< pau n="19" ref="2020 · Reserva 2" apartado="Pregunta B4" >}}
Dados los elementos A, B, y C de números atómicos 10, 11 y 12, respectivamente: *a)* Asigne razonadamente los valores siguientes, correspondientes a la primera energía de ionización, a cada uno de los tres elementos del enunciado: 496 kJ/mol, 738 kJ/mol, 2070 kJ/mol. *b)* Indique justificadamente el ion más probable que forman los elementos B y C. *c)* Justifique cuál de los tres elementos tendrá mayor radio.
<!-- solucion -->
*a)* A (neón, capa completa y electrón en <span class="nw">\(n = 2\)):</span> 2070; B (sodio): 496; C (magnesio, mayor \(Z_{\text{ef}}\) que el sodio en el mismo periodo): 738. *b)* \(\ce{Na+}\) y <span class="nw">\(\ce{Mg^{2+}}\):</span> quedan con la configuración del neón. *c)* El sodio: está en el periodo 3, con el electrón en <span class="nw">\(n = 3\),</span> y tiene menor \(Z_{\text{ef}}\) que el magnesio.
{{< /pau >}}

{{< pau n="20" ref="Junio 2023 · Reserva" apartado="Pregunta B5" >}}
Sean dos elementos A y B cuyos números atómicos son 12 y 17, respectivamente. Responda razonadamente a las siguientes cuestiones: *a)* ¿Cuál de ellos tiene un radio menor? *b)* ¿Qué elemento es más electronegativo? *c)* ¿Qué tipo de enlace tiene el compuesto que pueden formar si se combinan entre ellos? Indique la fórmula del compuesto más probable.
<!-- solucion -->
A es el magnesio \((\mathrm{[Ne]\,3s^2})\) y B el cloro <span class="nw">\((\mathrm{[Ne]\,3s^2\,3p^5})\),</span> los dos del periodo 3. *a)* El cloro: mayor carga nuclear efectiva. *b)* El cloro, por la misma razón. *c)* Iónico, entre un metal y un no metal de electronegatividades muy distintas: <span class="nw">\(\ce{MgCl2}\).</span>
{{< /pau >}}

Las 21 cuestiones de la PAU, 14 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**La tabla**

Periodo = \(n\) mayor · grupo = electrones de valencia

Bloques s (1-2), d (3-12), p (13-18), f (transición interna)

**Carga nuclear efectiva**

\(Z_{\text{ef}} = Z - S\)

En un periodo, aumenta hacia la derecha; en un grupo, apenas cambia, pero aumenta <span class="nw">\(n\).</span>

**Radios**

Catión < átomo < anión. Isoelectrónicos: menor radio cuanto mayor <span class="nw">\(Z\).</span>

**Energía de ionización**

<span class="nw">\(\ce{X(g) -> X^+(g) + e^-}\),</span> siempre positiva. Las sucesivas crecen; salto enorme al romper una capa completa.
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Las dos claves</p><p>En un periodo manda la carga nuclear efectiva. En un grupo manda la distancia <span class="nw">\((n)\).</span></p></div>

**Afinidad electrónica**

<span class="nw">\(\ce{X(g) + e^- -> X^-(g)}\).</span> Mayor afinidad = más energía desprendida. Los halógenos, los que más.

**Electronegatividad**

Pauling: F (4,0) el más electronegativo; Cs y Fr, los menos. Aumenta hacia arriba y a la derecha. El carácter metálico, al revés.

**Ideas que suelen preguntar**

- Las flechas no son una justificación: hay que dar la causa.
- <span class="nw">\(EI_2 > EI_1\),</span> siempre.
- Los halógenos ganan un solo electrón; los alcalinotérreos forman <span class="nw">\(\mathrm{M^{2+}}\).</span>
- Un catión pierde la capa externa: es más pequeño que su átomo.
{{< /resumen >}}
