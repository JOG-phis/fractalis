"""Lo que distingue cada tema en las imágenes de los pasatiempos (lo usa imagen_pasatiempo.py).

  DIBUJOS    la silueta del tema, que aparece entre las letras de la sopa o detrás de las casillas del crucigrama
  PALABRAS   las 15 palabras que forman el fractal H de la sopa de letras

La clave es el nombre del tema en las carpetas de las actividades: en «sopa-letras-ciencia-medida», «ciencia-medida».
Un tema que no esté aquí sale sin dibujo y con palabras generales de ciencia.

Para añadir un dibujo: una función que pinte en blanco (p) sobre una imagen de 1200 × 760. Tiene que reconocerse en pequeño:
formas cerradas, gruesas y centradas en (600, 360), entre las alturas 40 y 670 (la portada recorta lo de más abajo).
"""
import math
from PIL import Image, ImageDraw

# Palabras del fractal, sin tildes y todas de longitud impar:
#   central · izquierda derecha · arriba-izquierda abajo-izquierda arriba-derecha abajo-derecha · las 8 verticales de los extremos
# Cada palabra empieza o termina en la letra central de la siguiente; si no encajan, el programa avisa. Las de cada nivel miden igual.
PALABRAS = {
    'ciencia-medida': ('EXPERIMENTACION', 'MATERIA CIENCIA', 'TOMAR PLANO RECTA GRAMO',
        'DATOS ERROR TIPOS PLOMO MARTE GRAVE REGLA ATOMO'),
    'estados-materia': ('SUBLIMACION', 'ATMOSFERA EXPANSION', 'ESTADOS BALANZA MATERIA PLANETA',
        'HIELO GASES NUBES GRAVE SUMAR PLANO VAPOR PLATA'),
    'sistemas-materiales': ('CROMATOGRAFIA', 'MEZCLAS COLADOR', 'CAMPO MASAS LECHE PURAS',
        'ROCIO ATOMO TAMIZ BASES COLOR ARENA PAPEL LASER'),
    'cambios-quimicos': ('TEMPERATURA', 'REACTIVOS OXIDACION', 'ENERGIA CRISTAL MOTORES MAGNETO',
        'FUEGO LLAMA FOCOS CALOR TAMIZ LASER CAMPO ATOMO'),
    'movimiento': ('TRAYECTORIA', 'SISTEMA ESPACIO', 'CRISTAL ALCANCE MATERIA MOTORES',
        'COCHE COLOR VIAJE ACERO TAMIZ GRAVE CAMPO FASES'),
    'fuerzas': ('RESISTENCIA', 'ACELERACION INTERACCION', 'PALANCA MAGNETO PERIODO CIENCIA',
        'COPOS PLANO SUMAR HOOKE VAPOR APOYO ROCIO BRAZO'),
    'energia-calor': ('AEROGENERADOR', 'CONTRACCION TEMPERATURA', 'ROCAS LINEA METAL GRADO',
        'TERMO FOSIL JULIO BRAZO SUMAR SOLAR REGLA PLOMO'),
}


class Pincel:
    """Dibuja en blanco o en negro (n=0) con coordenadas de 1200 × 760, a la escala que se pida."""

    def __init__(self, im, s):
        self.d, self.s = ImageDraw.Draw(im), s

    def _e(self, v):
        return [x * self.s for x in v]

    def circulo(self, x, y, r, n=255):
        self.d.ellipse(self._e((x - r, y - r, x + r, y + r)), fill=n)

    def caja(self, x0, y0, x1, y1, r=0):
        self.d.rounded_rectangle(self._e((x0, y0, x1, y1)), r * self.s, fill=255)

    def linea(self, puntos, g):
        self.d.line(self._e(v for p in puntos for v in p), fill=255, width=round(g * self.s), joint='curve')

    def poligono(self, puntos, n=255):
        self.d.polygon(self._e(v for p in puntos for v in p), fill=n)


def curva(*tramos):
    """Puntos de varias curvas de Bézier seguidas; cada tramo son cuatro puntos."""
    return [tuple((1 - t) ** 3 * a[j] + 3 * (1 - t) ** 2 * t * b[j] + 3 * (1 - t) * t * t * c[j] + t ** 3 * d[j] for j in (0, 1))
            for a, b, c, d in tramos for t in (i / 40 for i in range(41))]


def lupa(p):
    p.circulo(570, 260, 200), p.circulo(570, 260, 145, 0)
    p.linea([(705, 395), (900, 600)], 84), p.circulo(900, 600, 42)


def gota(p):
    a = [math.pi * i / 100 for i in range(201)]
    p.poligono([(600 + 265 * math.sin(t) * math.sin(t / 2) ** 1.5, 365 - 320 * math.cos(t)) for t in a])


def matraz(p):
    p.poligono([(530, 60), (670, 60), (670, 270), (880, 640), (320, 640), (530, 270)])
    p.caja(490, 45, 710, 90, 20), p.circulo(343, 620, 38), p.circulo(857, 620, 38), p.caja(343, 600, 857, 658)


def llama(p):
    p.poligono(curva([(620, 30), (650, 190), (850, 260), (840, 450)], [(840, 450), (835, 600), (720, 680), (600, 680)],
                     [(600, 680), (470, 680), (370, 590), (370, 450)], [(370, 450), (370, 340), (450, 290), (470, 190)],
                     [(470, 190), (520, 230), (540, 270), (545, 320)], [(545, 320), (620, 240), (640, 130), (620, 30)]))
    p.poligono(curva([(610, 400), (640, 470), (700, 490), (695, 570)], [(695, 570), (690, 640), (640, 665), (600, 665)],
                     [(600, 665), (550, 665), (505, 630), (510, 560)], [(510, 560), (515, 500), (590, 480), (610, 400)]), 0)


def cronometro(p):
    x, y, R = 600, 400, 262
    punto = lambda grados, r: (x + math.sin(math.radians(grados)) * r, y - math.cos(math.radians(grados)) * r)
    p.caja(535, 38, 665, 88, 16), p.caja(575, 80, 625, 150)
    p.linea([punto(42, R - 20), punto(42, R + 30)], 40), p.linea([punto(34.5, R + 33), punto(49.5, R + 33)], 40)
    p.circulo(x, y, R), p.circulo(x, y, R - 50, 0)
    for g in (0, 90, 180, 270):
        p.linea([punto(g, R - 46), punto(g, R - 90)], 26)
    p.linea([punto(218, 45), punto(38, 165)], 32), p.circulo(x, y, 38)


def muelle(p):
    p.caja(400, 40, 800, 75)
    p.linea([(600, 75), (600, 110)] + [(490 if i % 2 else 710, 130 + i * 36) for i in range(9)] + [(600, 440), (600, 480)], 26)
    p.caja(480, 480, 720, 675, 24)


def sol(p):
    p.circulo(600, 360, 145)
    for i in range(12):
        c, s = math.cos(math.pi * i / 6), math.sin(math.pi * i / 6)
        p.linea([(600 + c * 190, 360 + s * 190), (600 + c * 310, 360 + s * 310)], 42)


DIBUJOS = {'ciencia-medida': lupa, 'estados-materia': gota, 'sistemas-materiales': matraz, 'cambios-quimicos': llama,
           'movimiento': cronometro, 'fuerzas': muelle, 'energia-calor': sol}


def silueta(tema, ancho, alto, escala):
    """La silueta del tema en blanco sobre negro, o None si todavía no tiene dibujo."""
    if tema not in DIBUJOS:
        return None
    im = Image.new('L', (ancho * escala, alto * escala), 0)
    DIBUJOS[tema](Pincel(im, escala))
    return im
