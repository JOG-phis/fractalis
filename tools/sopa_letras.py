"""Prepara una sopa de letras de Recursos para jugarla en la web.

Lee  sopa-letras.tex  (la cuadrícula, las posiciones y las definiciones; no hay que copiar nada a mano),
comprueba que todo cuadra y deja en la carpeta de la actividad:
  - sopa.json                  los datos que usa el shortcode {{< sopa-letras >}}
  - <carpeta>.pdf              la sopa para imprimir (solo definiciones)
  - <carpeta>-lista.pdf        la versión con la lista de palabras
  - <carpeta>-soluciones.pdf   el solucionario
Los PDF se copian sin el nombre del autor en las propiedades del archivo (los originales no se tocan).

Uso (desde la carpeta del sitio):
    python tools/sopa_letras.py "C:/Proyectos/Recursos/2eso/pasatiempos/metodo-cientifico/sopa-letras" content/2eso/actividades/sopa-letras-ciencia-medida
    python tools/sopa_letras.py --revisar "C:/Proyectos/Recursos"        (solo comprueba todas las sopas que encuentre)

Si cambias el .tex, vuelve a ejecutarlo: la web se actualiza con él.
"""
import argparse
import json
import pathlib
import re
import sys
import unicodedata

VERSIONES = {"": "sopa-letras.pdf", "-lista": "sopa-letras-lista.pdf", "-soluciones": "sopa-letras-soluciones.pdf"}
GRIEGAS = {"Omega": "Ω", "Delta": "Δ", "delta": "δ", "theta": "θ", "mu": "μ", "eta": "η", "alpha": "α", "beta": "β", "gamma": "γ", "lambda": "λ", "rho": "ρ", "pi": "π"}


class ErrorSopa(Exception):
    pass


def sin_tildes(s):
    """Mayúsculas sin tildes ni diéresis, conservando la Ñ (como en la cuadrícula)."""
    s = s.upper().replace("Ñ", "\0")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return s.replace("\0", "Ñ")


def grupo(s, i):
    """Contenido del grupo {…} que empieza en s[i] y posición siguiente al cierre."""
    if i >= len(s) or s[i] != "{":
        raise ErrorSopa(f"esperaba una llave en: {s[max(0, i - 20):i + 20]!r}")
    nivel = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            nivel += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            nivel -= 1
            if nivel == 0:
                return s[i + 1:j], j + 1
    raise ErrorSopa(f"llave sin cerrar en: {s[i:i + 40]!r}")


