---
title: "Tema 1: Campo gravitatorio"
description: "Tema 1 de Física de 2º de Bachillerato: de los epiciclos a Newton, leyes de Kepler y momento angular, ley de gravitación universal, campo y potencial gravitatorio, satélites, velocidad de escape y cómo lo pregunta la PAU de Andalucía."
summary: "Kepler y momento angular, gravitación universal, campo y potencial, satélites y velocidad de escape, con ejercicios de la PAU."
date: 2026-11-29
weight: 10
tema: 1
materia: ["fisica"]
pdf: "apuntes-campo-gravitatorio.pdf"
paginas: 20
tags: ["gravitación", "leyes de Kepler", "momento angular", "satélites", "velocidad de escape"]
draft: false
showTableOfContents: false          # el índice está en la apertura
showTaxonomies: true
apertura:
  etiqueta: "Bloque A de la PAU"
  pregunta: "¿Por qué la misma fuerza que hace caer una manzana mantiene a la Luna dando vueltas sin caer nunca?"
  texto: "Newton se atrevió a pensar que la física del cielo y la de la Tierra son la misma. Con una sola ley explicó las órbitas que Kepler había descrito, el peso de los cuerpos y las mareas. Hoy la usamos para poner satélites en órbita."
  figura: "apertura.svg"
  figura_alt: "Órbita elíptica de un planeta con el Sol en uno de los focos. Dos sectores coloreados, uno estrecho y largo junto al afelio y otro ancho y corto junto al perihelio, tienen la misma área; la velocidad en el perihelio es mucho mayor que en el afelio."
  figura_pie: "Segunda ley de Kepler: en tiempos iguales, el radio vector barre áreas iguales. El planeta va más rápido cerca del Sol."
  cita:
    texto: "Hasta aquí he explicado los fenómenos de los cielos y de nuestro mar mediante la fuerza de la gravedad, pero aún no he asignado la causa de la gravedad."
    autor: "Isaac Newton"
    obra: "*Principia*, Escolio general, 1713"
  pau:
    n: 38
    de: 39
    texto: "exámenes de Andalucía desde 2020 traen al menos un apartado de este tema. Es el tema más preguntado del bloque A."
---

{{< katex >}}

## 1.1 De los epiciclos a la gravitación

Durante casi catorce siglos se aceptó el modelo de Ptolomeo: la Tierra inmóvil en el centro y los planetas girando en círculos sobre otros círculos, los *epiciclos*. Con ellos explicaba el *movimiento retrógrado*: visto desde la Tierra, cada cierto tiempo un planeta parece frenarse, retroceder durante unas semanas y volver a avanzar. El modelo funcionaba para predecir posiciones, pero cada vez necesitaba más círculos para ajustarse a lo que se observaba.

{{< margen >}}Copérnico publicó su modelo en 1543, el año de su muerte. Su sistema heliocéntrico seguía usando órbitas circulares y epiciclos.{{< /margen >}}

En 1543 Copérnico propuso poner el Sol en el centro. El movimiento retrógrado se explicaba entonces sin epiciclos: es un efecto de perspectiva que se ve cuando la Tierra adelanta a un planeta exterior, o cuando un planeta interior la adelanta a ella. Tycho Brahe, sin telescopio, midió durante veinte años las posiciones de los planetas con una precisión desconocida hasta entonces. Con esos datos, Kepler descubrió que las órbitas no son círculos sino elipses. Galileo, con el telescopio, vio lunas girando alrededor de Júpiter y observó que Venus tiene fases completas, como la Luna: eso es imposible si Venus gira alrededor de la Tierra, y el modelo de Ptolomeo quedó descartado.

{{< margen >}}Kepler *describió* cómo se mueven los planetas; Newton explicó *por qué* se mueven así.{{< /margen >}}

Faltaba explicar la causa. En 1687 Newton la encontró: la misma fuerza que hace caer los cuerpos en la Tierra mantiene a la Luna en su órbita y a los planetas alrededor del Sol. Las leyes de Kepler pasaron a ser consecuencias de una única ley, la de gravitación universal. Un siglo después, Cavendish midió en el laboratorio la constante \(G\) que aparece en ella.

{{< figura src="linea-tiempo.svg" clase="ancha" alt="Línea del tiempo: 150, Ptolomeo, el Almagesto con la Tierra en el centro; 1543, Copérnico, el Sol en el centro; 1601, Tycho Brahe, observaciones muy precisas; 1609, Kepler, órbitas elípticas; 1610, Galileo, lunas de Júpiter; 1687, Newton, gravitación universal; 1798, Cavendish mide G." pie="Dos mil años de astronomía hasta la ley de gravitación. Las fechas corresponden a la publicación de cada obra o al descubrimiento." >}}

## 1.2 Leyes de Kepler y momento angular

### Las tres leyes de Kepler

Kepler dedujo sus leyes de las observaciones de Tycho Brahe. Describen el movimiento de los planetas alrededor del Sol, pero valen para cualquier cuerpo que gire alrededor de otro por la gravedad: la Luna alrededor de la Tierra o un satélite artificial.

- **Primera ley (de las órbitas).** Los planetas describen órbitas elípticas, con el Sol en uno de sus focos.
- **Segunda ley (de las áreas).** El radio vector que une el Sol con un planeta barre áreas iguales en tiempos iguales.
- **Tercera ley (de los periodos).** El cuadrado del periodo es proporcional al cubo del semieje mayor de la órbita: <span class="nw">\(T^2 = K\,a^3\),</span> con la misma constante \(K\) para todos los planetas.

