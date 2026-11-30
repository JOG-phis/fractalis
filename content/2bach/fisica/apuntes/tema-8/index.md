---
title: "Tema 8: Física nuclear y de partículas"
description: "Tema 8 de Física de 2º de Bachillerato: el núcleo atómico, defecto de masa y energía de enlace, curva de estabilidad, radiactividad y leyes de desplazamiento, ley de desintegración, datación, fisión y fusión, interacciones fundamentales y cómo lo pregunta la PAU de Andalucía."
summary: "Energía de enlace, radiactividad, ley de desintegración, fisión y fusión e interacciones fundamentales, con ejercicios de la PAU."
date: 2026-11-30
weight: 80
tema: 8
materia: ["fisica"]
pdf: "apuntes-nuclear.pdf"
paginas: 14
tags: ["física nuclear", "radiactividad", "energía de enlace", "ley de desintegración", "fisión", "fusión"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque D de la PAU"
  pregunta: "¿Por qué un kilo de uranio-235 da tanta energía como miles de toneladas de carbón?"
  texto: "El núcleo es cien mil veces más pequeño que el átomo, pero en él está casi toda su masa y una energía millones de veces mayor que la de las reacciones químicas. La radiactividad, las centrales nucleares, la medicina nuclear y las estrellas dependen de él."
  figura: "apertura.svg"
  figura_alt: "Un neutrón choca con un núcleo de uranio-235, que se rompe en dos núcleos más pequeños, libera energía y tres neutrones. Cada uno de esos neutrones rompe otro núcleo, que a su vez libera energía y más neutrones."
  figura_pie: "Fisión en cadena: cada núcleo de uranio que se rompe libera energía y neutrones que rompen otros núcleos."
  cita:
    texto: "Quien espere obtener una fuente de energía de la transformación de los átomos está diciendo tonterías."
    autor: "Ernest Rutherford"
    obra: "1933, cinco años antes de que se descubriera la fisión"
  pau:
    n: 71
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020. La ley de desintegración y el ajuste de reacciones nucleares son los más repetidos."
---

{{< katex >}}

## 8.1 El núcleo atómico

{{< margen >}}Becquerel descubrió la radiactividad por casualidad: unas sales de uranio guardadas en un cajón velaron una placa fotográfica sin necesidad de luz.{{< /margen >}}

En 1896 Becquerel descubrió que el uranio emite una radiación invisible y penetrante. Marie y Pierre Curie encontraron otros elementos que también la emitían, el polonio y el radio, y llamaron *radiactividad* al fenómeno. En 1911 Rutherford demostró que el átomo tiene un núcleo diminuto y muy denso, y en 1932 Chadwick descubrió el neutrón, la pieza que faltaba para entender su composición.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 1896, Becquerel, el uranio emite radiación; 1898, Marie y Pierre Curie descubren el polonio y el radio; 1911, Rutherford, el átomo tiene un núcleo; 1932, Chadwick descubre el neutrón; 1938, Hahn y Meitner, fisión del uranio; 1942, Fermi, primer reactor nuclear; 2012, CERN, bosón de Higgs." pie="De la radiactividad natural al bosón de Higgs." >}}

### Composición del núcleo

{{< margen nota "Nucleido" >}}<span class="nw">\({}^{A}_{Z}\mathrm{X}\):</span> \(Z\) es el número atómico (protones) y \(A\) el número másico (protones + neutrones). El número de neutrones es <span class="nw">\(N = A - Z\).</span>{{< /margen >}}

El núcleo está formado por **protones** (carga <span class="nw">\(+e\))</span> y **neutrones** (sin carga), que se llaman en conjunto *nucleones*. Cada especie nuclear, caracterizada por \(Z\) y <span class="nw">\(A\),</span> es un **nucleido**.

- **Isótopos:** nucleidos con el mismo \(Z\) y distinto <span class="nw">\(A\).</span> Son el mismo elemento químico: \({}^{12}_{6}\mathrm{C}\) y <span class="nw">\({}^{14}_{6}\mathrm{C}\),</span> o \({}^{235}_{92}\mathrm{U}\) y <span class="nw">\({}^{238}_{92}\mathrm{U}\).</span>
- La unidad de masa atómica es <span class="nw">\(1\ \mathrm{u} = 1{,}66\cdot 10^{-27}\ \mathrm{kg}\);</span> las masas del protón y del neutrón son casi 1 u.

### El mundo nuclear frente al atómico

{{< margen error >}}Atribuir la cohesión del núcleo a la interacción nuclear débil. La responsable es la interacción nuclear *fuerte*.{{< /margen >}}

Dentro del núcleo, los protones se repelen por la interacción electromagnética. Los mantiene unidos la **interacción nuclear fuerte**: muy intensa, atractiva entre nucleones y de muy corto alcance, solo unos \(10^{-15}\) m.

|  | Átomo | Núcleo |
| :--- | :--- | :--- |
| **Tamaño** | \(\sim 10^{-10}\) m | \(\sim 10^{-14}\)–\(10^{-15}\) m |
| **Interacción dominante** | Electromagnética | Nuclear fuerte |
| **Energías típicas** | eV (reacciones químicas) | MeV (reacciones nucleares) |

## 8.2 Energía de enlace y estabilidad nuclear

### Defecto de masa y energía de enlace

{{< margen >}}1 MeV = <span class="nw">\(1{,}6\cdot 10^{-13}\)</span> J. Con <span class="nw">\(1\ \mathrm{u} = 1{,}66\cdot 10^{-27}\ \mathrm{kg}\),</span> 1 u equivale a unos 934 MeV.{{< /margen >}}

La masa de un núcleo es siempre **menor** que la suma de las masas de sus nucleones por separado. La diferencia es el **defecto de masa**:

{{< margen error >}}Olvidar pasar el defecto de masa de u a kg antes de multiplicar por <span class="nw">\(c^2\).</span>{{< /margen >}}
{{< margen pau >}}Defecto de masa y energía de enlace: P5, P9, P11, P13 y P15.{{< /margen >}}

{{< formula >}}\begin{gathered}
\Delta m = Z\,m_p + (A - Z)\,m_n - M_{\text{núcleo}}\\
E_e = \Delta m\,c^2
\end{gathered}{{< /formula >}}

Según la equivalencia masa-energía de Einstein, esa masa «perdida» corresponde a la **energía de enlace** <span class="nw">\(E_e\):</span> la energía que se libera al formarse el núcleo a partir de sus nucleones o, lo que es lo mismo, la que hay que aportar para separarlos.

### La curva de estabilidad

Lo que indica la estabilidad de un núcleo es la **energía de enlace por nucleón**, <span class="nw">\(E_e/A\):</span> cuanto mayor es, más estable es el núcleo.

- Crece rápidamente para los núcleos ligeros, con un pico destacado en el <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span>
- Alcanza su máximo, unos 8,8 MeV por nucleón, cerca del <span class="nw">\({}^{56}_{26}\mathrm{Fe}\):</span> los núcleos más estables.
- Disminuye lentamente para los núcleos pesados, porque la repulsión eléctrica entre tantos protones gana peso.

{{< margen pau >}}Curva de estabilidad, fisión y fusión: P6, P8 y P9.{{< /margen >}}

{{< clave >}}
Los núcleos tienden a acercarse al hierro. Los **ligeros** liberan energía al unirse (**fusión**); los **pesados**, al romperse (**fisión**).
{{< /clave >}}

{{< figura src="curva.svg" clase="ancha" alt="Energía de enlace por nucleón frente al número másico: sube muy deprisa en los núcleos ligeros, con un pico en el helio-4, alcanza su máximo cerca del hierro-56, con unos 8,8 MeV, y baja lentamente hasta el uranio-235. Una flecha indica que los núcleos ligeros ganan estabilidad al fusionarse y otra, que los pesados la ganan al fisionarse." pie="Energía de enlace por nucleón frente al número másico. El máximo está cerca del hierro." >}}

{{< resuelto "8.1" "Energía de enlace del helio" >}}
Calcula el defecto de masa, la energía de enlace y la energía de enlace por nucleón del <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span> Datos: <span class="nw">\(m({}^{4}_{2}\mathrm{He}) = 4{,}002603\)</span> u; <span class="nw">\(m_p = 1{,}007276\)</span> u; <span class="nw">\(m_n = 1{,}008665\)</span> u.
<!-- resolucion -->
\[
\begin{aligned}
\Delta m &= 2\cdot 1{,}007276 + 2\cdot 1{,}008665 - 4{,}002603\\
&= 0{,}029279\ \mathrm{u} = 4{,}860\cdot 10^{-29}\ \mathrm{kg}\\
E_e &= \Delta m\,c^2 = 4{,}37\cdot 10^{-12}\ \mathrm{J} = 27{,}3\ \mathrm{MeV}\\
\frac{E_e}{A} &= 6{,}83\ \text{MeV/nucleón}
\end{aligned}
\]
{{< /resuelto >}}

## 8.3 Radiactividad

{{< margen >}}La radiactividad es un proceso nuclear: no depende de la temperatura, de la presión ni de si el átomo forma parte de un compuesto.{{< /margen >}}

Los núcleos inestables se transforman espontáneamente en otros, emitiendo radiación. Es la **radiactividad**. Hay tres tipos principales de emisión.

### Emisiones y leyes de desplazamiento

{{< margen error >}}Cambiar los valores de la emisión alfa: el núcleo pierde *cuatro* unidades de número másico y *dos* de número atómico.{{< /margen >}}
{{< margen pau >}}Emisiones y leyes de desplazamiento: P3.{{< /margen >}}

En toda desintegración se conservan el número másico y la carga (la suma de los números atómicos). De ahí salen las **leyes de desplazamiento** de Soddy y Fajans:

- **Alfa** <span class="nw">(\(\alpha\)):</span> el núcleo emite un núcleo de helio, <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span> \(A\) disminuye en 4 y \(Z\) en 2.
  \[{}^{A}_{Z}\mathrm{X} \longrightarrow {}^{A-4}_{Z-2}\mathrm{Y} + {}^{4}_{2}\mathrm{He}\]
- **Beta menos** <span class="nw">(\(\beta^-\)):</span> un neutrón se transforma en un protón, emitiendo un electrón y un antineutrino. \(A\) no cambia y \(Z\) aumenta en 1.
  \[{}^{A}_{Z}\mathrm{X} \longrightarrow {}^{A}_{Z+1}\mathrm{Y} + {}^{\phantom{-}0}_{-1}\mathrm{e} + \bar\nu\]
- **Beta más** <span class="nw">(\(\beta^+\)):</span> un protón se transforma en neutrón, emitiendo un positrón y un neutrino. \(Z\) disminuye en 1.
- **Gamma** <span class="nw">(\(\gamma\)):</span> el núcleo, que ha quedado excitado, emite un fotón muy energético. No cambian ni \(A\) ni <span class="nw">\(Z\).</span>

### Características de las emisiones

|  | Naturaleza | Poder de penetración | Poder ionizante |
| :--- | :--- | :--- | :--- |
| \(\alpha\) | Núcleos de <span class="nw">\({}^{4}_{2}\mathrm{He}\),</span> carga \(+2e\) | Muy pequeño: la detiene una hoja de papel | Muy grande |
| \(\beta\) | Electrones (o positrones) | Medio: la detiene una lámina de aluminio | Medio |
| \(\gamma\) | Fotones, sin carga ni masa | Muy grande: hace falta plomo u hormigón | Pequeño |

{{< figura src="penetracion.svg" alt="Una fuente emite tres haces: el alfa se detiene en una hoja de papel, el beta en una lámina de aluminio y el gamma llega hasta un bloque grueso de plomo." ancho="310" pie="Poder de penetración de las tres emisiones." >}}

{{< resuelto "8.2" "Una serie radiactiva" >}}
El \({}^{238}_{92}\mathrm{U}\) se transforma en \({}^{206}_{82}\mathrm{Pb}\) mediante emisiones \(\alpha\) y <span class="nw">\(\beta^-\).</span> ¿Cuántas de cada tipo?
<!-- resolucion -->
Primero las alfa, con el número másico (las beta no lo cambian); después las beta, con el número atómico. Solo las \(\alpha\) cambian <span class="nw">\(A\):</span> <span class="nw">\(x = (238 - 206)/4 = 8\)</span> emisiones <span class="nw">\(\alpha\).</span> Con ellas, \(Z\) bajaría a <span class="nw">\(92 - 16 = 76\);</span> para llegar a 82 hacen falta 6 emisiones <span class="nw">\(\beta^-\):</span>

\[{}^{238}_{92}\mathrm{U} \longrightarrow {}^{206}_{82}\mathrm{Pb} + 8\,{}^{4}_{2}\mathrm{He} + 6\,{}^{\phantom{-}0}_{-1}\mathrm{e}\]
{{< /resuelto >}}

## 8.4 La ley de desintegración radiactiva

{{< margen >}}No se puede saber cuándo se desintegrará un núcleo concreto: la ley es estadística y vale para muestras con muchísimos núcleos.{{< /margen >}}

El número de núcleos que se desintegran por segundo es proporcional al número de núcleos presentes. De ahí resulta una disminución **exponencial**:

{{< margen error >}}Pensar que en dos periodos se desintegra toda la muestra. En cada periodo se desintegra la mitad de lo que queda: tras \(n\) periodos queda <span class="nw">\(N_0/2^n\).</span>{{< /margen >}}
{{< margen pau >}}Ley de desintegración y actividad: P2, P7, P10, P12, P16 y P19.{{< /margen >}}

{{< formula >}}\begin{gathered}
N = N_0\,e^{-\lambda t} \qquad A = \lambda\,N = A_0\,e^{-\lambda t}\\
T_{1/2} = \frac{\ln 2}{\lambda} \qquad \tau = \frac{1}{\lambda}
\end{gathered}{{< /formula >}}

- **Constante de desintegración** \(\lambda\) (s⁻¹): probabilidad de que un núcleo se desintegre por unidad de tiempo. Es propia de cada nucleido.
- **Actividad** <span class="nw">\(A\):</span> desintegraciones por segundo. Se mide en becquerelios (1 Bq = 1 desintegración/s). Disminuye igual que <span class="nw">\(N\).</span>
- **Periodo de semidesintegración** <span class="nw">\(T_{1/2}\):</span> tiempo que tarda en desintegrarse la mitad de los núcleos. Se obtiene haciendo <span class="nw">\(N = N_0/2\).</span>
- **Vida media** <span class="nw">\(\tau\):</span> tiempo medio que vive un núcleo antes de desintegrarse.

{{< figura src="desintegracion.svg" alt="Número de núcleos frente al tiempo: una curva exponencial decreciente que pasa por N0 medios al cabo de un periodo, N0 cuartos al cabo de dos y N0 octavos al cabo de tres." ancho="380" pie="Desintegración radiactiva: en cada periodo de semidesintegración queda la mitad de los núcleos." >}}

**De masa a número de núcleos.** \(N = (m/M)\,N_A\) (con la masa molar) o \(N = m/m_{\text{núcleo}}\) (con la masa de un núcleo en kg). La masa de la muestra también disminuye de forma exponencial: <span class="nw">\(m = m_0\,e^{-\lambda t}\).</span>

{{< resuelto "8.3" "Yodo-131 en medicina" >}}
Una muestra contiene \(10^{20}\) núcleos de <span class="nw">\({}^{131}_{53}\mathrm{I}\),</span> de periodo 8 días. Calcula la constante de desintegración, la actividad inicial y la actividad a los 24 días.
<!-- resolucion -->
Para obtener la actividad en Bq, \(\lambda\) tiene que ir en s⁻¹.

\[
\begin{aligned}
\lambda &= \frac{\ln 2}{T_{1/2}} = \frac{0{,}693}{8\cdot 86\,400} = 1{,}00\cdot 10^{-6}\ \mathrm{s^{-1}}\\
A_0 &= \lambda\,N_0 = 1{,}00\cdot 10^{14}\ \mathrm{Bq}
\end{aligned}
\]

24 días son 3 periodos: <span class="nw">\(A = A_0/2^3 = 1{,}25\cdot 10^{13}\)</span> Bq.
{{< /resuelto >}}

### Datación radiactiva

{{< margen >}}El carbono-14 sirve hasta unos 50 000 años. Para rocas se usan isótopos de periodo mucho mayor, como el uranio-238 o el potasio-40.{{< /margen >}}
{{< margen pau >}}Datación: P17 y P20.{{< /margen >}}

Los seres vivos intercambian carbono con la atmósfera y mantienen una proporción constante de <span class="nw">\({}^{14}_{6}\mathrm{C}\),</span> que es radiactivo <span class="nw">(\(T_{1/2} = 5730\)</span> años). Al morir, el \({}^{14}_{6}\mathrm{C}\) deja de reponerse y disminuye. Midiendo lo que queda, se calcula el tiempo transcurrido:

\[
t = \frac{1}{\lambda}\,\ln\frac{N_0}{N}
\]

Por ejemplo, un resto de madera que conserva el 25 % del \({}^{14}_{6}\mathrm{C}\) inicial <span class="nw">(\(N_0/4\))</span> tiene dos periodos de antigüedad: <span class="nw">\(t = 2\cdot 5730 = 11\,460\)</span> años.

{{< ampliacion "Radiaciones en medicina y protección radiológica" >}}
Los isótopos radiactivos se usan para diagnosticar (el PET detecta los positrones de un azúcar marcado con flúor-18) y para tratar tumores (radioterapia con cobalto-60 o con yodo-131 para la tiroides). El efecto biológico de la radiación se mide en sieverts (Sv): recibimos de forma natural unos 2 mSv al año. La protección se basa en tres reglas: poco tiempo de exposición, mucha distancia a la fuente y un blindaje adecuado.
{{< /ampliacion >}}

## 8.5 Reacciones nucleares: fisión y fusión

### Reacciones nucleares

{{< margen error >}}Ajustar las masas en lugar de los números másicos. Se conservan \(A\) y <span class="nw">\(Z\);</span> la masa en u *no* se conserva: su diferencia es la energía liberada.{{< /margen >}}
{{< margen pau >}}Ajuste de reacciones: P1, P4, P11, P14 y P18.{{< /margen >}}

En una reacción nuclear se bombardea un núcleo con una partícula (neutrón, protón, alfa…) y se obtienen otros núcleos. Se conservan:

- el **número de nucleones** (suma de los números másicos);
- la **carga** (suma de los números atómicos);
- la **energía total**, incluida la energía en reposo <span class="nw">\(mc^2\).</span>

La energía liberada es <span class="nw">\(E = \Delta m\,c^2\),</span> donde \(\Delta m\) es la masa de los reactivos menos la de los productos. Si <span class="nw">\(\Delta m > 0\),</span> la reacción libera energía.

**Partículas que conviene conocer.** Neutrón <span class="nw">\({}^{1}_{0}\mathrm{n}\);</span> protón \({}^{1}_{1}\mathrm{p}\) o <span class="nw">\({}^{1}_{1}\mathrm{H}\);</span> alfa <span class="nw">\({}^{4}_{2}\mathrm{He}\);</span> electrón <span class="nw">\({}^{\phantom{-}0}_{-1}\mathrm{e}\);</span> positrón <span class="nw">\({}^{0}_{1}\mathrm{e}\);</span> deuterio <span class="nw">\({}^{2}_{1}\mathrm{H}\);</span> tritio <span class="nw">\({}^{3}_{1}\mathrm{H}\).</span>

### Fisión nuclear

{{< margen >}}Cada fisión del uranio-235 libera unos 200 MeV; una reacción química, unos pocos eV.{{< /margen >}}

Un núcleo pesado, como el <span class="nw">\({}^{235}_{92}\mathrm{U}\),</span> absorbe un neutrón y se rompe en dos núcleos medianos, liberando dos o tres neutrones y mucha energía. Esos neutrones pueden provocar nuevas fisiones: es una **reacción en cadena**.

- En una **central nuclear** la reacción en cadena se controla con barras que absorben neutrones; el calor produce vapor que mueve una turbina.
- En una **bomba atómica** la reacción en cadena no se controla.
- Ventajas e inconvenientes: no emite CO₂ y produce mucha energía con poco combustible, pero genera residuos radiactivos de vida muy larga y exige una seguridad muy estricta.

{{< figura src="reacciones.svg" alt="Izquierda: un neutrón choca con un núcleo de uranio-235, que se rompe en bario y kriptón y libera tres neutrones. Derecha: un núcleo de deuterio y uno de tritio se unen para formar helio-4 y un neutrón." ancho="470" pie="Fisión en cadena del uranio-235 y fusión de deuterio y tritio." >}}

Por ejemplo, si cada fisión libera unos 200 MeV, 1 kg de \({}^{235}_{92}\mathrm{U}\) contiene <span class="nw">\(N = 1/(235\cdot 1{,}66\cdot 10^{-27}) = 2{,}56\cdot 10^{24}\)</span> núcleos y libera <span class="nw">\(E = N\cdot 200\cdot 1{,}6\cdot 10^{-13} = 8{,}2\cdot 10^{13}\)</span> J. Para obtenerla quemando carbón harían falta unas 2700 toneladas.

### Fusión nuclear

{{< margen pau >}}Energía liberada en fisión y fusión: P11, P14 y P18.{{< /margen >}}

Dos núcleos ligeros se unen para formar uno más pesado y más estable. Para vencer la repulsión eléctrica, los núcleos deben chocar a velocidades enormes, lo que exige temperaturas de millones de grados. Es la fuente de energía del Sol y de las estrellas, donde el hidrógeno se transforma en helio.

- Ventajas: combustible abundante (deuterio del agua del mar), sin residuos de larga duración.
- Inconveniente: todavía no se ha conseguido una central que produzca de forma sostenida más energía de la que consume.

{{< resuelto "8.5" "Fusión de dos deuterones" >}}
Calcula la energía liberada en la reacción <span class="nw">\({}^{2}_{1}\mathrm{H} + {}^{2}_{1}\mathrm{H} \to {}^{3}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\).</span> Datos: <span class="nw">\(m({}^{2}_{1}\mathrm{H}) = 2{,}014102\)</span> u; <span class="nw">\(m({}^{3}_{2}\mathrm{He}) = 3{,}016029\)</span> u; <span class="nw">\(m_n = 1{,}008665\)</span> u.
<!-- resolucion -->
Comprobación: \(2 + 2 = 3 + 1\) y <span class="nw">\(1 + 1 = 2 + 0\).</span>

\[
\begin{aligned}
\Delta m &= 2\cdot 2{,}014102 - 3{,}016029 - 1{,}008665\\
&= 0{,}00351\ \mathrm{u}\\
E &= \Delta m\,c^2 = 0{,}00351\cdot 1{,}66\cdot 10^{-27}\cdot (3\cdot 10^8)^2\\
&= 5{,}24\cdot 10^{-13}\ \mathrm{J} = 3{,}28\ \mathrm{MeV}
\end{aligned}
\]
{{< /resuelto >}}

{{< ampliacion "ITER: la fusión en la Tierra" >}}
ITER, en construcción en el sur de Francia con participación española, es un reactor experimental tipo *tokamak*: un plasma de deuterio y tritio a 150 millones de grados se mantiene confinado con campos magnéticos intensísimos, sin tocar las paredes. Su objetivo es producir diez veces más energía de la que consume para calentar el plasma.
{{< /ampliacion >}}

## 8.6 Interacciones fundamentales y partículas

{{< margen >}}La gravedad domina a gran escala porque es siempre atractiva y de alcance infinito; las cargas eléctricas se compensan.{{< /margen >}}

Todos los fenómenos de la naturaleza se explican con solo cuatro interacciones:

| Interacción | Intensidad | Alcance | Actúa en |
| :--- | :--- | :--- | :--- |
| Nuclear fuerte | 1 | \(10^{-15}\) m | Une los quarks y los nucleones del núcleo |
| Electromagnética | \(10^{-2}\) | Infinito | Átomos, moléculas, química, luz |
| Nuclear débil | \(10^{-6}\) | \(10^{-18}\) m | Desintegración beta |
| Gravitatoria | \(10^{-38}\) | Infinito | Planetas, estrellas, galaxias |

{{< ampliacion "El modelo estándar" >}}
Protones y neutrones no son elementales: están formados por tres *quarks* (el protón, por dos quarks *arriba* y uno *abajo*). Las partículas elementales de la materia son seis quarks y seis *leptones* (entre ellos el electrón y los neutrinos). Las interacciones se transmiten mediante partículas mediadoras: el fotón (electromagnética), los gluones (fuerte) y los bosones W y Z (débil). El bosón de Higgs, detectado en el CERN en 2012, explica por qué las partículas tienen masa.
{{< /ampliacion >}}

## 8.7 Cómo resolver un problema de física nuclear

{{< margen error >}}Calcular la energía de enlace por nucleón dividiendo por <span class="nw">\(Z\).</span> Se divide por <span class="nw">\(A\),</span> el número de nucleones.{{< /margen >}}

**Reacciones y energía.**

- Ajusta con la conservación de \(A\) (arriba) y de \(Z\) (abajo). Identifica la partícula desconocida por sus \(A\) y <span class="nw">\(Z\).</span>
- \(\Delta m\) en u → kg (× <span class="nw">\(1{,}66\cdot 10^{-27}\))</span> → \(E = \Delta m\,c^2\) en J → MeV (÷ <span class="nw">\(1{,}6\cdot 10^{-13}\)).</span>
- Para varios núcleos, multiplica por su número. Energía de enlace por nucleón: <span class="nw">\(E_e/A\).</span>

**Desintegración.**

- <span class="nw">\(\lambda = \ln 2/T_{1/2}\).</span> Para la actividad en Bq, \(\lambda\) en s⁻¹.
- Fracciones sencillas: 1/2, 1/4, 1/8… son 1, 2, 3… periodos. Si no, usa logaritmos: <span class="nw">\(t = \ln(N_0/N)/\lambda\).</span>
- «Se ha desintegrado el 80 %» significa que queda el 20 %: <span class="nw">\(N = 0{,}2\,N_0\).</span>
- Masa a núcleos: \(N = m/m_{\text{núcleo}}\) o <span class="nw">\(N = (m/M)N_A\).</span>

## Así lo pregunta la PAU {.pau}

Cinco de los 20 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, <span class="nw">\(1\ \mathrm{u} = 1{,}66\cdot 10^{-27}\ \mathrm{kg}\),</span> <span class="nw">\(c = 3\cdot 10^8\ \mathrm{m\,s^{-1}}\),</span> \(m_p = 1{,}007276\) u y <span class="nw">\(m_n = 1{,}008665\)</span> u. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Julio 2026 · Titular" apartado="Bloque D, apartado a1)" >}}
Ajuste razonadamente las siguientes reacciones nucleares indicando las leyes físicas utilizadas: *i)* <span class="nw">\({}^{27}_{13}\mathrm{Al} + {}^{4}_{2}\mathrm{He} \to {}^{30}_{15}\mathrm{P} + {}^{A}_{Z}\mathrm{X}\);</span> *ii)* <span class="nw">\({}^{1}_{0}\mathrm{n} + {}^{235}_{92}\mathrm{U} \to {}^{A}_{56}\mathrm{Ba} + {}^{95}_{Z}\mathrm{Kr} + 2\,{}^{1}_{0}\mathrm{n}\).</span>
<!-- solucion -->
Se conservan el número de nucleones (suma de <span class="nw">\(A\))</span> y la carga (suma de <span class="nw">\(Z\)).</span> *i)* <span class="nw">\(27 + 4 = 30 + A\),</span> <span class="nw">\(A = 1\);</span> <span class="nw">\(13 + 2 = 15 + Z\),</span> <span class="nw">\(Z = 0\):</span> X es un neutrón, <span class="nw">\({}^{1}_{0}\mathrm{n}\).</span> *ii)* <span class="nw">\(1 + 235 = A + 95 + 2\),</span> <span class="nw">\(A = 139\);</span> <span class="nw">\(0 + 92 = 56 + Z\),</span> <span class="nw">\(Z = 36\).</span>
{{< /pau >}}