def a_html(s, mates=False):
    """LaTeX de las definiciones -> HTML. Si aparece una orden que no conoce, se para y lo dice."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "$":
            j = s.index("$", i + 1)
            out.append(a_html(s[i + 1:j], not mates))
            i = j + 1
        elif c == "\\":
            m = re.match(r"\\([A-Za-z]+)\s*|\\(.)", s[i:])
            orden, signo = m.group(1), m.group(2)
            i += m.end()
            if signo:
                if signo in ",;: ":
                    out.append("\u202f" if signo != " " else " ")
                elif signo in "%&#_{}$":
                    out.append({"&": "&amp;"}.get(signo, signo))
                else:
                    raise ErrorSopa(f"no sé convertir \\{signo}")
            elif orden in ("textbf", "textit", "emph", "textsuperscript", "textsubscript", "text", "mathrm", "ud"):
                t, i = grupo(s, i)
                t = a_html(t)
                out.append({"textbf": f"<strong>{t}</strong>", "textit": f"<em>{t}</em>", "emph": f"<em>{t}</em>",
                            "textsuperscript": f"<sup>{t}</sup>", "textsubscript": f"<sub>{t}</sub>",
                            "ud": f"\u00a0{t}"}.get(orden, t))
            elif orden == "frac":
                a, i = grupo(s, i)
                b, i = grupo(s, i)
                out.append("½" if (a, b) == ("1", "2") else f"{a_html(a, mates)}/{a_html(b, mates)}")
            elif orden in ("ldots", "dots"):
                out.append("…")
                if i < len(s) and s[i - 1] == " " and s[i] not in "»).,":
                    out.append(" ")
            elif orden == "cdot":
                out.append(" · ")
            elif orden == "approx":
                out.append(" ≈ ")
            elif orden in ("cos", "sen", "tan"):
                out.append(f"{orden} ")
            elif orden == "vec":      # la flecha la pone .pas-vec (assets/css/pasatiempos.css)
                v, i = grupo(s, i)
                out.append(f'<em class="pas-vec">{v}</em>')
            elif orden == "times":
                out.append(" × ")
            elif orden in GRIEGAS:
                out.append(GRIEGAS[orden])
            else:
                raise ErrorSopa(f"no sé convertir \\{orden}: añádela a a_html() en tools/sopa_letras.py")
        elif mates and c in "_^":
            if s[i + 1] == "{":
                t, i = grupo(s, i + 1)
            else:
                t, i = s[i + 1], i + 2
            etiqueta = "sub" if c == "_" else "sup"
            t = a_html(t, False).replace("-", "−")
            out.append(f"<{etiqueta}>{t}</{etiqueta}>")
        elif c in "{}":
            i += 1
        elif c == "~":
            out.append("\u00a0")
            i += 1
        elif c in "<>&":
            signo = {"<": "&lt;", ">": "&gt;", "&": "&amp;"}[c]
            out.append(f" {signo} " if mates and c != "&" else signo)
            i += 1
        elif mates and c == "-":
            # signo menos: con espacios solo si es una resta
            previo = "".join(out).rstrip()
            out.append(" − " if previo and previo[-1] not in "=(·" else "−")
            i += 1
        elif mates and c in "=+":
            out.append(f" {c} " if "".join(out).strip() else c)
            i += 1
        elif mates and c.isspace():
            i += 1
        elif mates and c.isalpha():
            out.append(f"<em>{c}</em>")
            i += 1
        else:
            out.append(c)
            i += 1
    return re.sub(r" {2,}", " ", "".join(out))


def orden_tex(tex, nombre):
    m = re.search(r"\\newcommand\{\\" + nombre + r"\}\{([^}]*)\}", tex)
    if not m:
        raise ErrorSopa(f"no encuentro \\{nombre}")
    return m.group(1)


def leer(tex_path):
    tex = pathlib.Path(tex_path).read_text(encoding="utf-8")
    n = int(orden_tex(tex, "tamsopa"))
    filas = [(int(a), b.split(",")) for a, b in re.findall(r"^\s*\\filasopa\{(\d+)\}\{([^}#]*)\}", tex, re.M)]
    filas = [f for _, f in sorted(filas)]
    if len(filas) != n or any(len(f) != n for f in filas):
        raise ErrorSopa(f"la cuadrícula no es de {n} × {n}")

    # Posiciones: la palabra se lee en la propia cuadrícula (no se confía en el comentario del .tex)
    pos = {}
    for f1, c1, f2, c2 in (map(int, m) for m in re.findall(r"^\s*\\marca\{(\d+)\}\{(\d+)\}\{(\d+)\}\{(\d+)\}", tex, re.M)):
        largo = max(abs(f2 - f1), abs(c2 - c1))
        if largo == 0 or {abs(f2 - f1), abs(c2 - c1)} - {0, largo}:
            raise ErrorSopa(f"la marca ({f1},{c1})-({f2},{c2}) no es una línea recta")
        df, dc = (f2 - f1) // largo, (c2 - c1) // largo
        palabra = "".join(filas[f1 + df * k][c1 + dc * k] for k in range(largo + 1))
        if palabra in pos:
            raise ErrorSopa(f"{palabra} está marcada dos veces")
        pos[palabra] = [f1, c1, f2, c2]

    # Lista de palabras (versión B): da la forma en que se escribe cada una (minúsculas, MRUA…)
    m = re.search(r"\\begin\{multicols\}\{\d\}(.*?)\\end\{multicols\}", tex, re.S)
    lista = [p.strip() for p in re.sub(r"\\raggedright", "", m.group(1)).split("\\\\")] if m else []
    escritura = {sin_tildes(p): p for p in lista if p}

    palabras = []
    cuerpo = tex[tex.index("\\begin{document}"):]
    for m in re.finditer(r"^\\definicion(?=\{)", cuerpo, re.M):
        definicion, i = grupo(cuerpo, m.end())
        letras, _ = grupo(cuerpo, i)
        con_tildes = letras.replace(",", "").strip()
        clave = sin_tildes(con_tildes)
        if clave not in pos:
            raise ErrorSopa(f"{con_tildes} tiene definición, pero no está en la sopa")
        if clave not in escritura:
            raise ErrorSopa(f"{con_tildes} no está en la lista de palabras de la versión B")
        palabras.append({"p": con_tildes, "t": escritura[clave], "d": a_html(definicion), "pos": pos[clave]})
    claves = [sin_tildes(p["p"]) for p in palabras]
    if len(set(claves)) != len(claves):
        raise ErrorSopa("hay palabras repetidas en las definiciones")
    sobran = set(pos) - set(claves) | set(escritura) - set(claves)
    if sobran:
        raise ErrorSopa("sin definición: " + ", ".join(sorted(sobran)))

    # Cada palabra, una sola vez en la sopa (en las 8 direcciones)
    for p in claves:
        veces = 0
        for f in range(n):
            for c in range(n):
                for df in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if (df or dc) and 0 <= f + df * (len(p) - 1) < n and 0 <= c + dc * (len(p) - 1) < n:
                            veces += all(filas[f + df * k][c + dc * k] == p[k] for k in range(len(p)))
        if veces != 1:
            raise ErrorSopa(f"{p} aparece {veces} veces en la sopa")
    return {"tema": orden_tex(tex, "nombretema"), "filas": ["".join(f) for f in filas], "palabras": palabras}


def copiar_pdf(origen, destino):
    """Copia el PDF sin autor en las propiedades (la web no lleva el nombre)."""
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter(clone_from=PdfReader(str(origen)))
    w.add_metadata({"/Author": "Fractalis"})
    with open(destino, "wb") as fh:
        w.write(fh)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("origen", help="carpeta con sopa-letras.tex y sus PDF (con --revisar, cualquier carpeta que las contenga)")
    ap.add_argument("destino", nargs="?", help="carpeta de la actividad, en content/<curso>/actividades/")
    ap.add_argument("--revisar", action="store_true", help="solo comprobar, sin escribir nada")
    a = ap.parse_args()
    origen = pathlib.Path(a.origen)

    if a.revisar:
        fallos = 0
        for tex in sorted(origen.rglob("sopa-letras.tex")):
            nombre = tex.parent.relative_to(origen).as_posix()
            try:
                s = leer(tex)
                print(f"bien  {nombre}: {len(s['filas'])} × {len(s['filas'])}, {len(s['palabras'])} palabras")
            except ErrorSopa as e:
                fallos += 1
                print(f"MAL   {nombre}: {e}")
        sys.exit(1 if fallos else 0)

    if not a.destino:
        ap.error("falta la carpeta de destino")
    destino = pathlib.Path(a.destino)
    try:
        sopa = leer(origen / "sopa-letras.tex")
    except ErrorSopa as e:
        sys.exit(f"{origen}: {e}")
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "sopa.json").write_text(json.dumps(sopa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(destino / "sopa.json")
    for sufijo, pdf in VERSIONES.items():
        salida = destino / f"{destino.name}{sufijo}.pdf"
        copiar_pdf(origen / pdf, salida)
        print(salida)


if __name__ == "__main__":
    main()