{{< figura src="elipse.svg" alt="Órbita elíptica con el Sol en un foco y el otro foco vacío. P es el perihelio y A el afelio; se marcan el semieje mayor a, el semieje menor b y las distancias rP y rA al Sol. Dos áreas coloreadas se barren en el mismo tiempo." ancho="400" pie="Órbita elíptica. P es el perihelio (punto más cercano al Sol) y A el afelio (el más lejano); \(a\) es el semieje mayor. Las dos áreas coloreadas se barren en el mismo tiempo." >}}

{{< margen >}}Las órbitas de los planetas son elipses casi circulares: la de la Tierra se aparta del círculo menos de un 2 %. Por eso en los problemas se tratan como circunferencias, con <span class="nw">\(a = r\).</span>{{< /margen >}}

Consecuencia de la segunda ley: cerca del Sol el radio vector es corto, así que el planeta tiene que recorrer más arco en el mismo tiempo. El planeta va **más rápido en el perihelio** y más despacio en el afelio.

### Momento angular de una partícula

{{< margen nota "Producto vectorial" >}}<span class="nw">\(|\vec r\times\vec v| = r\,v\operatorname{sen}\theta\).</span> La dirección es perpendicular al plano de \(\vec r\) y <span class="nw">\(\vec v\);</span> el sentido, el de la regla de la mano derecha.{{< /margen >}}

El momento angular de una partícula de masa \(m\) respecto a un punto O es el producto vectorial de su vector de posición por su cantidad de movimiento:

{{< formula >}}\vec L = \vec r\times m\,\vec v \qquad L = m\,r\,v\operatorname{sen}\theta{{< /formula >}}

donde \(\theta\) es el ángulo entre \(\vec r\) y <span class="nw">\(\vec v\).</span> Se mide en kg·m²·s⁻¹. En una órbita circular, y en el perihelio y el afelio de una elíptica, \(\vec r\) y \(\vec v\) son perpendiculares: <span class="nw">\(L = m\,r\,v\).</span>

{{< figura src="momento-angular.svg" alt="Una partícula con vector de posición r respecto al punto O y velocidad v, ambos en un plano; el momento angular L es perpendicular a ese plano." ancho="280" pie="El momento angular es perpendicular al plano que forman \(\vec r\) y \(\vec v\)." >}}

### Fuerzas centrales y conservación del momento angular

{{< margen >}}Momento de una fuerza: <span class="nw">\(\vec M = \vec r\times\vec F\).</span> Es al giro lo que la fuerza es a la traslación.{{< /margen >}}

El momento angular cambia si sobre la partícula actúa un momento de fuerza: <span class="nw">\(d\vec L/dt = \vec r\times\vec F\).</span> Una **fuerza central** es la que apunta siempre hacia un mismo punto, el centro de fuerzas. Si tomamos O en ese centro, \(\vec r\) y \(\vec F\) son paralelos y su producto vectorial es nulo:

{{< clave "Conservación del momento angular" >}}
Si sobre una partícula solo actúa una fuerza central, su momento angular respecto al centro de fuerzas es constante. La fuerza gravitatoria es central, así que el momento angular de un planeta respecto al Sol se conserva.
{{< /clave >}}

{{< margen pau >}}Relacionar las velocidades en el perihelio y el afelio: P4. El momento angular de un satélite: P16.{{< /margen >}}

Que \(\vec L\) sea constante tiene tres consecuencias:

- **Dirección constante:** \(\vec r\) y \(\vec v\) están siempre en el mismo plano. La órbita es plana.
- **Módulo constante:** en el perihelio y el afelio, <span class="nw">\(m\,r_P\,v_P = m\,r_A\,v_A\),</span> es decir, <span class="nw">\(r_P\,v_P = r_A\,v_A\).</span> Como \(r_P < r_A\), la velocidad es mayor en el perihelio.
- **Segunda ley de Kepler:** el área que barre el radio vector por unidad de tiempo vale \(L/(2m)\). Si \(L\) es constante, se barren áreas iguales en tiempos iguales.

{{< resuelto "1.1" "El cometa Halley" >}}
El cometa Halley pasa por el perihelio a \(8{,}8\cdot 10^{10}\ \mathrm{m}\) del Sol con una velocidad de 54,5 km/s. Su afelio está a <span class="nw">\(5{,}25\cdot 10^{12}\ \mathrm{m}\).</span> ¿Qué velocidad lleva en el afelio?
<!-- resolucion -->
La fuerza gravitatoria es central: el momento angular del cometa se conserva. En el perihelio y el afelio, <span class="nw">\(\vec r\perp\vec v\):</span>

\[
v_A = \frac{r_P\,v_P}{r_A} = \frac{8{,}8\cdot 10^{10}\cdot 54{,}5}{5{,}25\cdot 10^{12}} = 0{,}914\ \mathrm{km/s}
\]

Va unas 60 veces más despacio que en el perihelio. Su periodo es de unos 76 años.
{{< /resuelto >}}

## 1.3 La ley de gravitación universal

{{< margen nota "Constante de gravitación" >}}<span class="nw">\(G = 6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\).</span> Es tan pequeña que la atracción entre objetos cotidianos es imperceptible.{{< /margen >}}

Dos cuerpos cualesquiera se atraen con una fuerza proporcional al producto de sus masas e inversamente proporcional al cuadrado de la distancia que los separa:

{{< formula >}}F = G\,\frac{M\,m}{r^2} \qquad \vec F = -\,G\,\frac{M\,m}{r^2}\,\vec u_r{{< /formula >}}

En la forma vectorial, \(\vec u_r\) es un vector unitario dirigido desde la masa que ejerce la fuerza hacia la que la recibe; el signo menos indica que la fuerza es de atracción.

{{< figura src="fuerza-gravitatoria.svg" alt="Dos masas, M y m, separadas una distancia r; cada una atrae a la otra con una fuerza del mismo módulo y sentido contrario." ancho="330" pie="Cada masa atrae a la otra con una fuerza del mismo módulo y sentido contrario (tercera ley de Newton)." >}}

