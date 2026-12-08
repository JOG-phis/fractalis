---
title: "Tema 1: El átomo y el sistema periódico"
description: "Resumen del tema: partículas del átomo, modelos atómicos de Thomson a Schrödinger, configuración electrónica, electrones de valencia, tabla periódica, metales y no metales y propiedades periódicas."
summary: "Partículas del átomo, modelos atómicos, configuración electrónica, sistema periódico y propiedades periódicas."
date: 2026-12-02
weight: 10
tema: 1
materia: ["quimica"]
pdf: "apuntes-atomo-sistema-periodico.pdf"
tags: ["modelos atómicos", "configuración electrónica", "electrones de valencia", "tabla periódica", "propiedades periódicas"]
draft: false
showTableOfContents: true
showTaxonomies: true
---

{{< katex >}}

## 1. Las partículas del átomo

Dalton (1808) imaginó el átomo como una partícula indivisible. Hoy sabemos que está formado por tres partículas: Thomson descubrió el **electrón** (1897), Rutherford el **protón** (1918) y Chadwick el **neutrón** (1932).

| Partícula | Dónde está | Carga | Masa |
| :--- | :--- | :---: | :---: |
| **Protón** | núcleo | \({+1}\) | 1 u \({= 1{,}67 \cdot 10^{-27}}\) kg |
| **Neutrón** | núcleo | 0 | 1 u |
| **Electrón** | corteza | \(-1\) | \(\tfrac{1}{1836}\) u \({= 9{,}11 \cdot 10^{-31}}\) kg |

La carga del electrón es \(-1{,}6 \cdot 10^{-19}\) C. Protones y neutrones están formados, a su vez, por tres **quarks** cada uno.

{{< caja cuidado "¡Cuidado! Los iones." >}}
en un átomo neutro, n.º de electrones = <span class="nw">\(Z\).</span> En un ion, n.º de electrones = <span class="nw">\(Z - \text{carga}\):</span> \(\ce{Ca^2+}\) tiene \(20 - 2 = 18\) electrones y <span class="nw">\(\ce{F-}\),</span> <span class="nw">\(9 - (-1) = 10\).</span>
{{< /caja >}}

## 2. Los modelos atómicos

Cada modelo nuevo aparece cuando un experimento no se puede explicar con el anterior.

{{< figura src="lineatiempo.png" alt="Línea del tiempo de los modelos atómicos: Dalton 1808 (átomo indivisible), Thomson 1897 (descubre el electrón), Rutherford 1911 (núcleo atómico), Bohr 1913 (órbitas estacionarias), Schrödinger 1926 (orbitales) y Chadwick 1932 (descubre el neutrón)" pie="Las distancias de la línea del tiempo no están a escala." ancho="660" >}}

### El experimento de Rutherford

Rutherford, Geiger y Marsden lanzaron partículas alfa (positivas) contra una lámina de oro muy fina.

{{< figura src="rutherford-montaje.svg|rutherford-atomos.svg" alt="Montaje: una fuente de partículas alfa dispara contra una lámina de oro rodeada por una pantalla fluorescente; la mayoría pasan rectas, algunas se desvían y unas pocas rebotan|Átomos de oro vistos por dentro: casi todas las partículas pasan por el espacio vacío, una se desvía al pasar cerca de un núcleo y otra rebota al chocar con él" ancho="300|260" >}}

| Lo que se observó | Lo que significa |
| :--- | :--- |
| La mayoría atraviesan la lámina sin desviarse. | El átomo es, sobre todo, **espacio vacío**. |
| Algunas se desvían ligeramente. | Pasan cerca de una zona con **carga positiva**. |
| Unas pocas rebotan. | Chocan con un **núcleo** muy pequeño, denso y positivo. |

### El modelo de Bohr

Los electrones giran en **órbitas estacionarias** sin emitir energía. Cada órbita tiene una energía fija (la energía está **cuantizada**); en el hidrógeno, para la órbita <span class="nw">\(n = 1, 2, 3\ldots\):</span>

{{< formula >}}E_n = -\frac{13{,}6\ \text{eV}}{n^2}{{< /formula >}}

{{< figtexto lado="derecha" src="bohr-nitrogeno.png" alt="Modelo de Bohr del nitrógeno: núcleo con 7 protones y 7 neutrones, 2 electrones en la primera capa y 5 en la segunda" ancho="170" >}}
Los electrones se organizan en **capas**, que se llenan desde la más cercana al núcleo:

| Capa | \({n=1}\) | \({n=2}\) | \({n=3}\) | \({n=4}\) |
| :--- | :---: | :---: | :---: | :---: |
| **Máx. electrones** | 2 | 8 | 18 | 32 |

