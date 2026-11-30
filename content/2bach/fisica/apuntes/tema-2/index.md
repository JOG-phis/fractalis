---
title: "Tema 2: Campo eléctrico"
description: "Tema 2 de Física de 2º de Bachillerato: carga eléctrica y ley de Coulomb, campo y potencial eléctrico, campo y potencial nulos, trabajo, cargas en movimiento y en campos uniformes, comparación con el campo gravitatorio y cómo lo pregunta la PAU de Andalucía."
summary: "Ley de Coulomb, campo y potencial eléctrico, cargas en campos uniformes y comparación con el gravitatorio, con ejercicios de la PAU."
date: 2026-11-29
weight: 20
tema: 2
materia: ["fisica"]
pdf: "apuntes-campo-electrico.pdf"
paginas: 16
tags: ["ley de Coulomb", "campo eléctrico", "potencial eléctrico", "electronvoltio", "campo uniforme"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque B de la PAU"
  pregunta: "¿Cómo «sabe» una carga que hay otra a un metro de distancia, si nada las toca?"
  texto: "Faraday imaginó que cada carga llena el espacio de líneas de fuerza. Esa idea, el *campo*, resolvió el misterio de la acción a distancia y es hoy la base de toda la física. En este tema la aplicamos a cargas en reposo."
  figura: "apertura.svg"
  figura_alt: "Dos cargas de signo contrario, una positiva a la izquierda y una negativa a la derecha. Las líneas de campo salen de la positiva y llegan curvándose a la negativa; alrededor de cada carga, circunferencias discontinuas representan las superficies equipotenciales."
  figura_pie: "Líneas de campo (naranja) y superficies equipotenciales (gris, a trazos) de dos cargas de signo contrario."
  cita:
    texto: "Nada es demasiado maravilloso para ser verdad, si es coherente con las leyes de la naturaleza."
    autor: "Michael Faraday"
    obra: "Diario de laboratorio, 1849"
  pau:
    n: 50
    unidad: "apartados"
    texto: "de este tema en los exámenes de Andalucía desde 2020. Dos cargas y un punto, y cargas en un campo uniforme, son los más repetidos."
---

{{< katex >}}

## 2.1 La carga eléctrica y la ley de Coulomb

{{< margen >}}La palabra *electricidad* viene del griego *élektron*, «ámbar».{{< /margen >}}

Los griegos ya sabían que el ámbar frotado atrae trocitos de paja. Hasta el siglo XVIII no se comprendió que hay dos tipos de carga, que Franklin llamó positiva y negativa, y que la carga no se crea ni se destruye: solo pasa de unos cuerpos a otros. En 1785 Coulomb midió con una balanza de torsión cómo depende la fuerza entre dos cargas de la distancia, y en 1909 Millikan comprobó que toda carga es un múltiplo de la carga del electrón.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 600 a. C., Tales, el ámbar frotado atrae; 1600, Gilbert, la palabra eléctrico, de élektron; 1733, Du Fay, dos tipos de electricidad; 1747, Franklin, cargas positivas y negativas y conservación de la carga; 1785, Coulomb, balanza de torsión; 1837, Faraday, líneas de campo; 1909, Millikan mide la carga del electrón." pie="De la paja y el ámbar a la carga del electrón." >}}

### Propiedades de la carga

{{< margen nota "Carga elemental" >}}<span class="nw">\(e = 1{,}6\cdot 10^{-19}\ \mathrm{C}\).</span> El protón tiene carga \(+e\) y el electrón <span class="nw">\(-e\).</span>{{< /margen >}}

- Hay dos tipos de carga. Las del mismo signo se repelen y las de signo contrario se atraen.
- La carga se **conserva**: en un sistema aislado la carga total no cambia.
- La carga está **cuantizada**: toda carga es un múltiplo entero de la carga elemental <span class="nw">\(e\).</span>
- En el SI se mide en culombios (C). Un culombio es una carga enorme: en los problemas aparecen µC y nC.

### La ley de Coulomb

{{< margen nota "Constante de Coulomb" >}}\(K = \dfrac{1}{4\pi\varepsilon_0} = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\) en el vacío. \(\varepsilon_0\) es la permitividad del vacío.{{< /margen >}}

Dos cargas puntuales \(Q\) y \(q\) separadas una distancia \(r\) se ejercen una fuerza proporcional al producto de las cargas e inversamente proporcional al cuadrado de la distancia:

{{< formula >}}F = K\,\frac{|Q\,q|}{r^2} \qquad \vec F = K\,\frac{Q\,q}{r^2}\,\vec u_r{{< /formula >}}

En la forma vectorial, \(\vec u_r\) va de la carga que ejerce la fuerza a la que la recibe, y las cargas se escriben con su signo: si \(Q\,q > 0\) la fuerza tiene el sentido de \(\vec u_r\) (repulsión) y si \(Q\,q < 0\), el contrario (atracción).

{{< figura src="coulomb.svg" alt="Arriba, dos cargas positivas que se repelen; abajo, una positiva y una negativa que se atraen. En cada pareja las dos fuerzas son iguales y opuestas." ancho="420" pie="Cargas del mismo signo se repelen y de signo contrario se atraen. Las dos fuerzas de cada pareja son iguales y opuestas." >}}

{{< margen error >}}Meter el signo de las cargas en el módulo y obtener una «fuerza negativa». El módulo se calcula con valores absolutos; el sentido se decide con el esquema.{{< /margen >}}
{{< margen pau >}}Fuerzas de dos cargas sobre una tercera: P14, P16 y P21.{{< /margen >}}

Para varias cargas se aplica el **principio de superposición**: la fuerza sobre una carga es la suma vectorial de las fuerzas que le ejercen las demás, cada una calculada como si estuviera sola.

{{< margen nota "Eléctrica contra gravitatoria" >}}En el átomo de hidrógeno, con el electrón a \(5{,}3\cdot 10^{-11}\) m del protón, la fuerza eléctrica <span class="nw">(\(8{,}2\cdot 10^{-8}\)</span> N) es unas \(2\cdot 10^{39}\) veces la gravitatoria. Dentro del átomo, la gravedad no cuenta para nada.{{< /margen >}}

## 2.2 El campo eléctrico

Una carga \(Q\) crea a su alrededor un **campo eléctrico**. Su intensidad en un punto es la fuerza que actuaría sobre la unidad de carga positiva colocada en él:

{{< formula >}}\vec E = \frac{\vec F}{q} = K\,\frac{Q}{r^2}\,\vec u_r \qquad E = K\,\frac{|Q|}{r^2}{{< /formula >}}

{{< margen error >}}Olvidar que sobre una carga negativa la fuerza tiene sentido *contrario* al campo: \(\vec F = q\,\vec E\) con \(q < 0\).{{< /margen >}}

Se mide en N/C, que es lo mismo que V/m. El campo de una carga positiva apunta hacia fuera de ella; el de una negativa, hacia ella. Conocido el campo, la fuerza sobre una carga \(q\) es <span class="nw">\(\vec F = q\,\vec E\).</span>

### Líneas de campo

{{< margen >}}Faraday pensaba que las líneas de fuerza eran algo real, como gomas tensas en el espacio. Maxwell les dio después forma matemática.{{< /margen >}}

Son líneas tangentes en cada punto al vector <span class="nw">\(\vec E\).</span> **Salen de las cargas positivas y entran en las negativas**, nunca se cortan y están más juntas donde el campo es más intenso. Es la gran diferencia con el campo gravitatorio, cuyas líneas siempre son entrantes.

{{< figura src="lineas-campo.svg" alt="Tres dibujos: las líneas de campo de una carga positiva salen de ella; las de una negativa entran; las de dos cargas positivas iguales se separan y entre ellas queda un punto sin campo." ancho="480" pie="Líneas de campo de una carga positiva, de una negativa y de dos cargas positivas iguales. Entre las dos cargas iguales hay un punto en el que el campo es nulo." >}}

### Campo creado por dos cargas

{{< margen nota "El esquema puntúa" >}}Cada vector se dibuja desde el punto: alejándose de la carga si es positiva y hacia ella si es negativa.{{< /margen >}}
{{< margen pau >}}Campo de dos cargas en un punto: P11, P12, P16 y P17.{{< /margen >}}

El procedimiento es el mismo que en el campo gravitatorio: esquema con los dos vectores, módulo de cada uno, componentes y suma. La única diferencia es que ahora el sentido de cada vector depende del signo de la carga.

{{< figura src="superposicion.svg" alt="Una carga positiva en A(0,0) y una negativa en B(3,0). En P(3,4), el campo de A se aleja de A en la dirección de la recta AP, el de B apunta hacia abajo, hacia B, y el campo total es casi horizontal." ancho="280" pie="Ejemplo 2.2. \(\vec E_A\) se aleja de A (carga positiva) y \(\vec E_B\) apunta hacia B (carga negativa)." >}}

{{< resuelto "2.2" "Campo de dos cargas de distinto signo" >}}
Una carga de +4 µC está en A(0, 0) m y otra de −2 µC en B(3, 0) m. Calcula el campo eléctrico en P(3, 4) m.
<!-- resolucion -->
Distancias: \(r_A = \sqrt{3^2 + 4^2} = 5\ \mathrm{m}\) y <span class="nw">\(r_B = 4\ \mathrm{m}\).</span> Módulos:

\[
\begin{aligned}
E_A &= 9\cdot 10^9\,\frac{4\cdot 10^{-6}}{25} = 1440\ \mathrm{N/C}\\
E_B &= 9\cdot 10^9\,\frac{2\cdot 10^{-6}}{16} = 1125\ \mathrm{N/C}
\end{aligned}
\]

Comprueba que los vectores del esquema van en el sentido correcto antes de poner signos a las componentes. \(\vec E_A\) tiene la dirección de A a P, <span class="nw">\((3,4)/5\);</span> \(\vec E_B\) apunta de P hacia B, es decir, <span class="nw">\(-\vec j\):</span>

\[
\begin{aligned}
\vec E_A &= 1440\,(0{,}6\,\vec i + 0{,}8\,\vec j) = 864\,\vec i + 1152\,\vec j\\
\vec E_B &= -1125\,\vec j\\
\vec E &= 864\,\vec i + 27\,\vec j\ \ \mathrm{N/C} \qquad E = 864\ \mathrm{N/C}
\end{aligned}
\]
{{< /resuelto >}}

### ¿Dónde se anula el campo?

{{< margen >}}El punto de campo nulo siempre está más cerca de la carga de menor valor absoluto.{{< /margen >}}

En la recta que une dos cargas, el campo puede anularse donde los dos vectores tienen igual módulo y sentidos opuestos:

- **Cargas del mismo signo:** entre las dos, más cerca de la menor. Con \(q\) y \(n\,q\) separadas <span class="nw">\(d\),</span> a una distancia \(x = d/(1 + \sqrt n)\) de <span class="nw">\(q\),</span> como en el campo gravitatorio.
- **Cargas de signo contrario:** fuera del segmento, del lado de la carga menor. Entre las cargas los dos campos apuntan en el mismo sentido y no pueden anularse.
- **Cargas iguales y de signo contrario:** el campo no se anula en ningún punto a distancia finita.

{{< figura src="campo-nulo.svg" alt="Izquierda: dos cargas positivas y el punto de campo nulo entre ellas, más cerca de la menor. Derecha: una carga positiva pequeña y una negativa mayor; el punto de campo nulo está fuera del segmento, junto a la positiva." ancho="500" pie="Punto de campo nulo para cargas del mismo signo (entre ellas) y de signo contrario (fuera, junto a la menor)." >}}

{{< margen pau >}}Punto de campo nulo: P3, P6, P8 y P14.{{< /margen >}}

{{< resuelto "2.3" "Campo nulo con cargas de signo contrario" >}}
Una carga de +1 µC está en el origen y otra de −9 µC en \(x = 4\) m. ¿Dónde se anula el campo en el eje X?
<!-- resolucion -->
Fuera del segmento, del lado de la carga menor: en un punto a una distancia \(x\) a la izquierda del origen.

\[
\begin{aligned}
K\,\frac{1}{x^2} &= K\,\frac{9}{(x + 4)^2}\\
x + 4 &= 3\,x \;\Longrightarrow\; x = 2\ \mathrm{m}
\end{aligned}
\]

El campo se anula en el punto (−2, 0) m.
{{< /resuelto >}}

{{< ampliacion "El teorema de Gauss" >}}
El *flujo* del campo eléctrico a través de una superficie cuenta cuántas líneas de campo la atraviesan. El teorema de Gauss dice que el flujo a través de cualquier superficie cerrada es igual a la carga encerrada dividida por <span class="nw">\(\varepsilon_0\):</span> <span class="nw">\(\Phi = Q_{\text{int}}/\varepsilon_0\).</span> Para una carga puntual y una esfera centrada en ella, <span class="nw">\(E\cdot 4\pi r^2 = Q/\varepsilon_0\),</span> que es la ley de Coulomb. Con este teorema se calcula con facilidad el campo de esferas, hilos y planos cargados.
{{< /ampliacion >}}

## 2.3 Energía potencial y potencial eléctrico

### Energía potencial eléctrica

La fuerza eléctrica es central y, por tanto, conservativa: tiene asociada una energía potencial. Para dos cargas \(Q\) y \(q\) separadas una distancia <span class="nw">\(r\),</span> con el origen en el infinito:

{{< formula >}}E_p = K\,\frac{Q\,q}{r}{{< /formula >}}

{{< margen error >}}Quitar el signo de las cargas en la energía potencial o en el potencial. Aquí las cargas *siempre* van con su signo.{{< /margen >}}

Las cargas se escriben con su signo. Si son del mismo signo, <span class="nw">\(E_p > 0\):</span> hay que hacer trabajo para acercarlas, y al soltarlas se separan ganando energía cinética. Si son de signo contrario, \(E_p < 0\), como en el caso gravitatorio.

### Potencial eléctrico

El potencial en un punto es la energía potencial de la unidad de carga positiva colocada en él:

{{< formula >}}V = \frac{E_p}{q} = K\,\frac{Q}{r}{{< /formula >}}

Se mide en voltios (1 V = 1 J/C). Es un **escalar**: el de varias cargas es la suma algebraica de los de cada una, con su signo:

\[
V = V_1 + V_2 = K\left(\frac{Q_1}{r_1} + \frac{Q_2}{r_2}\right)
\]

{{< figura src="potencial.svg" alt="Gráfica del potencial frente a la distancia: para una carga positiva es positivo y decrece hacia cero; para una negativa es negativo y crece hacia cero." ancho="300" pie="Potencial de una carga positiva y de una negativa frente a la distancia. En el infinito vale cero." >}}

{{< margen >}}El campo y el potencial nulos no tienen por qué coincidir: con cargas iguales el campo se anula en el punto medio, pero el potencial allí vale <span class="nw">\(2KQ/r\).</span>{{< /margen >}}
{{< margen pau >}}Potencial de dos cargas en un punto: P6, P11, P13 y P17.{{< /margen >}}

**¿Dónde se anula el potencial?** Con cargas del mismo signo, el potencial no se anula nunca a distancia finita. Con cargas de signo contrario, \(V = 0\) en los puntos donde <span class="nw">\(|Q_1|/r_1 = |Q_2|/r_2\).</span> En la recta que las une hay dos de esos puntos: uno entre las cargas y otro fuera, del lado de la carga menor. Por ejemplo, con +2 µC en el origen y −1 µC en \(x = 6\) m, el potencial se anula en \(x = 4\) m y en \(x = 12\) m.

### Trabajo y diferencia de potencial

{{< margen nota "Signo del trabajo" >}}Si el campo hace trabajo positivo, la carga se mueve espontáneamente y su energía potencial disminuye.{{< /margen >}}

El trabajo que realiza el campo para llevar una carga \(q\) de A a B es

{{< formula >}}W_{A\to B} = -\,\Delta E_p = q\,(V_A - V_B){{< /formula >}}

{{< margen pau >}}Trabajo del campo entre dos puntos: P7, P12, P13, P16, P17 y P19.{{< /margen >}}

Las cargas positivas se mueven espontáneamente hacia potenciales menores, y las negativas hacia potenciales mayores: en los dos casos el campo hace trabajo positivo y la energía potencial disminuye.

{{< resuelto "2.5" "Potencial y trabajo" >}}
Para las cargas del ejemplo 2.2, calcula el potencial en P(3, 4) m y el trabajo que hace el campo cuando una carga de +1 nC llega desde el infinito hasta P.
<!-- resolucion -->
\[
\begin{aligned}
V_P &= K\left(\frac{4\cdot 10^{-6}}{5} + \frac{-2\cdot 10^{-6}}{4}\right)\\
&= 9\cdot 10^9\,(0{,}8 - 0{,}5)\cdot 10^{-6} = 2700\ \mathrm{V}
\end{aligned}
\]

\[
\begin{aligned}
W_{\infty\to P} &= q\,(V_\infty - V_P) = 10^{-9}\,(0 - 2700)\\
&= -2{,}7\cdot 10^{-6}\ \mathrm{J}
\end{aligned}
\]

Es negativo: la carga positiva no llega sola a P, porque el potencial allí es positivo. Un agente externo tiene que hacer un trabajo de \(2{,}7\cdot 10^{-6}\) J.
{{< /resuelto >}}

### Superficies equipotenciales y relación campo-potencial

{{< margen >}}Mover una carga sobre una equipotencial no cuesta trabajo: <span class="nw">\(\Delta V = 0\).</span>{{< /margen >}}
{{< margen pau >}}Superficies equipotenciales: P5.{{< /margen >}}

Los puntos de igual potencial forman **superficies equipotenciales**; para una carga puntual son esferas centradas en ella. Las líneas de campo las cortan perpendicularmente. En una dimensión, <span class="nw">\(E = -\,dV/dx\):</span> el campo apunta hacia donde el potencial disminuye. En un **campo uniforme**, el potencial varía linealmente: \(\Delta V = -\,E\,\Delta x\) en la dirección del campo. Si el potencial es constante en una región, el campo allí es nulo.

{{< ampliacion "Conductores y la jaula de Faraday" >}}
En un conductor en equilibrio, las cargas libres se mueven hasta que el campo en su interior es nulo. Toda la carga queda en la superficie y el conductor entero es equipotencial. Por eso un recinto metálico cerrado, la *jaula de Faraday*, aísla su interior de los campos eléctricos externos: es lo que protege a los pasajeros de un coche o de un avión alcanzado por un rayo.
{{< /ampliacion >}}

## 2.4 Cargas que se mueven en un campo eléctrico

### Balance de energía

{{< margen >}}El campo eléctrico es conservativo: si solo actúa la fuerza eléctrica, \(E_c + E_p\) es constante.{{< /margen >}}

Si sobre una partícula cargada solo actúa la fuerza eléctrica, su energía mecánica se conserva:

\[
\begin{aligned}
\tfrac12\,m\,v_A^2 + q\,V_A &= \tfrac12\,m\,v_B^2 + q\,V_B\\
\Delta E_c = -\,\Delta E_p &= q\,(V_A - V_B)
\end{aligned}
\]

{{< margen pau >}}Cargas que se sueltan o se lanzan: P1, P10 y P21.{{< /margen >}}

Así se resuelven las cargas que se sueltan en reposo y se alejan, o las que se lanzan contra otra y se frenan hasta pararse.

**El electronvoltio.** Es la energía que gana un electrón al acelerarse con una diferencia de potencial de 1 V: 1 eV = \(1{,}6\cdot 10^{-19}\) J. Se usa mucho en física atómica y nuclear.

{{< resuelto "2.6" "Un electrón acelerado" >}}
Un electrón parte del reposo y se acelera con una diferencia de potencial de 1000 V. ¿Qué velocidad adquiere? <span class="nw">\(m_e = 9{,}1\cdot 10^{-31}\ \mathrm{kg}\).</span>
<!-- resolucion -->
Al acelerarse, el electrón va hacia potenciales *mayores*: \(q\,\Delta V = (-e)(+1000) < 0\), así que \(\Delta E_p < 0\) y gana energía cinética. La energía cinética que gana es igual a la energía potencial que pierde, \(e\,\Delta V\):

\[
\begin{aligned}
\tfrac12\,m_e\,v^2 &= e\,\Delta V\\
v &= \sqrt{\frac{2\,e\,\Delta V}{m_e}} = \sqrt{\frac{2\cdot 1{,}6\cdot 10^{-19}\cdot 1000}{9{,}1\cdot 10^{-31}}}\\
&= 1{,}88\cdot 10^{7}\ \mathrm{m/s}
\end{aligned}
\]
{{< /resuelto >}}

### Carga en un campo eléctrico uniforme

Entre dos placas paralelas con cargas opuestas el campo es prácticamente **uniforme**: el mismo en todos los puntos, dirigido de la placa positiva a la negativa, con <span class="nw">\(E = \Delta V/d\).</span> Sobre una carga \(q\) actúa la fuerza constante <span class="nw">\(\vec F = q\,\vec E\),</span> y su aceleración es constante: <span class="nw">\(\vec a = q\,\vec E/m\).</span>

{{< margen error >}}En los problemas con partículas (electrones, protones) incluir el peso. Es despreciable frente a la fuerza eléctrica, salvo que se trate de gotas o partículas «grandes».{{< /margen >}}

- **Velocidad inicial paralela al campo:** movimiento rectilíneo uniformemente acelerado o frenado. Una carga positiva se acelera en el sentido del campo; una negativa, en sentido contrario.
- **Velocidad inicial perpendicular al campo:** la fuerza solo actúa en la dirección del campo y la trayectoria es una parábola, como un tiro horizontal.

{{< figura src="campo-uniforme.svg" alt="Un electrón entra horizontalmente entre dos placas, la de arriba positiva y la de abajo negativa. El campo apunta hacia abajo y la fuerza sobre el electrón hacia arriba; su trayectoria es una parábola que se curva hacia la placa positiva." ancho="420" pie="Un electrón entra perpendicular a un campo uniforme. La fuerza, opuesta al campo, lo desvía hacia la placa positiva siguiendo una parábola." >}}

{{< margen pau >}}Cargas en un campo uniforme: P2, P4, P9, P15, P18 y P20.{{< /margen >}}

{{< resuelto "2.7" "Desviación de un electrón entre dos placas" >}}
Un electrón entra a \(2\cdot 10^{7}\) m/s perpendicular a un campo uniforme de 1000 N/C creado por dos placas de 5 cm de longitud. ¿Cuánto se desvía al salir?
<!-- resolucion -->
Horizontalmente se mueve con velocidad constante: tarda \(t = 0{,}05/(2\cdot 10^7) = 2{,}5\cdot 10^{-9}\) s. Verticalmente, MRUA desde el reposo con

\[
\begin{aligned}
a &= \frac{e\,E}{m_e} = \frac{1{,}6\cdot 10^{-19}\cdot 1000}{9{,}1\cdot 10^{-31}} = 1{,}76\cdot 10^{14}\ \mathrm{m/s^2}\\
y &= \tfrac12\,a\,t^2 = 5{,}5\cdot 10^{-4}\ \mathrm{m}
\end{aligned}
\]

Se desvía algo más de medio milímetro hacia la placa positiva. Es el principio del antiguo tubo de rayos catódicos.
{{< /resuelto >}}

## 2.5 Campo gravitatorio y campo eléctrico

{{< margen >}}La PAU puede pedir analogías y diferencias en una cuestión. Esta tabla las resume.{{< /margen >}}

Los dos campos son centrales, conservativos y disminuyen con el cuadrado de la distancia, así que sus expresiones se parecen mucho. Pero hay diferencias importantes.

|  | Gravitatorio | Eléctrico |
| :--- | :--- | :--- |
| **Fuente** | La masa (siempre positiva) | La carga (positiva o negativa) |
| **Interacción** | Siempre atractiva | Atractiva o repulsiva |
| **Constante** | \(G =\) <span class="nw">\(6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> universal | \(K =\) <span class="nw">\(9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\),</span> depende del medio |
| **Intensidad** | Muy débil | Muy intensa <span class="nw">(\(\sim 10^{39}\)</span> veces en el átomo) |
| **Campo** | \(\vec g = -G\,\dfrac{M}{r^2}\,\vec u_r\) | \(\vec E = K\,\dfrac{Q}{r^2}\,\vec u_r\) |
| **Líneas de campo** | Siempre entrantes | Salen de \(+\) y entran en \(-\) |
| **Potencial** | <span class="nw">\(V = -G\,M/r\),</span> siempre negativo | <span class="nw">\(V = K\,Q/r\),</span> con el signo de \(Q\) |
| **Apantallamiento** | No se puede apantallar | Se apantalla con conductores |

## 2.6 Cómo resolver un problema de campo eléctrico

{{< margen error >}}No pasar las cargas a culombios: 1 µC = \(10^{-6}\) C, 1 nC = \(10^{-9}\) C, 1 mC = \(10^{-3}\) C.{{< /margen >}}

**Dos cargas y un punto.**

- Esquema con coordenadas, distancias y los vectores en su sentido (según el signo de cada carga).
- Campo y fuerza: módulos con <span class="nw">\(|Q|\),</span> componentes según el esquema, suma vectorial.
- Potencial y energía potencial: con el signo de las cargas, suma algebraica.
- Trabajo del campo: <span class="nw">\(W_{A\to B} = q\,(V_A - V_B)\).</span> Interpreta el signo: si es positivo, el movimiento es espontáneo.

**Cargas que se mueven.**

- Si solo actúa la fuerza eléctrica, conservación de la energía: <span class="nw">\(\Delta E_c = q\,(V_A - V_B)\).</span>
- En un campo uniforme: <span class="nw">\(F = |q|\,E\),</span> \(a = F/m\) y cinemática (MRUA o tiro horizontal). El trabajo es \(W = q\,E\,d\) en la dirección del campo.

**Cuestiones sobre campo y potencial nulos.** Dibuja los dos vectores en cada zona de la recta (a la izquierda, entre las cargas y a la derecha) y mira dónde pueden tener sentidos opuestos. Para el potencial, mira dónde los dos sumandos tienen signo contrario.

## Así lo pregunta la PAU {.pau}

Cinco de los 21 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, <span class="nw">\(K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\),</span> \(e = 1{,}6\cdot 10^{-19}\) C y \(m_e = 9{,}1\cdot 10^{-31}\) kg. Inténtalos antes de abrir la solución.

{{< pau n="3" ref="Julio 2025 · Suplente 2" apartado="Bloque B, apartado a)" >}}
Dos cargas de valores \(+q\) y \(-4q\) se encuentran separadas una distancia <span class="nw">\(d\).</span> *i)* Explique, con ayuda de un esquema, si puede ser nulo el campo eléctrico en algún punto de la línea que pasa por ambas cargas. *ii)* En caso afirmativo, determine su posición en función de la distancia <span class="nw">\(d\).</span>
<!-- solucion -->
*i)* Sí, fuera del segmento, del lado de \(+q\) (la carga menor): entre las cargas los dos campos apuntan hacia \(-4q\) y no pueden anularse. *ii)* Con \(x\) la distancia a <span class="nw">\(+q\):</span> <span class="nw">\(q/x^2 = 4q/(x + d)^2\),</span> de donde \(x + d = 2x\) y <span class="nw">\(x = d\).</span> El punto está a una distancia \(d\) de \(+q\) y \(2d\) de <span class="nw">\(-4q\).</span>
{{< /pau >}}