### Características de la fuerza gravitatoria

{{< margen error >}}Decir que la fuerza es proporcional a la distancia o a su cuadrado. Es *inversamente* proporcional al cuadrado: a doble distancia, cuatro veces menos.{{< /margen >}}
{{< margen pau >}}Las características de la fuerza gravitatoria se preguntan como cuestión: P3.{{< /margen >}}

- Es siempre **atractiva**.
- Es **central**: está dirigida a lo largo de la línea que une las dos masas.
- Es una fuerza **a distancia** y de alcance infinito, aunque disminuye con el cuadrado de la distancia.
- Es **conservativa**: su trabajo no depende del camino (apartado 1.5).
- Es la más débil de las interacciones fundamentales, pero domina a gran escala porque las masas siempre se suman.

### Varias masas: principio de superposición

La fuerza que varias masas ejercen sobre una masa \(m\) es la suma *vectorial* de las fuerzas que cada una ejercería por separado: \(\vec F = \vec F_1 + \vec F_2 + \dots\) Cada fuerza se calcula como si las demás no existieran y después se suman por componentes. En la PAU aparecen, como mucho, dos masas que actúan sobre una tercera.

## 1.4 El campo gravitatorio

{{< margen >}}El campo es la manera de explicar la acción a distancia: la masa \(M\) modifica el espacio que la rodea, y cualquier otra masa que llegue allí nota una fuerza.{{< /margen >}}

Una masa \(M\) crea a su alrededor un **campo gravitatorio**. La **intensidad del campo** en un punto es la fuerza que actuaría sobre la unidad de masa colocada en él:

{{< formula >}}\vec g = \frac{\vec F}{m} = -\,G\,\frac{M}{r^2}\,\vec u_r \qquad g = G\,\frac{M}{r^2}{{< /formula >}}

Se mide en N/kg, que es lo mismo que m/s². Conocido el campo, la fuerza sobre cualquier masa \(m\) es <span class="nw">\(\vec F = m\,\vec g\).</span>

### Líneas de campo

{{< margen error >}}Dibujar las líneas de campo saliendo de la masa. El campo gravitatorio apunta *hacia* la masa que lo crea: las líneas son entrantes.{{< /margen >}}

El campo se representa con líneas tangentes en cada punto al vector <span class="nw">\(\vec g\).</span> Para una masa puntual son rectas radiales dirigidas hacia la masa. Están más juntas donde el campo es más intenso y nunca se cortan: en cada punto el campo tiene un único valor.

{{< figura src="lineas-campo.svg" alt="Una masa puntual M con líneas de campo radiales que apuntan hacia ella y circunferencias concéntricas discontinuas, las superficies equipotenciales." ancho="330" pie="Líneas de campo (radiales y entrantes) y superficies equipotenciales (esferas centradas en la masa) de una masa puntual. Las líneas cortan perpendicularmente a las equipotenciales." >}}

### Campo creado por varias masas

{{< margen >}}La PAU pide casi siempre «apoyándose en un esquema» o «represente el campo». El dibujo con los vectores bien orientados puntúa.{{< /margen >}}
{{< margen pau >}}Campo de dos masas en un punto: P10, P12 y P14. Es el problema más repetido del bloque A.{{< /margen >}}

Como la fuerza, el campo cumple el principio de superposición: \(\vec g = \vec g_1 + \vec g_2 + \dots\) El procedimiento siempre es el mismo:

1. Esquema con las masas, el punto y los vectores \(\vec g_1\) y <span class="nw">\(\vec g_2\),</span> cada uno apuntando hacia su masa.
2. Distancia de cada masa al punto y módulo de cada campo, <span class="nw">\(g_i = G\,M_i/r_i^2\).</span>
3. Componentes de cada vector (con los cosenos y senos que da la geometría del esquema).
4. Suma de las componentes y, si se pide, módulo y dirección del campo total.

{{< figura src="superposicion.svg" alt="Dos masas iguales en A(0,0) y B(6,0) y el punto P(3,4). Desde P salen el campo de A, hacia A, y el de B, hacia B; su suma, el campo total, apunta verticalmente hacia abajo." ancho="290" pie="Ejemplo 1.3. Por simetría, las componentes horizontales se anulan y el campo total apunta hacia abajo." >}}

{{< resuelto "1.3" "Campo de dos masas en un punto" >}}
Dos masas de 5 kg están en A(0, 0) m y B(6, 0) m. Calcula el campo gravitatorio en P(3, 4) m.
<!-- resolucion -->
Busca la simetría antes de calcular: ahorra la mitad del trabajo. Las dos masas están a la misma distancia de P, <span class="nw">\(r = \sqrt{3^2 + 4^2} = 5\ \mathrm{m}\).</span> Cada campo vale

\[
\begin{aligned}
g_A = g_B &= G\,\frac{M}{r^2} = 6{,}67\cdot 10^{-11}\cdot\frac{5}{25}\\
&= 1{,}334\cdot 10^{-11}\ \mathrm{N/kg}
\end{aligned}
\]

Las componentes \(x\) son iguales y opuestas. Las componentes \(y\) apuntan hacia abajo y valen <span class="nw">\(g\cos\varphi\),</span> con <span class="nw">\(\cos\varphi = 4/5\):</span>

\[
\begin{aligned}
\vec g &= -\,2\cdot 1{,}334\cdot 10^{-11}\cdot\tfrac45\;\vec j\\
&= -2{,}13\cdot 10^{-11}\,\vec j\ \ \mathrm{N/kg}
\end{aligned}
\]
{{< /resuelto >}}