El nitrógeno <span class="nw">(\(Z = 7\))</span> tiene 2 electrones en la capa \(n = 1\) y 5 en la <span class="nw">\(n = 2\).</span>
{{< /figtexto >}}

Un electrón solo absorbe o emite energía cuando **salta de una órbita a otra**. Así explicó Bohr los espectros: cada salto emite luz de un color concreto.

{{< figura src="saltos.png" alt="Izquierda: el electrón absorbe luz y sube de la órbita n = 1 a la n = 3. Derecha: el electrón baja de la n = 3 a la n = 1 y emite luz" ancho="520" >}}

### El modelo actual

{{< figtexto lado="derecha" src="nube.png" alt="Nube electrónica: puntos alrededor del núcleo, más densos cerca de él, donde es más probable encontrar el electrón" ancho="190" >}}
{{< caja idea "Orbital atómico:" >}}
región del espacio donde es **más probable** encontrar un electrón (Schrödinger, 1926).
{{< /caja >}}

Cada nivel de energía se divide en **subniveles** <span class="nw">\(s\),</span> <span class="nw">\(p\),</span> \(d\) y <span class="nw">\(f\),</span> con 1, 3, 5 y 7 orbitales. En cada orbital caben 2 electrones: \(s\) admite 2, \(p\) 6, \(d\) 10 y \(f\) 14.
{{< /figtexto >}}

{{< caja cuidado "¡Cuidado! Órbita ≠ orbital." >}}
una **órbita** (Bohr) es una trayectoria circular definida; un **orbital** (modelo actual) es una región donde es probable encontrar el electrón.
{{< /caja >}}

| Modelo | ¿Cómo es el átomo? | ¿Por qué se supera? |
| :--- | :--- | :--- |
| **Dalton** (1808) | Partícula muy pequeña e indivisible. | El electrón demuestra que es divisible. |
| **Thomson** (1897) | Esfera positiva con los electrones incrustados (pastel de pasas). | No explica el experimento de Rutherford. |
| **Rutherford** (1911) | Núcleo pequeño y positivo; electrones girando alrededor; casi vacío. | No explica por qué los electrones no caen al núcleo. |
| **Bohr** (1913) | Electrones en órbitas estacionarias con energía cuantizada. | Solo explica bien el hidrógeno. |
| **Actual** (1926) | Electrones descritos por orbitales. | Es el modelo vigente. |

## 3. La configuración electrónica

{{< caja idea "Configuración electrónica:" >}}
cómo se reparten los electrones de un átomo en los orbitales. Cada electrón tiene además un **espín**, \(+\tfrac{1}{2}\) o \(-\tfrac{1}{2}\) (flecha ↑ o ↓).
{{< /caja >}}

{{< figtexto lado="derecha" src="moeller.svg" alt="Diagrama de Moeller: flechas diagonales que dan el orden de llenado de los orbitales" ancho="170" >}}
1. **Exclusión de Pauli:** como máximo 2 electrones por orbital, con espines opuestos.
2. **Mínima energía:** se llenan primero los orbitales de menor energía, en el orden del **diagrama de Moeller**: \(1s\ 2s\ 2p\ 3s\ 3p\) \(4s\ 3d\ 4p\ 5s\ 4d\) \(5p\ 6s\ 4f\ldots\)
3. **Regla de Hund:** en orbitales de igual energía, primero un electrón en cada uno, con el mismo espín.

*Ejemplo:* oxígeno <span class="nw">(\(Z = 8\)):</span> <span class="nw">\(1s^2\,2s^2\,2p^4\).</span> En cajas, el \(2p\) queda ↑↓ ↑ ↑.
{{< /figtexto >}}

{{< caja cuidado >}}
el orden de llenado no es el de los números: el \(4s\) se llena **antes** que el <span class="nw">\(3d\).</span>
{{< /caja >}}

{{< caja idea "Electrones de valencia:" >}}
los de la **última capa**. Deciden cómo se comporta el átomo en las reacciones y qué enlaces forma. El oxígeno tiene 6 <span class="nw">(\(2s^2\,2p^4\)).</span>
{{< /caja >}}

{{< caja nota "Regla del octeto." >}}
los átomos tienden a ganar, perder o compartir electrones hasta tener 8 en su capa de valencia <span class="nw">(\(ns^2\,np^6\)),</span> como los gases nobles; el helio, 2. Por eso el oxígeno tiende a formar <span class="nw">\(\ce{O^2-}\).</span>
{{< /caja >}}

| Estado | Qué ocurre | Ejemplo (carbono) |
| :--- | :--- | :--- |
| **Fundamental** | Mínima energía: sigue el diagrama de Moeller. | \(1s^2\,2s^2\,2p^2\) |
| **Excitado** | Algún electrón ha saltado a un orbital de más energía. | \(1s^2\,2s^2\,2p^1\,3s^1\) |
| **Prohibido** | Un orbital con más electrones de los permitidos. | \(1s^3\ldots\) (imposible) |