{{< pau n="9" ref="Junio 2023 · Titular" apartado="Bloque B, ejercicio B1 a)" >}}
En una región del espacio hay un campo eléctrico uniforme. Una carga eléctrica negativa entra en dicha región con una velocidad <span class="nw">\(\vec v\),</span> en la misma dirección y sentido del campo, deteniéndose tras recorrer una distancia <span class="nw">\(d\).</span> Razone si es positivo, negativo o nulo el valor de: *i)* el trabajo realizado por el campo eléctrico; *ii)* la variación de la energía cinética, potencial y mecánica.
<!-- solucion -->
Sobre la carga negativa la fuerza es opuesta al campo, y por tanto al movimiento. *i)* Trabajo negativo. *ii)* \(\Delta E_c = W < 0\) (se frena); \(\Delta E_p = -W > 0\); <span class="nw">\(\Delta E_m = 0\),</span> porque solo trabaja la fuerza eléctrica, que es conservativa.
{{< /pau >}}

{{< pau n="11" ref="Julio 2026 · Titular" apartado="Bloque B, apartado b2)" >}}
Dos cargas iguales \(q_1 = q_2 = +2\) µC se sitúan en los puntos A(2, 0) y B(0, 3) m, respectivamente. *i)* Haga un esquema y calcule el vector campo eléctrico en el punto C(2, 3) m. *ii)* Calcule el potencial eléctrico en el punto medio entre las cargas.
<!-- solucion -->
*i)* A está 3 m por debajo de C y crea 2000 N/C hacia arriba; B está 2 m a la izquierda y crea 4500 N/C hacia la derecha: \(\vec E = 4500\,\vec i + 2000\,\vec j\) N/C. *ii)* El punto medio está a \(\sqrt{13}/2 = 1{,}80\) m de cada carga: \(V = 2\,K\,q/r = 2{,}00\cdot 10^{4}\) V.
{{< /pau >}}