### Punto de campo nulo entre dos masas

{{< margen >}}En la recta que une dos masas, el campo solo puede anularse *entre* ellas, porque fuera de ese segmento los dos campos apuntan en el mismo sentido.{{< /margen >}}

Entre dos masas, sus campos tienen sentidos opuestos. Existe un punto P en el que tienen el mismo módulo y el campo total es nulo. Si las masas son \(m\) y <span class="nw">\(M = n\,m\),</span> separadas una distancia <span class="nw">\(d\),</span> y P está a una distancia \(x\) de <span class="nw">\(m\):</span>

{{< figura src="campo-nulo.svg" alt="Una masa m a la izquierda y otra M = n m a la derecha, separadas d. En el punto P, a una distancia x de m, los campos de las dos masas son iguales y opuestos." ancho="400" pie="Campo nulo: los campos de las dos masas tienen igual módulo y sentidos opuestos." >}}

\[
\begin{aligned}
G\,\frac{m}{x^2} &= G\,\frac{n\,m}{(d - x)^2}\\
(d - x)^2 &= n\,x^2 \;\Longrightarrow\; d - x = \sqrt n\,x
\end{aligned}
\]

{{< formula >}}x = \frac{d}{1 + \sqrt n}{{< /formula >}}

{{< margen pau >}}Punto de campo nulo: P1, P13 y P22 (la nave Orion entre la Tierra y la Luna).{{< /margen >}}

El punto está siempre más cerca de la masa menor. Si \(n\) es un cuadrado perfecto, el cálculo es inmediato: con <span class="nw">\(M = 9\,m\),</span> <span class="nw">\(x = d/4\).</span>

### El campo en la superficie y a una altura

{{< margen pau >}}No se exige deducir la expresión del campo terrestre: basta con aplicar \(g = G\,M/r^2\) con \(r\) medido desde el centro.{{< /margen >}}

Un planeta esférico de masa \(M\) y radio \(R\) crea en el exterior el mismo campo que si toda su masa estuviera en el centro. En la superficie y a una altura <span class="nw">\(h\):</span>

\[
\begin{aligned}
g_0 &= G\,\frac{M}{R^2}\\
g(h) &= G\,\frac{M}{(R + h)^2} = g_0\,\frac{R^2}{(R + h)^2}
\end{aligned}
\]

{{< margen error >}}Usar la altura \(h\) en lugar de la distancia al centro, <span class="nw">\(r = R + h\).</span>{{< /margen >}}

De \(g_0 = G\,M/R^2\) sale una relación muy útil, <span class="nw">\(G\,M = g_0\,R^2\),</span> que permite resolver problemas sin conocer \(G\) ni la masa del planeta.

{{< margen pau >}}Comparar planetas o la Tierra con la Luna: P8 y P21.{{< /margen >}}

**Comparar planetas.** Si un planeta tiene \(k\) veces la masa y \(j\) veces el radio de otro, la gravedad en su superficie es \(k/j^2\) veces la del otro. Se escribe el cociente de las dos expresiones y se simplifica: \(G\) desaparece.

{{< margen >}}En la Estación Espacial, a unos 400 km de altura, la gravedad es casi el 90 % de la de la superficie: <span class="nw">\(g = 9{,}8\cdot(6370/6770)^2 = 8{,}68\ \mathrm{m/s^2}\).</span>{{< /margen >}}

{{< ampliacion "¿Y dentro de la Tierra?" >}}
Si la Tierra fuera una esfera de densidad uniforme, al bajar hacia el centro solo atraería la masa que queda «por debajo», que es proporcional a <span class="nw">\(r^3\).</span> El campo sería <span class="nw">\(g = g_0\,r/R\):</span> crece linealmente desde cero en el centro hasta \(g_0\) en la superficie, y fuera disminuye como <span class="nw">\(1/r^2\).</span>

![Gráfica de g frente a r: una recta desde el origen hasta g0 en r = R y, a partir de ahí, una curva que decrece como 1/r²](g-interior.svg)
{{< /ampliacion >}}

## 1.5 Energía potencial y potencial gravitatorio

### Energía potencial gravitatoria

{{< margen >}}Recuerda del tema 0: <span class="nw">\(W_{\text{cons}}(A\to B) = -\,\Delta E_p\).</span>{{< /margen >}}

La fuerza gravitatoria es conservativa: el trabajo que realiza al llevar una masa \(m\) de A a B solo depende de las distancias \(r_A\) y \(r_B\) al centro de <span class="nw">\(M\).</span> Tiene asociada una energía potencial:

{{< formula >}}E_p = -\,G\,\frac{M\,m}{r}{{< /formula >}}

{{< margen error >}}Usar \(E_p = m\,g\,h\) con satélites. Esa expresión solo vale cerca de la superficie, donde \(g\) es constante.{{< /margen >}}

El origen <span class="nw">(\(E_p = 0\))</span> está en el infinito. Por eso la energía potencial gravitatoria es **siempre negativa**: para separar las dos masas hasta el infinito hay que aportar energía. Al acercarse las masas, \(E_p\) se hace más negativa (disminuye); al alejarse, aumenta hacia cero.

**Relación con <span class="nw">\(m\,g\,h\).</span>** Cerca de la superficie, para una altura \(h\) mucho menor que <span class="nw">\(R\),</span> la diferencia de energía potencial entre la superficie y la altura \(h\) es <span class="nw">\(\Delta E_p \approx m\,g_0\,h\).</span> La expresión del tema 0 es un caso particular de esta.

### Potencial gravitatorio

El **potencial gravitatorio** en un punto es la energía potencial que tendría la unidad de masa colocada en él:

{{< formula >}}V = \frac{E_p}{m} = -\,G\,\frac{M}{r}{{< /formula >}}