{{< pau n="8" ref="Junio 2023 · Titular" apartado="Bloque D, ejercicio D2 a)" >}}
Basándose en la gráfica de la energía de enlace por nucleón frente al número másico, razone si las siguientes afirmaciones son verdaderas o falsas: *i)* El \({}^{238}_{92}\mathrm{U}\) es más estable que el <span class="nw">\({}^{56}_{26}\mathrm{Fe}\).</span> *ii)* El \({}^{4}_{2}\mathrm{He}\) es más estable que el <span class="nw">\({}^{2}_{1}\mathrm{H}\),</span> por lo que al producirse la fusión nuclear de dos núcleos de \({}^{2}_{1}\mathrm{H}\) se desprende energía.
<!-- solucion -->
*i)* Falsa: el hierro está en el máximo de la curva (unos 8,8 MeV por nucleón) y el uranio, en la zona de los pesados, con menos (unos 7,6 MeV). *ii)* Verdadera: el helio-4 tiene una energía de enlace por nucleón mucho mayor que el deuterio; al formarse un núcleo más estable, la diferencia de energía de enlace se libera.
{{< /pau >}}

{{< pau n="11" ref="Julio 2026 · Titular" apartado="Bloque D, apartado b1)" datos="m({}^{4}_{2}\mathrm{He}) = 4{,}002603\ \mathrm{u} | m({}^{3}_{1}\mathrm{H}) = 3{,}016049\ \mathrm{u} | m({}^{2}_{1}\mathrm{H}) = 2{,}014102\ \mathrm{u}" >}}
En 1952 Estados Unidos detonó la primera bomba de hidrógeno de la historia en una remota isla del Pacífico. En dicha detonación se forma helio \({}^{4}_{2}\mathrm{He}\) a partir de deuterio \({}^{2}_{1}\mathrm{H}\) y tritio <span class="nw">\({}^{3}_{1}\mathrm{H}\).</span> *i)* Deduzca razonadamente la reacción nuclear que tiene lugar en dicho proceso. *ii)* Calcule la energía liberada al formarse un núcleo de helio. *iii)* Calcule la energía de enlace por nucleón para el <span class="nw">\({}^{4}_{2}\mathrm{He}\).</span>
<!-- solucion -->
*i)* Conservando \(A\) <span class="nw">(\(2 + 3 = 4 + 1\))</span> y \(Z\) <span class="nw">(\(1 + 1 = 2 + 0\)),</span> sobra un neutrón: <span class="nw">\({}^{2}_{1}\mathrm{H} + {}^{3}_{1}\mathrm{H} \to {}^{4}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\).</span> *ii)* <span class="nw">\(\Delta m = 2{,}014102 + 3{,}016049\)</span> <span class="nw">\(- 4{,}002603 - 1{,}008665\)</span> <span class="nw">\(= 0{,}018883\)</span> u, y <span class="nw">\(E = \Delta m\,c^2 = 2{,}82\cdot 10^{-12}\ \mathrm{J} = 17{,}6\)</span> MeV. *iii)* <span class="nw">\(\Delta m = 2m_p + 2m_n - m_{\text{He}} = 0{,}029279\)</span> u, <span class="nw">\(E_e = 4{,}37\cdot 10^{-12}\)</span> J y <span class="nw">\(E_e/A = 1{,}09\cdot 10^{-12}\ \mathrm{J} = 6{,}83\)</span> MeV por nucleón.
{{< /pau >}}