{{< pau n="13" ref="Junio 2025 · Titular" apartado="Bloque B, apartado b2)" >}}
Dos cargas puntuales de \(+10^{-6}\) C y \(-10^{-6}\) C se encuentran colocadas en las posiciones A(0, −4) m y B(0, 4) m, respectivamente. *i)* Calcule el potencial en las posiciones C(6, 0) m y D(0, 8) m. *ii)* Determine el trabajo realizado por el campo al trasladar una carga de \(+4\cdot 10^{-4}\) C desde el punto C al D. Interprete el signo del trabajo. Justifique todas sus respuestas.
<!-- solucion -->
*i)* C está a la misma distancia de las dos cargas, iguales y opuestas: <span class="nw">\(V_C = 0\).</span> D está a 12 m de A y a 4 m de B: \(V_D = 9\cdot 10^{9}\cdot 10^{-6}\,(1/12 - 1/4) = -1500\) V. *ii)* \(W = q\,(V_C - V_D) = 0{,}60\) J: positivo, el movimiento es espontáneo (una carga positiva va hacia potenciales menores).
{{< /pau >}}

{{< pau n="18" ref="Julio 2024 · Reserva" apartado="Bloque B, ejercicio B2 b)" datos="g = 9{,}8\ \mathrm{m\,s^{-2}}" >}}
El campo eléctrico sobre la superficie de la Tierra es aproximadamente de 100 N·C⁻¹ y dirigido verticalmente hacia abajo. *i)* Determine el signo y el valor de la carga de una partícula de 5 g de masa para que permanezca suspendida en equilibrio. Realice una representación gráfica de las fuerzas que actúan sobre la partícula. *ii)* Si se duplica el valor de la carga, ¿qué velocidad tendría tras ascender 10 cm partiendo del reposo?
<!-- solucion -->
*i)* La fuerza eléctrica tiene que ir hacia arriba, contra el campo: la carga es negativa. <span class="nw">\(|q|\,E = m\,g\),</span> así que \(q = -4{,}9\cdot 10^{-4}\) C. *ii)* Con el doble de carga, la fuerza neta hacia arriba es \(2mg - mg = mg\) y <span class="nw">\(a = g\):</span> \(v = \sqrt{2\,g\,h} = 1{,}40\) m/s.
{{< /pau >}}