Se mide en J/kg. Es una magnitud **escalar**: el potencial de varias masas es la suma algebraica de los potenciales de cada una, sin vectores ni componentes:

\[
V = V_1 + V_2 = -\,G\left(\frac{M_1}{r_1} + \frac{M_2}{r_2}\right)
\]

{{< margen pau >}}El potencial nunca se anula a distancia finita: cuestiones P1 y P2.{{< /margen >}}

Como todos los sumandos son negativos, el potencial creado por masas **no se anula en ningún punto** a distancia finita. Fíjate en la diferencia con el campo: entre dos masas hay un punto de campo nulo, pero el potencial allí es negativo.

{{< figura src="potencial.svg" alt="Gráfica del potencial V frente a la distancia r al centro de un planeta de radio R: vale menos G M partido por R en la superficie y crece hacia cero sin llegar a alcanzarlo." ancho="330" pie="Potencial de un planeta frente a la distancia al centro. Es negativo y tiende a cero en el infinito." >}}

### Trabajo y diferencia de potencial

{{< margen nota "Signo del trabajo" >}}Si \(m\) se acerca a \(M\) por sí sola, el campo hace trabajo positivo y \(E_p\) disminuye. Para alejarla hay que hacer trabajo desde fuera.{{< /margen >}}

El trabajo que realiza el campo al llevar una masa \(m\) de A a B es

{{< formula >}}W_{A\to B} = -\,\Delta E_p = m\,(V_A - V_B){{< /formula >}}

El trabajo que tiene que hacer un agente externo para llevarla, sin cambiar su energía cinética, es el opuesto.

### Superficies equipotenciales y relación campo-potencial

{{< margen >}}Dos superficies equipotenciales no pueden cortarse: en el punto de corte habría dos valores del potencial.{{< /margen >}}

Los puntos con el mismo potencial forman **superficies equipotenciales**. Para una masa puntual son esferas centradas en ella (figura del apartado 1.4). Mover una masa sobre una equipotencial no cuesta trabajo, porque <span class="nw">\(\Delta V = 0\),</span> y por eso las líneas de campo las cortan perpendicularmente.

En una dimensión, el campo y el potencial están relacionados por <span class="nw">\(g = -\,dV/dr\):</span> el campo apunta hacia donde el potencial disminuye. Si en dos puntos el potencial es el mismo, no podemos concluir nada sobre el campo: hay que mirar cómo varía \(V\) alrededor.

{{< resuelto "1.5" "Potencial y trabajo con dos masas" >}}
Para las dos masas de 5 kg del ejemplo 1.3, calcula el potencial en P(3, 4) m y el trabajo que hace el campo cuando una masa de 1 kg llega desde el infinito hasta P.
<!-- resolucion -->
Cada masa está a 5 m de P. El potencial es la suma de los dos:

\[
V_P = -\,G\,\frac{5}{5} - G\,\frac{5}{5} = -1{,}33\cdot 10^{-10}\ \mathrm{J/kg}
\]

Trabajo del campo, con <span class="nw">\(V_\infty = 0\):</span>

\[
W_{\infty\to P} = m\,(V_\infty - V_P) = 1{,}33\cdot 10^{-10}\ \mathrm{J}
\]

Es positivo: la masa se acerca sola, atraída por las otras dos.
{{< /resuelto >}}

## 1.6 Satélites y órbitas

### Velocidad orbital y periodo

Un satélite de masa \(m\) en órbita circular de radio \(r\) alrededor de un planeta de masa \(M\) solo está sometido a la fuerza gravitatoria, que actúa como fuerza centrípeta:

{{< figura src="orbita.svg" alt="Un satélite en una órbita circular de radio r = R + h alrededor de un planeta de radio R. La fuerza gravitatoria apunta al centro y la velocidad es tangente a la órbita." ancho="270" pie="Satélite en órbita circular. La fuerza gravitatoria apunta al centro y la velocidad es tangente a la órbita." >}}

\[
G\,\frac{M\,m}{r^2} = m\,\frac{v^2}{r}
\;\Longrightarrow\;
\boxed{v = \sqrt{\frac{G\,M}{r}}}
\]

{{< margen error >}}Creer que un satélite más masivo necesita más velocidad. La masa del satélite se simplifica: la velocidad orbital solo depende de \(M\) y de <span class="nw">\(r\).</span>{{< /margen >}}

La velocidad orbital no depende de la masa del satélite y es menor cuanto más alejada está la órbita. Como en un movimiento circular uniforme <span class="nw">\(v = 2\pi r/T\):</span>

\[
\frac{2\pi r}{T} = \sqrt{\frac{G\,M}{r}}
\;\Longrightarrow\;
T^2 = \frac{4\pi^2}{G\,M}\,r^3
\]

{{< margen >}}Es la tercera ley de Kepler con el valor de la constante: <span class="nw">\(K = 4\pi^2/(G\,M)\).</span> Depende de la masa del cuerpo central.{{< /margen >}}
{{< margen pau >}}Tercera ley de Kepler: P5. Radio y velocidad a partir del periodo: P16 y P18.{{< /margen >}}

Es la **tercera ley de Kepler**, ahora deducida. Para dos satélites del mismo planeta, <span class="nw">\(T_1^2/T_2^2 = r_1^3/r_2^3\).</span>

### Satélites geoestacionarios

{{< margen >}}Con el día sidéreo, 23 h 56 min, que es el periodo real de rotación, sale \(r = 42\,200\) km. En la PAU se usa \(T = 24\) h.{{< /margen >}}

Un satélite **geoestacionario** está siempre sobre el mismo punto del ecuador. Para eso tiene que girar en el plano del ecuador, en el mismo sentido que la Tierra y con su mismo periodo, un día. Con \(T = 24\) h:

