/* Sopa de letras interactiva de Fractalis.
   Lee los datos que la plantilla (layouts/shortcodes/sopa-letras.html) deja en <script class="pas-datos">.
   Cómo se juega: hay una definición activa; si se marca su palabra, queda resuelta. Si se marca otra palabra del
   tema, se guarda debajo de la sopa hasta que se le encuentre su definición: así no se puede completar sin leerlas.
   Tres formas de marcar: arrastrar, pulsar la primera letra y la última, o el teclado (flechas e Intro).
   La partida se guarda solo en el navegador (localStorage).  ?lista=1 abre la sopa con la lista de palabras. */
(function () {
  "use strict";
  const COLORES = 5; // .pas-c0 … .pas-c4 en pasatiempos.css

  const el = (tag, clase, texto) => { const n = document.createElement(tag); if (clase) n.className = clase; if (texto != null) n.textContent = texto; return n; };
  const boton = (clase, texto, accion) => { const b = el("button", clase, texto); b.type = "button"; b.addEventListener("click", accion); return b; };
  const svg = (tag, attrs) => { const n = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in attrs) n.setAttribute(k, attrs[k]); return n; };
  const poner = (t, v) => t.replace(/%([a-z])/g, (m, k) => (k in v ? v[k] : m));

  function iniciar(app) {
    const datos = JSON.parse(app.querySelector(".pas-datos").textContent);
    const T = datos.textos, P = datos.palabras, F = datos.filas.map((f) => Array.from(f)), N = F.length, TOTAL = P.length;

    /* ---------- Partida guardada ---------- */
    let firma = 0; // si cambia la sopa, la partida antigua no vale
    for (const c of datos.filas.join("") + P.map((p) => p.p).join()) firma = (firma * 31 + c.charCodeAt(0)) | 0;
    const CLAVE = "fractalis-sopa:" + app.dataset.id;
    const vacia = () => ({ firma, activa: 0, hechas: {}, pistas: {}, guardadas: [], fallos: 0, lista: false });
    let E = vacia();
    try { const g = JSON.parse(localStorage.getItem(CLAVE)); if (g && g.firma === firma) E = Object.assign(E, g); } catch (e) {}
    try { if (new URLSearchParams(location.search).get("lista") === "1") E.lista = true; } catch (e) {}
    const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(E)); } catch (e) {} };
    // E.hechas[i] = true (sin ayuda) o "vista" (se pidió ver la palabra) · E.pistas[i] = 1, 2 · E.guardadas = [i, …]
    const hechas = () => Object.keys(E.hechas).length;

    /* ---------- Estructura ---------- */
    const barra = el("div", "pas-barra");
    const progreso = el("div", "pas-progreso"), relleno = el("span", "pas-relleno"), cuenta = el("span", "pas-cuenta");
    const carril = el("span", "pas-carril"); carril.append(relleno); progreso.append(carril, cuenta);
    const bLista = boton("pas-boton", "", () => { E.lista = !E.lista; guardar(); pintar(); });
    let seguro = 0;
    const bReiniciar = boton("pas-boton", T.reiniciar, () => {
      if (!seguro) { bReiniciar.textContent = T.reiniciar_seguro; seguro = setTimeout(() => { seguro = 0; bReiniciar.textContent = T.reiniciar; }, 4000); return; }
      clearTimeout(seguro); seguro = 0; bReiniciar.textContent = T.reiniciar;
      clearTimeout(avance); const lista = E.lista; E = vacia(); E.lista = lista; inicio = null; decir(""); guardar(); pintar();
    });
    barra.append(progreso, bLista, bReiniciar);

    const lista = el("div", "pas-lista"); lista.lang = "es";
    const listaUl = el("ul"); lista.append(el("p", "pas-lista-titulo", T.lista_titulo), listaUl);
    const enLista = P.map((p, i) => ({ i, t: p.t })).sort((a, b) => a.t.localeCompare(b.t, "es")).map(({ i, t }) => { const li = el("li", "", t); listaUl.append(li); return [i, li]; });

    const fin = el("div", "pas-fin"); const finTexto = el("p"); fin.append(el("p", "pas-fin-titulo", T.fin_titulo), finTexto); fin.setAttribute("role", "status");

    // Tarjeta de la definición activa. Todas las definiciones ocupan la misma casilla: así la sopa no se mueve al cambiar.
    const tarjeta = el("div", "pas-tarjeta"), cab = el("div", "pas-tarjeta-cab");
    const num = el("span", "pas-tarjeta-num"), numLargo = el("span", "pas-largo"), numCorto = el("span", "pas-corto"); num.append(numLargo, numCorto);
    const bAnt = boton("pas-flecha", "‹", () => mover(-1)), bSig = boton("pas-flecha", "›", () => mover(1));
    bAnt.setAttribute("aria-label", T.anterior); bSig.setAttribute("aria-label", T.siguiente);
    const bPista = boton("pas-boton pas-pista", "", pista);
    cab.append(bAnt, num, bSig, bPista);
    const textos = el("div", "pas-textos"); textos.lang = "es"; textos.setAttribute("aria-live", "polite");
    const enTarjeta = P.map((p) => {
      const caja = el("div", "pas-texto"), d = el("p"); d.innerHTML = p.d;
      const casillas = el("div", "pas-casillas"); casillas.style.setProperty("--l", p.p.length);
      for (const l of p.p) casillas.append(el("span"));
      caja.append(d, casillas); textos.append(caja); return { caja, casillas };
    });
    tarjeta.append(cab, textos);

    // Tablero
    const tablero = el("div", "sopa-tablero"); tablero.style.setProperty("--n", N);
    const capa = svg("svg", { viewBox: `0 0 ${N} ${N}`, "aria-hidden": "true", class: "sopa-capa" });
    const rejilla = el("div", "sopa-rejilla"); rejilla.setAttribute("role", "grid"); rejilla.setAttribute("aria-label", T.tablero); rejilla.lang = "es";
    const celdas = F.map((fila, f) => {
      const r = el("div", "sopa-fila"); r.setAttribute("role", "row"); rejilla.append(r);
      return fila.map((l, c) => { const n = el("span", "sopa-celda", l); n.setAttribute("role", "gridcell"); n.tabIndex = f || c ? -1 : 0; r.append(n); return n; });
    });
    tablero.append(capa, rejilla);

    const mensaje = el("p", "pas-mensaje"); mensaje.setAttribute("role", "status");
    const guardadas = el("div", "sopa-guardadas"), chips = el("div", "sopa-chips"); chips.lang = "es";
    guardadas.append(el("span", "sopa-guardadas-titulo", T.guardadas), chips);

    const juego = el("div", "pas-juego"); juego.append(tarjeta, tablero, mensaje, guardadas);
    const panel = el("div", "pas-panel"), defs = el("ol", "pas-defs"); defs.lang = "es";
    panel.append(el("h2", "pas-panel-titulo", T.definiciones), defs);
    const enPanel = P.map((p, i) => {
      const li = el("li"), b = boton("pas-def", null, () => { activar(i); if (tarjeta.getBoundingClientRect().top < 0) tarjeta.scrollIntoView({ block: "center" }); });
      const t = el("span", "pas-def-texto"), d = el("span"); d.innerHTML = p.d;
      const w = el("strong", "pas-def-palabra"); t.append(d, w);
      b.append(el("span", "pas-def-num", i + 1), t); li.append(b); defs.append(li); return { b, w };
    });
    const cuerpo = el("div", "pas-cuerpo"); cuerpo.append(juego, panel);
    app.append(barra, lista, fin, cuerpo);

    /* ---------- Dibujo ---------- */
    const linea = (a, clase) => svg("line", { x1: a[1] + 0.5, y1: a[0] + 0.5, x2: a[3] + 0.5, y2: a[2] + 0.5, class: clase });
    let trazo = null, inicio = null, avance = 0;
    const decir = (t, clase) => { mensaje.textContent = t; mensaje.className = "pas-mensaje" + (clase ? " pas-" + clase : ""); };

    function pintar() {
      const n = hechas(), a = E.activa;
      relleno.style.width = (100 * n) / TOTAL + "%"; cuenta.textContent = poner(T.progreso, { n, t: TOTAL });
      bLista.textContent = E.lista ? T.lista_ocultar : T.lista_ver; bLista.setAttribute("aria-expanded", E.lista); lista.hidden = !E.lista;
      enLista.forEach(([i, li]) => li.classList.toggle("pas-tachada", i in E.hechas));
      numLargo.textContent = poner(T.definicion, { n: a + 1, t: TOTAL }); numCorto.textContent = `${a + 1} / ${TOTAL}`;
      const p = E.pistas[a] || 0;
      bPista.hidden = a in E.hechas; bPista.textContent = [T.pista1, T.pista2, T.ver_palabra][p];
      enTarjeta.forEach(({ caja, casillas }, i) => {
        caja.classList.toggle("pas-activa", i === a); caja.setAttribute("aria-hidden", i !== a);
        Array.from(casillas.children).forEach((s, k) => { s.textContent = i in E.hechas || (k === 0 && E.pistas[i]) ? P[i].p[k] : ""; });
        casillas.classList.toggle("pas-resuelta", i in E.hechas);
        casillas.setAttribute("role", "img"); casillas.setAttribute("aria-label", i in E.hechas ? P[i].t : poner(T.letras, { n: P[i].p.length }));
      });
      enPanel.forEach(({ b, w }, i) => {
        b.classList.toggle("pas-activa", i === a); b.classList.toggle("pas-hecha", i in E.hechas); b.classList.toggle("pas-c" + (i % COLORES), i in E.hechas);
        if (i === a) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
        w.textContent = i in E.hechas ? P[i].t : "";
      });
      capa.replaceChildren();
      P.forEach((p, i) => { if (i in E.hechas) capa.append(linea(p.pos, `sopa-marca pas-c${i % COLORES}${i === a ? " sopa-marca-activa" : ""}`)); });
      E.guardadas.forEach((i) => capa.append(linea(P[i].pos, "sopa-marca-guardada")));
      if (p >= 2 && !(a in E.hechas)) capa.append(svg("circle", { cx: P[a].pos[1] + 0.5, cy: P[a].pos[0] + 0.5, r: 0.44, class: "sopa-aro" }));
      if (inicio) capa.append(svg("circle", { cx: inicio[1] + 0.5, cy: inicio[0] + 0.5, r: 0.42, class: "sopa-inicio" }));
      if (trazo) capa.append(linea(trazo, "sopa-trazo"));
      guardadas.hidden = !E.guardadas.length;
      chips.replaceChildren(...E.guardadas.map((i) => boton("sopa-chip", P[i].t, () => asignar(i))));
      fin.hidden = n < TOTAL;
      if (n === TOTAL) {
        const h = P.filter((_, i) => E.pistas[i] || E.hechas[i] === "vista").length;
        finTexto.textContent = poner(T.fin, { t: TOTAL, s: TOTAL - h, h, f: E.fallos });
      }
    }

    /* ---------- Reglas ---------- */
    function activar(i) { clearTimeout(avance); E.activa = i; decir(""); guardar(); pintar(); }
    const mover = (d) => activar((E.activa + d + TOTAL) % TOTAL);
    function resolver(i, como) {
      E.hechas[i] = como; E.guardadas = E.guardadas.filter((x) => x !== i);
      decir(poner(como === "vista" ? T.vista : T.ok, { p: P[i].t }), "bien"); guardar(); pintar();
      clearTimeout(avance);
      if (hechas() < TOTAL) avance = setTimeout(() => { // pasa a la siguiente definición sin resolver
        let s = i; do s = (s + 1) % TOTAL; while (s in E.hechas);
        E.activa = s; guardar(); pintar();
      }, 1300);
      else { decir(""); fin.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
    }
    function pista() {
      const a = E.activa, n = (E.pistas[a] || 0) + 1;
      if (a in E.hechas) return;
      if (n > 2) return resolver(a, "vista");
      E.pistas[a] = n; guardar(); pintar();
    }
    function asignar(i) { // palabra guardada -> definición activa
      if (i === E.activa) return resolver(i, true);
      if (!(E.activa in E.hechas)) E.fallos++;
      decir(poner(T.no, { p: P[i].t }), "mal"); guardar();
    }
    function probar(a) { // a = [fila inicial, columna inicial, fila final, columna final]
      const igual = (p) => (p[0] === a[0] && p[1] === a[1] && p[2] === a[2] && p[3] === a[3]) || (p[0] === a[2] && p[1] === a[3] && p[2] === a[0] && p[3] === a[1]);
      const i = P.findIndex((p) => igual(p.pos));
      if (i < 0) { decir(T.nada, "mal"); pintar(); const l = linea(a, "sopa-trazo sopa-trazo-mal"); capa.append(l); setTimeout(() => l.remove(), 600); return; }
      if (i in E.hechas) { decir(poner(T.ya, { p: P[i].t })); return pintar(); }
      if (i === E.activa) return resolver(i, true);
      if (!E.guardadas.includes(i)) E.guardadas.push(i);
      decir(poner(T.otra, { p: P[i].t }), "aviso"); guardar(); pintar();
    }

    /* ---------- Marcar: arrastrar o pulsar dos letras ---------- */
    const casilla = (ev) => { const r = rejilla.getBoundingClientRect(); const x = ((ev.clientX - r.left) / r.width) * N, y = ((ev.clientY - r.top) / r.height) * N; const lim = (v) => Math.max(0, Math.min(N - 1, Math.floor(v))); return [lim(y), lim(x)]; };
    function recta(a, b) { // lleva el final a la horizontal, vertical o diagonal más próxima, sin salirse de la sopa
      const df = b[0] - a[0], dc = b[1] - a[1]; if (!df && !dc) return [a[0], a[1], a[0], a[1]];
      const o = Math.round(Math.atan2(df, dc) / (Math.PI / 4)) * (Math.PI / 4), sf = Math.round(Math.sin(o)), sc = Math.round(Math.cos(o));
      let k = sf && sc ? Math.round((Math.abs(df) + Math.abs(dc)) / 2) : Math.max(Math.abs(df), Math.abs(dc));
      const cabe = (s, v) => (s > 0 ? N - 1 - v : s < 0 ? v : N);
      k = Math.min(k, cabe(sf, a[0]), cabe(sc, a[1]));
      return [a[0], a[1], a[0] + sf * k, a[1] + sc * k];
    }
    const punto = (a) => a[0] === a[2] && a[1] === a[3];
    let desde = null, puntero = null;
    function pulsar(c) { // primera o segunda letra (clic o Intro)
      if (!inicio) { inicio = c; return pintar(); }
      const t = recta(inicio, c); inicio = null;
      if (punto(t)) return pintar();
      probar(t);
    }
    rejilla.addEventListener("pointerdown", (ev) => { if (ev.button || puntero !== null) return; puntero = ev.pointerId; desde = casilla(ev); try { rejilla.setPointerCapture(puntero); } catch (e) {} });
    rejilla.addEventListener("pointermove", (ev) => {
      if (ev.pointerId !== puntero) return;
      const t = recta(desde, casilla(ev)); if (punto(t) && !trazo) return;
      if (trazo && t.join() === trazo.join()) return;
      inicio = null; trazo = t; pintar();
    });
    rejilla.addEventListener("pointerup", (ev) => {
      if (ev.pointerId !== puntero) return;
      const t = trazo, d = desde; puntero = desde = trazo = null;
      foco(d[0], d[1], false);
      if (t) { if (punto(t)) pintar(); else probar(t); } else pulsar(d);
    });
    rejilla.addEventListener("pointercancel", () => { puntero = desde = trazo = null; pintar(); });

    /* ---------- Teclado ---------- */
    let cursor = [0, 0];
    function foco(f, c, enfocar) { celdas[cursor[0]][cursor[1]].tabIndex = -1; cursor = [f, c]; const n = celdas[f][c]; n.tabIndex = 0; if (enfocar) n.focus(); }
    rejilla.addEventListener("keydown", (ev) => {
      const m = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[ev.key];
      if (m) {
        const f = cursor[0] + m[0], c = cursor[1] + m[1];
        if (f >= 0 && f < N && c >= 0 && c < N) { foco(f, c, true); if (inicio) { trazo = recta(inicio, cursor); pintar(); } }
      } else if (ev.key === "Enter" || ev.key === " ") { trazo = null; pulsar(cursor.slice()); }
      else if (ev.key === "Escape" && inicio) { inicio = trazo = null; pintar(); }
      else return;
      ev.preventDefault();
    });

    pintar();
  }
  document.querySelectorAll(".sopa").forEach(iniciar);
})();