Los 21 ejercicios de la PAU, 16 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Fuerza y campo (vectores)**

\(\vec F = K\dfrac{Q q}{r^2}\,\vec u_r\)&emsp;\(\vec E = K\dfrac{Q}{r^2}\,\vec u_r\)&emsp;\(\vec F = q\vec E\)

\(K = 9\cdot 10^{9}\ \mathrm{N\,m^2\,C^{-2}}\)&emsp;\(e = 1{,}6\cdot 10^{-19}\) C

Líneas: salen de <span class="nw">\(+\),</span> entran en \(-\)

Superposición: suma por componentes

Campo nulo: mismo signo, entre las cargas; signo contrario, fuera, junto a la menor

**Energía y potencial (escalares, con signo)**

\(E_p = K\dfrac{Q q}{r}\)&emsp;\(V = K\dfrac{Q}{r}\)&emsp;\(V = V_1 + V_2\)

\(W_{A\to B} = q\,(V_A - V_B) = -\Delta E_p\)

<span class="nw">\(E = -\dfrac{dV}{dx}\);</span> uniforme: \(\Delta V = -E\,\Delta x\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Conservación de la energía</p><p>\(\tfrac12 m v_A^2 + q V_A = \tfrac12 m v_B^2 + q V_B\)<br>Campo uniforme: \(a = |q|\,E/m\)</p></div>

<span class="nw">\(v_0 \parallel \vec E\):</span> MRUA&emsp;<span class="nw">\(v_0 \perp \vec E\):</span> parábola

1 eV = \(1{,}6\cdot 10^{-19}\) J

**Ideas que suelen preguntar**

- Cargas iguales: campo nulo en el punto medio; potencial nunca nulo.
- Cargas opuestas iguales: campo nunca nulo; potencial nulo en la mediatriz.
- Sobre una equipotencial no se hace trabajo.
- Las cargas \(+\) van hacia menor <span class="nw">\(V\);</span> las <span class="nw">\(-\),</span> hacia mayor <span class="nw">\(V\).</span>
- La fuerza sobre una carga negativa es opuesta al campo.
{{< /resumen >}}