\[
\begin{aligned}
r &= \sqrt[3]{\frac{G\,M_T\,T^2}{4\pi^2}} = 4{,}23\cdot 10^{7}\ \mathrm{m}\\
h &= r - R_T \approx 35\,900\ \mathrm{km}
\end{aligned}
\]

Todos los geoestacionarios están a la misma altura. Se usan para comunicaciones y meteorología. Según su altura, las órbitas de los satélites terrestres se clasifican así; fíjate en cómo crece el periodo con la altura, como dice la tercera ley de Kepler.

{{< margen pau >}}Una órbita estacionaria alrededor de Júpiter: P17.{{< /margen >}}

| Órbita | Altura | Periodo | Usos |
| :--- | :--- | :--- | :--- |
| **Baja** (LEO) | 200–2000 km | 1,5–2 h | Observación de la Tierra, Estación Espacial Internacional (unos 400 km), internet por satélite |
| **Media** (MEO) | 2000–35 000 km | 2–24 h | Navegación: GPS (unos 20 200 km) y Galileo (unos 23 200 km) |
| **Geoestacionaria** (GEO) | 35 900 km | 24 h | Comunicaciones, televisión, meteorología (Meteosat) |

### La energía de un satélite

{{< margen >}}\(E_c = -\,\tfrac12 E_p\) y <span class="nw">\(E_m = \tfrac12 E_p = -\,E_c\),</span> para cualquier órbita circular.{{< /margen >}}

De \(v^2 = G\,M/r\) se obtiene la energía cinética del satélite, y con ella su energía mecánica:

\[
\begin{aligned}
E_c &= \tfrac12\,m\,v^2 = \frac{G\,M\,m}{2\,r} \qquad E_p = -\,\frac{G\,M\,m}{r}\\
E_m &= E_c + E_p = -\,\frac{G\,M\,m}{2\,r}
\end{aligned}
\]

La energía mecánica es negativa: el satélite está *ligado* al planeta. Al aumentar el radio de la órbita, \(E_c\) disminuye, \(E_p\) aumenta y \(E_m\) aumenta (se hace menos negativa).

{{< figura src="energias-satelite.svg" alt="Gráfica de las energías de un satélite frente al radio de la órbita: la cinética es positiva y disminuye; la potencial y la mecánica son negativas y crecen hacia cero; la mecánica es la mitad de la potencial." ancho="290" pie="Energías de un satélite en órbita circular frente al radio. \(E_c\) disminuye al alejarse; \(E_p\) y \(E_m\) aumentan hacia cero." >}}

{{< margen error >}}Calcular la energía para poner un satélite en órbita como la diferencia de energía potencial. El satélite también tiene que ganar la energía cinética de la órbita: hay que usar <span class="nw">\(E_m\).</span>{{< /margen >}}
{{< margen pau >}}Energía de un satélite en su órbita: P6 y P15.{{< /margen >}}

**Poner un satélite en órbita o cambiarlo de órbita.** La energía que hay que aportar es la diferencia de energía mecánica entre el estado final y el inicial. Desde la superficie (sin contar la rotación de la Tierra) hasta una órbita de radio <span class="nw">\(r\),</span> se llama **energía de satelización**:

\[
\begin{aligned}
E_s &= -\,\frac{G\,M\,m}{2\,r} + \frac{G\,M\,m}{R}\\
&= G\,M\,m\left(\frac{1}{R} - \frac{1}{2\,r}\right)
\end{aligned}
\]

Y para pasar de una órbita \(r_1\) a otra \(r_2\) más alejada: <span class="nw">\(\Delta E = \dfrac{G\,M\,m}{2}\left(\dfrac{1}{r_1} - \dfrac{1}{r_2}\right)\).</span>

### Velocidad de escape

{{< margen >}}Para la Tierra, \(v_e = 11{,}2\) km/s. No depende de la masa del cuerpo que se lanza ni de la dirección de lanzamiento.{{< /margen >}}

La **velocidad de escape** es la velocidad mínima que hay que dar a un cuerpo para que se aleje indefinidamente del planeta: que llegue al infinito con velocidad nula. Con la energía mecánica, desde la superficie:

\[
\begin{aligned}
\tfrac12\,m\,v_e^2 - G\,\frac{M\,m}{R} &= 0\\
v_e &= \boxed{\sqrt{\frac{2\,G\,M}{R}} = \sqrt{2\,g_0\,R}}
\end{aligned}
\]

{{< margen pau >}}Velocidad de escape: P8, P18, P19, P20 y P21. Relación con la velocidad orbital: P7.{{< /margen >}}

Desde una órbita de radio <span class="nw">\(r\),</span> la velocidad de escape es <span class="nw">\(\sqrt{2\,G\,M/r}\),</span> que es \(\sqrt2\) veces la velocidad orbital: <span class="nw">\(v_e = \sqrt2\;v_{\text{órbita}}\).</span>