## 4. El sistema periódico

Mendeléiev (1869) ordenó los 63 elementos conocidos y dejó huecos para los que faltaban. Hoy los 118 elementos se ordenan por **número atómico** (Moseley, 1913).

- **Periodos** (filas, 1-7): sus elementos tienen el mismo número de capas.
- **Grupos** (columnas, 1-18): tienen los mismos electrones de valencia y propiedades químicas parecidas.

{{< figura src="bloques.svg" alt="Tabla periódica dividida en bloques: s (grupos 1 y 2), p (grupos 13 a 18), d (grupos 3 a 12) y f (lantánidos y actínidos), con el subnivel que se llena en cada casilla" pie="El último subnivel que se llena indica el bloque. El periodo coincide con la última capa." ancho="600" >}}

| Grupo | Familia | Capa de valencia |
| :--- | :--- | :--- |
| **1** | Alcalinos | \(ns^1\) |
| **2** | Alcalinotérreos | \(ns^2\) |
| **3-12** | Metales de transición | — |
| **13** | Térreos | \(ns^2\,np^1\) |
| **14** | Carbonoideos | \(ns^2\,np^2\) |
| **15** | Nitrogenoideos | \(ns^2\,np^3\) |
| **16** | Anfígenos o calcógenos | \(ns^2\,np^4\) |
| **17** | Halógenos | \(ns^2\,np^5\) |
| **18** | Gases nobles | \(ns^2\,np^6\) <span class="nw">(He: \(1s^2\))</span> |

## 5. Metales, no metales, semimetales y gases nobles

{{< figura src="tipos.svg" alt="Tabla periódica coloreada: metales a la izquierda y en el centro, no metales arriba a la derecha, semimetales en la frontera (B, Si, Ge, As, Sb, Te, Po, At) y gases nobles en el grupo 18" ancho="600" >}}

{{< columnas >}}
{{< caja nota "Metales" >}}
brillantes, buenos conductores del calor y la electricidad, sólidos (salvo el mercurio). **Ceden** electrones y forman **cationes**: \(\ce{Mg -> Mg^2+ + 2e-}\)
{{< /caja >}}
{{< caja nota "No metales" >}}
sin brillo, malos conductores y frágiles; sólidos, líquidos o gases. **Ganan** electrones y forman **aniones**: \(\ce{O + 2e- -> O^2-}\)
{{< /caja >}}
{{< /columnas >}}

Los **semimetales** tienen propiedades intermedias y son semiconductores. Los **gases nobles** tienen la capa de valencia completa y apenas reaccionan.

## 6. Propiedades periódicas

- **Radio atómico:** tamaño del átomo.
- **Energía de ionización (EI):** energía necesaria para arrancar el electrón más externo de un átomo gaseoso.
- **Afinidad electrónica (AE):** energía que se libera cuando un átomo gaseoso capta un electrón.
- **Electronegatividad (EN):** tendencia a atraer los electrones de un enlace.
- **Carácter metálico (CM):** facilidad para ceder electrones y formar cationes.

{{< figura src="propiedades.svg" alt="Tabla periódica con dos flechas: EI, AE y EN aumentan hacia arriba y a la derecha; el radio atómico y el carácter metálico aumentan hacia abajo y a la izquierda" pie="Cada flecha apunta hacia donde aumentan las propiedades que lleva." ancho="520" >}}

| | Al bajar en un grupo | Hacia la derecha en un periodo |
| :--- | :---: | :---: |
| **Radio atómico y carácter metálico** | aumentan | disminuyen |
| **EI, AE y electronegatividad** | disminuyen | aumentan |

{{< caja cuidado "¿Por qué?" >}}
al bajar en un grupo hay **más capas**: el átomo es mayor y los electrones de valencia, más lejanos, están menos atraídos. Hacia la derecha aumenta la **carga del núcleo**, que atrae más a los electrones y encoge el átomo.
{{< /caja >}}

## Para practicar

{{< columnas >}}
{{< simulacion titulo="Dispersión de Rutherford (PhET)" url="https://phet.colorado.edu/es/simulations/rutherford-scattering" >}}
Lanza partículas alfa contra átomos y compara el modelo de Thomson con el de Rutherford.
{{< /simulacion >}}
{{< simulacion titulo="Modelos del átomo de hidrógeno (PhET)" url="https://phet.colorado.edu/es/simulations/models-of-the-hydrogen-atom" >}}
Dispara luz contra un átomo de hidrógeno y observa cómo se comporta según cada modelo atómico.
{{< /simulacion >}}
{{< /columnas >}}
