#!/usr/bin/env python3
r"""Retoques tipográficos de las páginas de 2º Bach (Física y Química) después de escribirlas.

Uso:
  python tools/tipografia_bach.py content/2bach/quimica/apuntes/tema-0/index.md [index.en.md ...]

Hace dos cosas, solo en el texto (se salta el front matter, las etiquetas de los shortcodes y sus parámetros,
el interior de {{< formula >}}, las fórmulas \[…\], las etiquetas HTML y lo que ya está en <span class="nw">):

1. Espacio de no separación (U+00A0) entre una cifra y su unidad («0,5 M», «250 mL», «37 %», «20 °C»)
   y entre grupos de tres cifras («35 000»), para que no se partan entre dos líneas.
2. Una fórmula en línea \(…\) y el signo que la toca —«(» delante; «.», «,», «;», «:», «)» detrás— van juntos
   en <span class="nw">…</span>, para que no quede un paréntesis o un punto solo al principio o al final de una línea.

Se puede pasar varias veces: no duplica nada.
"""
import re
import sys
import pathlib

NBSP = ' '
# Unidades que pueden ir detrás de una cifra en el texto (Física y Química). «%» y «°C» no llevan \b.
UNIDADES = (r'(?:kg|mg|g|mL|L|kmol|mol|M|atm|mmHg|kPa|Pa|K|J|kJ|kWh|W|N|m/s|km/h|km|cm²|cm³|m²|m³|cm|mm|nm|µm|m|s|min|h|'
            r'Hz|T|Wb|A|V|C|µC|nC|eV|MeV|Ω|rad/s|rpm|espiras|turns|u|años|years|días|days)')
RE_UNIDAD = re.compile(r'(\d) (?=(?:' + UNIDADES + r')(?![\w²³])|%|°C|ºC|°|‰)')
RE_MILES = re.compile(r'(?<![\d,.])(\d{1,3}) (?=\d{3}(?!\d))')

RE_TOKENS = re.compile(
    r'(?P<fm>\A---\n.*?\n---\n)'
    r'|(?P<formula>\{\{<\s*formula\s*>\}\}.*?\{\{<\s*/formula\s*>\}\})'
    r'|(?P<nw><span class="nw">.*?</span>)'
    r'|(?P<sc>\{\{<.*?>\}\})'
    r'|(?P<disp>\\\[.*?\\\])'
    r'|(?P<math>\\\(.*?\\\))'
    r'|(?P<html><[^>\n]+>)',
    re.S)


def tokens(s):
    pos = 0
    for m in RE_TOKENS.finditer(s):
        if m.start() > pos:
            yield 'text', s[pos:m.start()]
        tipo = m.lastgroup
        yield ('math' if tipo == 'math' else 'prot'), m.group(0)
        pos = m.end()
    if pos < len(s):
        yield 'text', s[pos:]


def espacios(t):
    t = RE_UNIDAD.sub(r'\1' + NBSP, t)
    t = RE_MILES.sub(r'\1' + NBSP, t)
    return t


def procesa(s):
    toks = [[k, (espacios(v) if k == 'text' else v)] for k, v in tokens(s)]
    for i, (k, v) in enumerate(toks):
        if k != 'math':
            continue
        antes = ''
        despues = ''
        if i > 0 and toks[i - 1][0] == 'text' and toks[i - 1][1].endswith('('):
            toks[i - 1][1] = toks[i - 1][1][:-1]
            antes = '('
        if i + 1 < len(toks) and toks[i + 1][0] == 'text':
            m = re.match(r'[.,;:)]+', toks[i + 1][1])
            if m:
                despues = m.group(0)
                toks[i + 1][1] = toks[i + 1][1][m.end():]
        if antes or despues:
            toks[i][1] = f'<span class="nw">{antes}{v}{despues}</span>'
    return ''.join(v for _, v in toks)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        p = pathlib.Path(f)
        s = p.read_text(encoding='utf-8')
        n = procesa(s)
        if n != s:
            p.write_text(n, encoding='utf-8')
            print(f'{f}: retocado')
        else:
            print(f'{f}: sin cambios')