{{< resuelto "1.6" "Un satélite de navegación" >}}
Un satélite de 1000 kg da dos vueltas a la Tierra cada día. Calcula el radio de la órbita, su velocidad y su energía mecánica. Datos: <span class="nw">\(G = 6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> <span class="nw">\(M_T = 5{,}98\cdot 10^{24}\ \mathrm{kg}\).</span>
<!-- resolucion -->
Periodo: <span class="nw">\(T = 12\ \mathrm{h} = 43\,200\ \mathrm{s}\).</span> De la tercera ley de Kepler:

\[
\begin{aligned}
r &= \sqrt[3]{\frac{G\,M_T\,T^2}{4\pi^2}}\\
&= \sqrt[3]{\frac{6{,}67\cdot 10^{-11}\cdot 5{,}98\cdot 10^{24}\cdot 43\,200^2}{4\pi^2}}\\
&= 2{,}66\cdot 10^{7}\ \mathrm{m}
\end{aligned}
\]

\[
\begin{aligned}
v &= \sqrt{\frac{G\,M_T}{r}} = 3{,}87\cdot 10^{3}\ \mathrm{m/s}\\
E_m &= -\,\frac{G\,M_T\,m}{2\,r} = -7{,}49\cdot 10^{9}\ \mathrm{J}
\end{aligned}
\]

Los satélites GPS orbitan con un periodo de unas 12 horas.
{{< /resuelto >}}

{{< ampliacion "¿Por qué flotan los astronautas?" >}}
En la Estación Espacial la gravedad vale 8,7 m/s², pero los astronautas flotan. La estación y todo lo que hay dentro están en caída libre continua: caen hacia la Tierra con la misma aceleración, mientras su velocidad horizontal hace que nunca lleguen al suelo. Como el suelo cae a la vez que ellos, no los empuja y no notan su peso. Es una *ingravidez aparente*: la fuerza gravitatoria sigue ahí, y es justo la que los mantiene en órbita.
{{< /ampliacion >}}

{{< ampliacion "Órbitas abiertas y cerradas" >}}
El signo de la energía mecánica decide el tipo de trayectoria. Si \(E_m < 0\), el cuerpo está ligado y describe una elipse (o una circunferencia). Si \(E_m = 0\), escapa justo con velocidad nula en el infinito: trayectoria parabólica. Si \(E_m > 0\), escapa con velocidad sobrante: trayectoria hiperbólica, como algunos cometas que solo pasan una vez cerca del Sol.
{{< /ampliacion >}}

## 1.7 Cómo resolver un problema de gravitación

Casi todos los problemas del bloque A sobre gravitación son de uno de estos tres tipos.

**Dos masas y un punto.** Campo, fuerza, potencial o trabajo en un punto.

- Esquema con coordenadas, distancias y vectores. El campo y la fuerza son vectores: se suman por componentes.
- El potencial y la energía potencial son escalares: se suman con su signo, sin componentes.
- Trabajo del campo: <span class="nw">\(W_{A\to B} = m\,(V_A - V_B)\).</span> Comprueba el signo: positivo si la masa se acerca a las otras.

{{< margen error >}}Dejar el periodo en horas o la altura en kilómetros. \(T\) en segundos y \(r\) en metros, medido desde el centro.{{< /margen >}}

**Satélites.**

- Punto de partida: <span class="nw">\(F_g = F_c\),</span> de donde salen <span class="nw">\(v\),</span> \(T\) (o <span class="nw">\(r\))</span> y la tercera ley de Kepler.
- Energías: <span class="nw">\(E_c = G M m/(2r)\),</span> <span class="nw">\(E_p = -G M m/r\),</span> <span class="nw">\(E_m = -G M m/(2r)\).</span>
- Energía para lanzar o cambiar de órbita: diferencia de energías mecánicas.

**Comparar planetas o satélites (cuestiones).**

- Escribe la expresión de la magnitud <span class="nw">(\(g\),</span> <span class="nw">\(v_e\),</span> <span class="nw">\(v\),</span> <span class="nw">\(T\)…)</span> para los dos casos.
- Divide una entre otra: \(G\) y lo que sea igual se simplifican.
- Sustituye las relaciones que da el enunciado y razona el resultado.

{{< resuelto "1.8" "Una cuestión de comparación" >}}
Un planeta tiene el doble de masa y el doble de radio que la Tierra. ¿Cómo es la velocidad de escape desde su superficie comparada con la terrestre?
<!-- resolucion -->
\[
\frac{v_{e,P}}{v_{e,T}} = \sqrt{\frac{M_P}{M_T}\cdot\frac{R_T}{R_P}} = \sqrt{2\cdot\tfrac12} = 1
\]

La velocidad de escape es la misma que en la Tierra: el aumento de masa se compensa con el de radio.
{{< /resuelto >}}

## Así lo pregunta la PAU {.pau}

Cinco de los 22 ejercicios de la PAU de Andalucía que trae el PDF, con su número (el mismo de las notas «En la PAU») y la convocatoria. Los enunciados están copiados del examen. Salvo que se indique otra cosa, los datos son <span class="nw">\(G = 6{,}67\cdot 10^{-11}\ \mathrm{N\,m^2\,kg^{-2}}\),</span> \(M_T = 5{,}98\cdot 10^{24}\) kg y \(R_T = 6370\) km. Inténtalos antes de abrir la solución.

{{< pau n="1" ref="Junio 2025 · Titular" apartado="Bloque A, apartado a)" >}}
Considere dos masas puntuales iguales separadas una cierta distancia. Razone la veracidad de las siguientes afirmaciones: *i)* el campo gravitatorio es nulo solamente en el punto medio entre las dos masas; *ii)* el potencial gravitatorio solo se anula a distancia infinita.
<!-- solucion -->
*i)* Verdadero, a distancia finita: entre las masas los dos campos son opuestos, y solo en el punto medio tienen el mismo módulo; fuera del segmento apuntan en el mismo sentido. *ii)* Verdadero: \(V = -G\,m\,(1/r_1 + 1/r_2) < 0\) en todo punto a distancia finita.
{{< /pau >}}

{{< pau n="6" ref="Julio 2026 · Titular" apartado="Bloque A, apartado a2)" >}}
Discuta razonadamente la veracidad de las siguientes afirmaciones. Al aumentar el radio de la órbita de un satélite que gira alrededor de la Tierra: *i)* aumenta su energía cinética; *ii)* aumenta su energía mecánica.
<!-- solucion -->
*i)* Falso: \(E_c = G\,M\,m/(2r)\) disminuye al aumentar <span class="nw">\(r\).</span> *ii)* Verdadero: \(E_m = -G\,M\,m/(2r)\) se hace menos negativa, es decir, aumenta.
{{< /pau >}}

