#!/usr/bin/env python3
"""Imagen de la tarjeta de un pasatiempo (feature.png, 1200 × 760): un fractal distinto para cada tipo, con el color del curso.

  sopa-letras-…      fractal H, formado por palabras marcadas en la sopa
  crucigrama-…       fractal de Vicsek: una cruz hecha de cruces
  mensaje-oculto-…   conjunto de Cantor: en cada fila se quitan letras y al final queda una palabra
  bingo-…            tamiz de Apolonio: los círculos son las bolas

El tipo y el tema salen del nombre de la carpeta, y el color, del curso (data/cursos.json). En la sopa de letras y el
crucigrama se ve además el dibujo del tema (lupa, gota, matraz…): entre las letras en la sopa y al lado de la cruz en el
crucigrama. El fractal de la sopa se forma con palabras del tema. Los dibujos y las palabras están en dibujos_tema.py.

Uso (desde la carpeta del sitio):
    python tools/imagen_pasatiempo.py content/2eso/actividades/sopa-letras-ciencia-medida
    python tools/imagen_pasatiempo.py --todas        (todos los pasatiempos de la web)
"""
import argparse
import cmath
import math
import pathlib
import random
import sys
from PIL import Image, ImageDraw, ImageFilter
from comun import CURSOS, FONDO, RAIZ, fuente
from dibujos_tema import PALABRAS, silueta

W, H = 1200, 760          # la proporción de las tarjetas del listado (600 × 380)
CY = 360                  # centro del dibujo: algo alto, porque «Novedades» (portada) recorta la parte de abajo
S = 2                     # se dibuja al doble y se reduce, para que los bordes queden suaves
PALETA = ['#38bdf8', '#fbbf24', '#a78bfa', '#2dd4bf', '#f472b6']
BLANCO, TINTA = (248, 250, 252), FONDO
RELLENO = 'AAAAAAEEEEEEEOOOOSSSRRRNNNIIIDDLLCCTTUUMPBGVQHFZJ'   # frecuencias parecidas a las del castellano


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