{{< pau n="12" ref="Julio 2025 · Titular" apartado="Bloque D, apartado b2)" >}}
La masa de un núcleo de plutonio-239 es 239,05 u y su periodo de semidesintegración es 24 200 años. Determine: *i)* la constante de desintegración; *ii)* la actividad de una muestra de 1 mg de plutonio-239; *iii)* el tiempo necesario para que quede el 25 % de los núcleos de la muestra anterior.
<!-- solucion -->
*i)* <span class="nw">\(T_{1/2} = 24\,200\cdot 3{,}156\cdot 10^7 = 7{,}64\cdot 10^{11}\)</span> s y <span class="nw">\(\lambda = \ln 2/T_{1/2} = 9{,}08\cdot 10^{-13}\ \mathrm{s^{-1}}\).</span> *ii)* <span class="nw">\(N = 10^{-6}/(239{,}05\cdot 1{,}66\cdot 10^{-27}) = 2{,}52\cdot 10^{18}\)</span> núcleos y <span class="nw">\(A = \lambda N = 2{,}29\cdot 10^{6}\)</span> Bq. *iii)* Quedar el 25 % es <span class="nw">\(N_0/4\):</span> dos periodos, 48 400 años.
{{< /pau >}}

{{< pau n="17" ref="Junio 2025 · Suplente 1" apartado="Bloque D, apartado b2)" >}}
Los rayos cósmicos bombardean al \({}^{14}_{7}\mathrm{N}\) en la atmósfera que, por reacción nuclear, producen el isótopo radiactivo <span class="nw">\({}^{14}_{6}\mathrm{C}\).</span> Este isótopo tiene un periodo de semidesintegración de 5730 años. Se mezcla uniformemente en la atmósfera y es captado por las plantas en su crecimiento. Después de que muera una planta, el C-14 decae en los años siguientes. ¿Cuál es la antigüedad de un pedazo de madera encontrado en un yacimiento arqueológico que tiene el 9 % del contenido original de C-14?
<!-- solucion -->
<span class="nw">\(\lambda = \ln 2/5730 = 1{,}21\cdot 10^{-4}\)</span> años⁻¹. Con <span class="nw">\(N = 0{,}09\,N_0\):</span> <span class="nw">\(t = \ln(N_0/N)/\lambda\)</span> <span class="nw">\(= \ln(1/0{,}09)/1{,}21\cdot 10^{-4}\)</span> <span class="nw">\(= 1{,}99\cdot 10^{4}\)</span> años, unos 20 000 años.
{{< /pau >}}