{{< pau n="12" ref="Junio 2026 · Suplente 2" apartado="Bloque A, apartado b1)" >}}
Dos masas puntuales \(m_1 = m_2 = 3\) kg están situadas en los puntos A(0, 2) m y B(0, −2) m. *i)* Represente gráficamente los campos creados por cada masa y el campo total en el punto C(3, 0) m, y calcule el campo gravitatorio total en dicho punto. *ii)* Determine el trabajo realizado por el campo gravitatorio cuando se traslada una tercera masa de 1,5 kg desde el punto C hasta el infinito.
<!-- solucion -->
*i)* Cada masa está a \(r = \sqrt{13}\) m de C y crea \(g = 1{,}54\cdot 10^{-11}\) N/kg. Las componentes \(y\) se anulan por simetría y las \(x\) apuntan hacia el eje Y: \(\vec g = -2{,}56\cdot 10^{-11}\,\vec i\) N/kg. *ii)* \(W = m\,(V_C - V_\infty) = -1{,}66\cdot 10^{-10}\) J: es negativo porque la masa se aleja de las otras dos.
{{< /pau >}}

{{< pau n="15" ref="Junio 2025 · Titular" apartado="Bloque A, apartado b2)" >}}
En los años 60 del siglo pasado, un satélite solía orbitar a \(1{,}6\cdot 10^{4}\) km sobre la superficie de la Tierra. Calcule razonadamente: *i)* la energía potencial de un satélite de 1000 kg en esta órbita; *ii)* la velocidad que lleva el satélite en esa órbita; *iii)* la energía que tiene el satélite en dicha órbita.
<!-- solucion -->
Con \(r = R_T + h = 2{,}24\cdot 10^{7}\) m: *i)* \(E_p = -G\,M_T\,m/r = -1{,}78\cdot 10^{10}\) J. *ii)* \(v = \sqrt{G\,M_T/r} = 4{,}22\cdot 10^{3}\) m/s. *iii)* \(E_m = E_p/2 = -8{,}92\cdot 10^{9}\) J.
{{< /pau >}}

{{< pau n="22" ref="Junio 2023 · Titular" apartado="Bloque A, ejercicio A2 b)" >}}
Recientemente la NASA envió la nave ORION-Artemis a las proximidades de la Luna. Sabiendo que la masa de la Tierra es 81 veces la de la Luna y la distancia entre sus centros es \(3{,}84\cdot 10^{5}\) km: *i)* calcule en qué punto, entre la Tierra y la Luna, la fuerza ejercida por ambos cuerpos sobre la nave es cero; *ii)* determine la energía potencial de la nave en ese punto sabiendo que su masa es de 5000 kg.
<!-- solucion -->
*i)* Con <span class="nw">\(n = 81\),</span> \(x = d/(1 + 9) = 3{,}84\cdot 10^{7}\) m desde el centro de la Luna, es decir, a \(3{,}46\cdot 10^{8}\) m del centro de la Tierra. *ii)* Se suman las dos energías potenciales: \(E_p = -6{,}41\cdot 10^{9}\) J.
{{< /pau >}}

Los 22 ejercicios de la PAU, 18 ejercicios propios y las soluciones de todos están en el PDF del tema.

## Resumen del tema

{{< resumen >}}
**Kepler y momento angular**

Órbitas elípticas · áreas iguales en tiempos iguales · \(T^2 = \dfrac{4\pi^2}{G M}\,r^3\)

<span class="nw">\(\vec L = \vec r\times m\vec v\);</span> fuerza central \(\Rightarrow\) \(\vec L\) constante

\(r_P\,v_P = r_A\,v_A\)

**Fuerza y campo (vectores)**

\(\vec F = -G\dfrac{M m}{r^2}\,\vec u_r\)&emsp;\(\vec g = -G\dfrac{M}{r^2}\,\vec u_r\)

Superposición: suma por componentes

Campo nulo entre \(m\) y <span class="nw">\(n\,m\):</span> \(x = \dfrac{d}{1 + \sqrt n}\)

\(g_0 = G M/R^2\)&emsp;\(G M = g_0 R^2\)

**Energía y potencial (escalares)**

\(E_p = -G\dfrac{M m}{r}\)&emsp;\(V = -G\dfrac{M}{r}\)

\(W_{A\to B} = m\,(V_A - V_B)\)&emsp;\(g = -\dfrac{dV}{dr}\)
<!-- columna -->
<div class="clave"><p class="b-etiqueta b-etiqueta-tinta">Órbita circular</p><p>\(v = \sqrt{G M/r}\)&emsp;\(T = 2\pi\sqrt{r^3/(G M)}\)<br>\(E_c = \dfrac{G M m}{2r}\)&emsp;\(E_p = -\dfrac{G M m}{r}\)&emsp;\(E_m = -\dfrac{G M m}{2r}\)</p></div>

Escape: <span class="nw">\(v_e = \sqrt{2 G M/R}\);</span> desde una órbita, \(v_e = \sqrt2\,v\)

Geoestacionario: \(T = 24\) h, \(h \approx 35\,900\) km

**Ideas que suelen preguntar**

- El potencial de masas nunca se anula; el campo sí, entre dos masas.
- La velocidad orbital no depende de la masa del satélite.
- Al alejarse la órbita: \(E_c\) baja, \(E_p\) y \(E_m\) suben.
- Más rápido en el perihelio que en el afelio.
- Distancias desde el centro: <span class="nw">\(r = R + h\).</span>
{{< /resumen >}}