class Lienzo:
    """Fondo azul marino con un halo suave y formas con transparencia, en coordenadas de 1200 × 760."""

    def __init__(self):
        self.im = Image.new('RGBA', (W * S, H * S), FONDO + (255,))
        v = Image.new('L', (W // 4, H // 4), 0)
        ImageDraw.Draw(v).ellipse((W // 4 * 0.12, H // 4 * 0.05, W // 4 * 0.88, H // 4 * 0.9), fill=170)
        v = v.filter(ImageFilter.GaussianBlur(38)).resize(self.im.size, Image.BICUBIC)
        halo = Image.new('RGBA', self.im.size, (30, 58, 95, 0))
        halo.putalpha(v)
        self.im.alpha_composite(halo)
        self.fuentes = {}

    def forma(self, dibujar):
        """Dibuja en una capa aparte y la funde: así las transparencias se suman donde se cruzan dos formas."""
        capa = Image.new('RGBA', self.im.size, (0, 0, 0, 0))
        dibujar(ImageDraw.Draw(capa))
        self.im.alpha_composite(capa)

    def tinta(self, mascara, color, opacidad):
        """Pinta de un color la zona blanca de la máscara."""
        capa = Image.new('RGBA', self.im.size, color + (0,))
        capa.putalpha(mascara.point(lambda v: v * opacidad // 255))
        self.im.alpha_composite(capa)

    def caja(self, d, x, y, w, h, r, relleno=None, borde=None, grosor=0):
        d.rounded_rectangle([v * S for v in (x, y, x + w, y + h)], r * S, fill=relleno, outline=borde, width=round(grosor * S))

    def letra(self, d, x, y, t, tam, color, peso='Bold'):
        k = (peso, round(tam * S))
        f = self.fuentes.get(k) or self.fuentes.setdefault(k, fuente(*k))
        d.text((x * S, y * S), t, font=f, fill=color, anchor='mm' if len(t) > 1 or t.isdigit() else 'ms')

    def may(self, d, x, y, t, tam, color, peso='Bold'):
        """Una mayúscula centrada en (x, y): se apoya en la línea base para que todas queden a la misma altura."""
        self.letra(d, x, y + tam * 0.36, t, tam, color, peso)

    def guardar(self, destino):
        self.im.convert('RGB').resize((W, H), Image.LANCZOS).save(destino, optimize=True)


def colores(col):
    """El color del curso, primero; detrás, los demás de la paleta que no sean el mismo."""
    return [rgb(col)] + [rgb(c) for c in PALETA if c.lower() != col.lower()]


def acento(col):
    """Oro, o azul si el oro es el color del curso."""
    return rgb('#fbbf24' if col.lower() != '#fbbf24' else '#38bdf8')


def poner(letras, palabra, x, y, d):
    for k, l in enumerate(palabra):
        q = (x + k, y) if d == 'H' else (x, y + k)
        if letras.setdefault(q, l) != l:
            raise ValueError(f'{palabra} no encaja en {q}')


# ---------------------------------------------------------------------------------------------------------------------
EVITAR = ('PUTA PUTO PUTE CACA CULO PEDO PENE TETA COÑO POLLA JODE MIERD FOLLA CABRO IDIOT TONT GORD MARICA MORO NAZI SEXO ORINA '
          'MEAR ZORRA NEGR MATAR MUERT DROGA COCA PORRO SEMEN ANOS CAGA BOBO BOBA FEAS FEOS VAGO ASCO').split()
GENERALES = ('ELECTROMAGNETISMO', 'ENDOTERMICA DINAMOMETRO', 'ELEMENTOS OXIDACION MEDIDORES CORROSION',
             'PRESA GASES ATOMO IONES TAMIZ PESOS FOCOS LENTE')


def fractal_h(palabras):
    """Coloca las palabras: (palabra, columna, fila, dirección, nivel). Cada una termina en el centro de las dos siguientes."""
    (a,), (b, b2), c, d = (x.split() for x in palabras)
    if any(len({len(p) for p in n}) > 1 or len(n[0]) % 2 == 0 for n in ([a], [b, b2], c, d)) or len(c) != 4 or len(d) != 8:
        raise ValueError(f'{a}: en cada nivel las palabras tienen que medir lo mismo, con un número impar de letras')
    mc, mb, md = len(c[0]) // 2, len(b) // 2, len(d[0]) // 2
    der, aba = mc + len(a) - 1, md + len(b) - 1
    P = [(a, mc, md + mb, 'H', 0), (b, mc, md, 'V', 1), (b2, der, md, 'V', 1)]
    for i, (x, y) in enumerate([(mc, md), (mc, aba), (der, md), (der, aba)]):
        P += [(c[i], x - mc, y, 'H', 2), (d[2 * i], x - mc, y - md, 'V', 3), (d[2 * i + 1], x + mc, y - md, 'V', 3)]
    return P, der + mc + 1, aba + md + 1


def relleno(letras, xs, ys, semilla):
    """Letras al azar para los huecos. Repite el sorteo hasta que no aparezca, en ninguna dirección, una palabra de EVITAR."""
    for intento in range(5000):
        r = random.Random(semilla + 1000 * intento)
        g = {(x, y): letras.get((x, y)) or r.choice(RELLENO) for y in ys for x in xs}
        lineas = [''.join(g[x, y] for x in xs) for y in ys] + [''.join(g[x, y] for y in ys) for x in xs]
        for k in range(-len(ys), len(xs) + len(ys)):
            lineas += [''.join(g.get((xs[0] + k + s * i, y), ' ') for i, y in enumerate(ys)) for s in (1, -1)]
        texto = '|'.join(lineas)
        if not any(p in texto or p[::-1] in texto for p in EVITAR):
            return g
    raise ValueError('No sale un relleno sin palabras inoportunas')


def sopa(L, col, tema):
    P, nx, ny = fractal_h(PALABRAS.get(tema, GENERALES))
    c, letras, C = min(1060 / nx, 625 / ny, 54), {}, colores(col)
    for p, x, y, d, _ in P:
        poner(letras, p, x, y, d)
    px, py = lambda x: W / 2 + (x - (nx - 1) / 2) * c, lambda y: CY + (y - (ny - 1) / 2) * c
    dibujo, oro = silueta(tema, W, H, S), acento(col)
    if dibujo:      # con dibujo, el fractal va entero en el color del curso, para que destaquen los dos
        L.tinta(dibujo, oro, 105)
        C = C[:1] * 4
    opacidad = [150, 115, 105, 95] if dibujo else [155, 128, 120, 110]
    for p, x, y, d, n in sorted(P, key=lambda p: -p[4]):
        g, largo = c * [0.88, 0.83, 0.76, 0.7][n], (len(p) - 1) * c
        w, h = (largo + g, g) if d == 'H' else (g, largo + g)
        L.forma(lambda q: L.caja(q, px(x) - g / 2, py(y) - g / 2, w, h, g / 2, C[n] + (opacidad[n],)))
    fondo = relleno(letras, range(-12, nx + 12), range(-8, ny + 8), sum(map(ord, tema)))

    def textos(q):
        for y in range(-8, ny + 8):
            for x in range(-12, nx + 12):
                X, Y = px(x), py(y)
                if not (-c < X < W + c and -c < Y < H + c):
                    continue
                if (x, y) in letras:
                    L.may(q, X, Y, letras[x, y], c * 0.64, (255, 255, 255, 255))
                elif dibujo and 0 <= X < W and 0 <= Y < H and dibujo.getpixel((int(X * S), int(Y * S))):
                    L.may(q, X, Y, fondo[x, y], c * 0.54, oro + (235,), 'SemiBold')
                else:
                    L.may(q, X, Y, fondo[x, y], c * 0.54, (148, 163, 184, 84), 'Medium')
    L.forma(textos)


def vicsek(x, y, n):
    for _ in range(n):
        if x % 3 != 1 and y % 3 != 1:
            return False
        x, y = x // 3, y // 3
    return True


def crucigrama(L, col, tema):
    """La cruz con las palabras y, si el tema tiene dibujo, el dibujo a su lado: así no se tapan."""
    n, letras, dibujo, oro, col = 27, {}, silueta(tema, W, H, S), acento(col), rgb(col)
    c, cx = (54, 322) if dibujo else (62, W / 2)
    for p, x, y, d in [('VELOCIDAD', 0, 4, 'H'), ('MOLECULAS', 4, 0, 'V'), ('RED', 1, 3, 'V'), ('GAS', 7, 3, 'V'), ('ION', 3, 1, 'H'), ('SAL', 3, 7, 'H')]:
        poner(letras, p, 9 + x, 9 + y, d)
    if dibujo:
        x0, y0, x1, y1 = (v / S for v in dibujo.getbbox())
        k = min(490 / (x1 - x0), 560 / (y1 - y0))      # cabe en 490 × 560, centrado en (872, CY)
        recorte = dibujo.crop(dibujo.getbbox()).resize((round((x1 - x0) * k * S), round((y1 - y0) * k * S)), Image.LANCZOS)
        mascara = Image.new('L', dibujo.size, 0)
        mascara.paste(recorte, (872 * S - recorte.width // 2, CY * S - recorte.height // 2))
        L.tinta(mascara, oro, 240)

    def casillas(q):
        for y in range(n):
            for x in range(n):
                X, Y = cx + (x - n / 2) * c, CY + (y - n / 2) * c
                if not vicsek(x, y, 3) or X > W or Y > H or X < -c or Y < -c or (dibujo and X > cx + 4.6 * c):
                    continue
                if (x, y) in letras:
                    L.caja(q, X + 1, Y + 1, c - 2, c - 2, c * 0.13, BLANCO + (255,), col + (255,), 3)
                    L.may(q, X + c / 2, Y + c / 2, letras[x, y], c * 0.6, TINTA + (255,))
                else:
                    L.caja(q, X + 2, Y + 2, c - 4, c - 4, c * 0.13, col + (26,), col + (120,), 2)
    L.forma(casillas)


def mensaje(L, col, tema):
    c, n, r, col, oro = 41, 27, random.Random(8), rgb(col), acento(col)
    quedan = [x for x in range(n) if not any(x // 3 ** k % 3 == 1 for k in range(3))]      # las 8 que sobreviven
    fila = [r.choice(RELLENO) for _ in range(n)]
    for x, l in zip(quedan, 'MAGNITUD'):
        fila[x] = l

    def filas(q):
        for lv in range(4):
            y, h, fin = 48 + lv * 160, 116, lv == 3
            for x in range(n):
                if any(x // 3 ** (2 - k) % 3 == 1 for k in range(lv)):
                    continue
                X, f = W / 2 + (x - n / 2) * c, oro if fin else col
                L.caja(q, X + 2, y, c - 4, h, 8, f + (255 if fin else 26 + 24 * lv,), f + (190,), 2)
                L.may(q, X + c / 2, y + h / 2, fila[x], 34 if fin else 27, TINTA + (255,) if fin else (255, 255, 255, 128 + 38 * lv), 'Bold' if fin else 'SemiBold')
    L.forma(filas)


def bingo(L, col, tema):
    R, circulos, C = 590, [], colores(col)
    r1 = 1 / (1 + 2 / math.sqrt(3))
    base = [(-1, 0j)] + [(1 / r1, cmath.rect(1 - r1, math.radians(a))) for a in (-90, 30, 150)]
    circulos += base[1:]

    def rellenar(a, b, c, d, n):      # teorema de Descartes: el otro círculo tangente a tres dados
        k = 2 * (a[0] + b[0] + c[0]) - d[0]
        if not n or k > 70:
            return
        e = (k, (2 * (a[0] * a[1] + b[0] * b[1] + c[0] * c[1]) - d[0] * d[1]) / k)
        circulos.append(e)
        rellenar(a, b, e, c, n - 1), rellenar(a, c, e, b, n - 1), rellenar(b, c, e, a, n - 1)
    for i in range(4):
        rellenar(*[base[j] for j in range(4) if j != i], base[i], 6)

    def bolas(q):
        for i, (k, z) in enumerate(sorted(circulos, key=lambda t: t[0])):
            r, x, y = R / k, W / 2 + z.real * R, 385 + z.imag * R
            disco = lambda rr, f: q.ellipse([v * S for v in (x - rr, y - rr, x + rr, y + rr)], fill=f)
            disco(r - 2, C[i % len(C)] + (235,))
            if r > 22:
                disco(r * 0.6, BLANCO + (255,))
                L.letra(q, x, y, str(i + 1), r * 0.62, TINTA + (255,))
    L.forma(bolas)


TIPOS = {'sopa-letras': sopa, 'crucigrama': crucigrama, 'mensaje-oculto': mensaje, 'bingo': bingo}


def hacer(carpeta):
    carpeta = pathlib.Path(carpeta).resolve()
    tipo = next((t for t in TIPOS if carpeta.name.startswith(t)), None)
    curso = next((c for c in CURSOS.values() if (RAIZ / c['carpeta']).resolve() in carpeta.parents), None)
    if not tipo or not curso or not carpeta.is_dir():
        sys.exit(f'{carpeta}: tiene que ser una carpeta de content/<curso>/actividades/ que empiece por {", ".join(TIPOS)}')
    L = Lienzo()
    TIPOS[tipo](L, curso['color'], carpeta.name[len(tipo) + 1:])
    L.guardar(carpeta / 'feature.png')
    print(carpeta / 'feature.png')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('carpetas', nargs='*', help='carpetas de las actividades')
    ap.add_argument('--todas', action='store_true', help='todos los pasatiempos de la web')
    a = ap.parse_args()
    carpetas = a.carpetas
    if a.todas:
        carpetas = sorted(p for t in TIPOS for p in (RAIZ / 'content').glob(f'**/actividades/{t}-*') if p.is_dir())
    if not carpetas:
        ap.error('indica una carpeta o --todas')
    for c in carpetas:
        hacer(c)


if __name__ == '__main__':
    main()