Los 20 ejercicios de la PAU, 14 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Núcleo**

<span class="nw">\({}^{A}_{Z}\mathrm{X}\):</span> \(Z\) protones, \(A - Z\) neutrones

Isótopos: igual <span class="nw">\(Z\),</span> distinto \(A\)

Núcleo \(\sim 10^{-15}\) m, MeV, interacción fuerte

**Energía de enlace**

\(\Delta m = Zm_p + (A-Z)m_n - M\)

\(E_e = \Delta m\,c^2\)&emsp;Estabilidad: \(E_e/A\)

Máximo en el Fe; fusión de ligeros, fisión de pesados

**Emisiones**

<span class="nw">\(\alpha\):</span> <span class="nw">\(A - 4\),</span> \(Z - 2\)&emsp;<span class="nw">\(\beta^-\):</span> \(Z + 1\)&emsp;<span class="nw">\(\gamma\):</span> sin cambio

Penetración: \(\alpha < \beta < \gamma\)
<!-- columna -->
**Desintegración**

<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Ley exponencial</p><p>\(N = N_0e^{-\lambda t}\)&emsp;\(A = \lambda N\)</p><p>\(T_{1/2} = \ln 2/\lambda\)&emsp;\(\tau = 1/\lambda\)</p></div>

Tras \(n\) periodos: \(N_0/2^n\)

Datación: \(t = \ln(N_0/N)/\lambda\)

**Reacciones nucleares**

Se conservan <span class="nw">\(A\),</span> \(Z\) y la energía total

<span class="nw">\(E = \Delta m\,c^2\),</span> \(\Delta m = m_{\text{reactivos}} - m_{\text{productos}}\)

1 u ≈ 934 MeV&emsp;1 MeV = \(1{,}6\cdot 10^{-13}\) J

**Interacciones**

Fuerte > electromagnética > débil > gravitatoria
{{< /resumen >}}
