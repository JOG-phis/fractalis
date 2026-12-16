"""Prepara un crucigrama de Recursos para jugarlo en la web.

Lee  crucigrama.tex  (la cuadrícula, las palabras y las pistas; no hay que copiar nada a mano), comprueba que
todo cuadra y deja en la carpeta de la actividad:
  - crucigrama.json            los datos que usa el shortcode {{< crucigrama >}}
  - <carpeta>.pdf              el crucigrama para imprimir
  - <carpeta>-soluciones.pdf   el solucionario
Los PDF se copian sin el nombre del autor en las propiedades del archivo (los originales no se tocan).

En el crucigrama las palabras van sin tildes. Para enseñarlas bien escritas al acertar, se toman de la lista de
palabras de la sopa de letras del mismo tema (../sopa-letras/sopa-letras.tex).

Uso (desde la carpeta del sitio):
    python tools/crucigrama.py "C:/Proyectos/Recursos/2eso/pasatiempos/metodo-cientifico/crucigrama" content/2eso/actividades/crucigrama-ciencia-medida
    python tools/crucigrama.py --revisar "C:/Proyectos/Recursos"        (solo comprueba todos los crucigramas que encuentre)

Si cambias el .tex, vuelve a ejecutarlo: la web se actualiza con él.
"""
import argparse
import json
import pathlib
import re
import sys

from sopa_letras import ErrorSopa, a_html, copiar_pdf, grupo, leer as leer_sopa, orden_tex, sin_tildes

VERSIONES = {"": "crucigrama.pdf", "-soluciones": "crucigrama-soluciones.pdf"}


class ErrorCrucigrama(Exception):
    pass


def tramos(casillas, filas, cols):
    """Todas las secuencias de dos o más letras seguidas: {(dirección, fila, columna): palabra}."""
    res = {}
    for d, (df, dc) in {"H": (0, 1), "V": (1, 0)}.items():
        for f, c in casillas:
            if (f - df, c - dc) in casillas:
                continue
            p, i, j = "", f, c
            while (i, j) in casillas:
                p, i, j = p + casillas[i, j], i + df, j + dc
            if len(p) > 1:
                res[d, f, c] = p
    return res


def leer(tex_path):
    tex_path = pathlib.Path(tex_path)
    tex = tex_path.read_text(encoding="utf-8")
    filas, cols = int(orden_tex(tex, "filascruci")), int(orden_tex(tex, "colscruci"))
    casillas, numeros = {}, {}
    for f, c, letra, n in re.findall(r"^\s*\\casilla\{(\d+)\}\{(\d+)\}\{([^}#]+)\}\{(\d*)\}", tex, re.M):
        f, c = int(f), int(c)
        if (f, c) in casillas or not (f < filas and c < cols):
            raise ErrorCrucigrama(f"casilla ({f},{c}) repetida o fuera de la cuadrícula")
        casillas[f, c] = letra
        if n:
            numeros[f, c] = int(n)

    # Pistas, por apartado: {(número, dirección): definición}
    cuerpo, pistas, d = tex[tex.index("\\begin{document}"):], {}, None
    for m in re.finditer(r"^\\(apartadopistas|pista)(?=\{)", cuerpo, re.M):
        a, i = grupo(cuerpo, m.end())
        if m.group(1) == "apartadopistas":
            d = "H" if a.startswith("Horizontales") else "V"
        else:
            if (int(a), d) in pistas:
                raise ErrorCrucigrama(f"la pista {a} {d} está dos veces")
            pistas[int(a), d] = a_html(grupo(cuerpo, i)[0])

    sopa = tex_path.parent.parent / "sopa-letras" / "sopa-letras.tex"
    if not sopa.exists():
        raise ErrorCrucigrama(f"no encuentro {sopa}, de donde salen las palabras con sus tildes")
    escritura = {sin_tildes(p["t"]): p["t"] for p in leer_sopa(sopa)["palabras"]}

    palabras = []
    for (d, f, c), p in tramos(casillas, filas, cols).items():
        n = numeros.get((f, c))
        if (n, d) not in pistas:
            raise ErrorCrucigrama(f"{p} (fila {f}, columna {c}) no tiene número o pista")
        if p not in escritura:
            raise ErrorCrucigrama(f"{p} no está en la sopa de letras del tema: no sé cómo se escribe con tildes")
        palabras.append({"n": n, "dir": d, "f": f, "c": c, "p": p, "t": escritura[p], "d": pistas.pop((n, d))})
    if pistas:
        raise ErrorCrucigrama("pistas sin palabra: " + ", ".join(f"{n} {d}" for n, d in pistas))
    if len({p["p"] for p in palabras}) != len(palabras):
        raise ErrorCrucigrama("hay palabras repetidas")
    palabras.sort(key=lambda p: (p["dir"], p["n"]))
    return {"tema": orden_tex(tex, "nombretema"), "filas": filas, "cols": cols, "palabras": palabras}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("origen", help="carpeta con crucigrama.tex y sus PDF (con --revisar, cualquier carpeta que los contenga)")
    ap.add_argument("destino", nargs="?", help="carpeta de la actividad, en content/<curso>/actividades/")
    ap.add_argument("--revisar", action="store_true", help="solo comprobar, sin escribir nada")
    a = ap.parse_args()
    origen = pathlib.Path(a.origen)

    if a.revisar:
        fallos = 0
        for tex in sorted(origen.rglob("crucigrama.tex")):
            nombre = tex.parent.relative_to(origen).as_posix()
            try:
                x = leer(tex)
                print(f"bien  {nombre}: {x['filas']} × {x['cols']}, {len(x['palabras'])} palabras")
            except (ErrorCrucigrama, ErrorSopa) as e:
                fallos += 1
                print(f"MAL   {nombre}: {e}")
        sys.exit(1 if fallos else 0)

    if not a.destino:
        ap.error("falta la carpeta de destino")
    destino = pathlib.Path(a.destino)
    try:
        datos = leer(origen / "crucigrama.tex")
    except (ErrorCrucigrama, ErrorSopa) as e:
        sys.exit(f"{origen}: {e}")
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "crucigrama.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(destino / "crucigrama.json")
    for sufijo, pdf in VERSIONES.items():
        salida = destino / f"{destino.name}{sufijo}.pdf"
        copiar_pdf(origen / pdf, salida)
        print(salida)


if __name__ == "__main__":
    main()
