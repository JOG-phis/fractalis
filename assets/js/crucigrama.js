/* Crucigrama interactivo de Fractalis.
   Lee los datos que la plantilla (layouts/partials/fractalis/pasatiempo.html) deja en <script class="pas-datos">.
   Cómo se juega: hay una palabra activa, con su definición en la tarjeta. Al completarla se corrige sola: si es
   correcta, queda fijada en verde; si no, se avisa sin decir qué letra falla.
   Las letras las recibe un único campo invisible colocado sobre la casilla del cursor: así funciona igual con el
   teclado del ordenador y con el del móvil, y para los lectores de pantalla es un solo campo con su descripción.
   La partida se guarda solo en el navegador (localStorage).  ?lista=1 abre el crucigrama con la lista de palabras. */
(function () {
  "use strict";
  const COLORES = 5;   // .pas-c0 … .pas-c4 en pasatiempos.css
  const PISTAS = 2;    // letras que se pueden pedir por palabra antes de ofrecer «Ver la palabra»
  const RELLENO = " "; // el campo nunca está vacío: así se detecta también el borrado con el teclado del móvil

  const el = (tag, clase, texto) => { const n = document.createElement(tag); if (clase) n.className = clase; if (texto != null) n.textContent = texto; return n; };
  const boton = (clase, texto, accion) => { const b = el("button", clase, texto); b.type = "button"; b.addEventListener("click", accion); return b; };
  const poner = (t, v) => t.replace(/%([a-z])/g, (m, k) => (k in v ? v[k] : m));
  const letra = (c) => { c = c.toUpperCase(); return c === "Ñ" ? c : c.normalize("NFD").charAt(0); };

  function iniciar(app) {
    const datos = JSON.parse(app.querySelector(".pas-datos").textContent);
    const T = datos.textos, P = datos.palabras, TOTAL = P.length;

    /* ---------- Casillas: clave «fila,columna» ---------- */
    const casillas = {}; // clave -> { sol, num, pal: { H: i, V: i } }
    P.forEach((p, i) => {
      p.k = Array.from(p.p, (_, j) => (p.dir === "H" ? `${p.f},${p.c + j}` : `${p.f + j},${p.c}`));
      p.k.forEach((k, j) => { const c = casillas[k] || (casillas[k] = { pal: {} }); c.sol = p.p[j]; c.pal[p.dir] = i; });
      casillas[p.k[0]].num = p.n;
    });
    const nombre = (i) => poner(P[i].dir === "H" ? T.horizontal : T.vertical, { n: P[i].n });

    /* ---------- Partida guardada ---------- */
    let firma = 0; // si cambia el crucigrama, la partida antigua no vale
    for (const c of P.map((p) => p.p + p.k[0]).join()) firma = (firma * 31 + c.charCodeAt(0)) | 0;
    const CLAVE = "fractalis-crucigrama:" + app.dataset.id;
    const vacia = () => ({ firma, activa: 0, pos: 0, letras: {}, fijas: {}, hechas: {}, pistas: {}, fallos: 0, lista: false });
    let E = vacia();
    try { const g = JSON.parse(localStorage.getItem(CLAVE)); if (g && g.firma === firma) E = Object.assign(E, g); } catch (e) {}
    try { if (new URLSearchParams(location.search).get("lista") === "1") E.lista = true; } catch (e) {}
    const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(E)); } catch (e) {} };
    // E.letras[k] = letra escrita · E.fijas[k] = puesta con una pista · E.hechas[i] = true o "vista" · E.pistas[i] = letras pedidas
    const hechas = () => Object.keys(E.hechas).length;
    const bloqueada = (k) => k in E.fijas || Object.values(casillas[k].pal).some((i) => i in E.hechas);
    const completa = (i) => P[i].k.every((k) => E.letras[k]);
    const correcta = (i) => P[i].k.every((k) => E.letras[k] === casillas[k].sol);

    /* ---------- Estructura ---------- */
    const barra = el("div", "pas-barra"), progreso = el("div", "pas-progreso"), carril = el("span", "pas-carril");
    const relleno = el("span", "pas-relleno"), cuenta = el("span", "pas-cuenta");
    carril.append(relleno); progreso.append(carril, cuenta);
    const bLista = boton("pas-boton", "", () => { E.lista = !E.lista; guardar(); pintar(); });
    let seguro = 0, avance = 0, fallada = "", predictivo = "";
    const bReiniciar = boton("pas-boton", T.reiniciar, () => {
      if (!seguro) { bReiniciar.textContent = T.reiniciar_seguro; seguro = setTimeout(() => { seguro = 0; bReiniciar.textContent = T.reiniciar; }, 4000); return; }
      clearTimeout(seguro); seguro = 0; bReiniciar.textContent = T.reiniciar;
      clearTimeout(avance); const lista = E.lista; E = vacia(); E.lista = lista; fallada = ""; decir(""); guardar(); pintar();
    });
    barra.append(progreso, bLista, bReiniciar);

    const lista = el("div", "pas-lista"), listaUl = el("ul"); lista.lang = "es"; lista.append(el("p", "pas-lista-titulo", T.lista_titulo), listaUl);
    const enLista = P.map((p, i) => ({ i, t: p.t })).sort((a, b) => a.t.localeCompare(b.t, "es")).map(({ i, t }) => { const li = el("li", "", t); listaUl.append(li); return [i, li]; });

    const fin = el("div", "pas-fin"), finTexto = el("p"); fin.setAttribute("role", "status"); fin.append(el("p", "pas-fin-titulo", T.fin_titulo), finTexto);

    // Tarjeta: todas las definiciones ocupan la misma casilla, así la cuadrícula no se mueve al cambiar de palabra
    const tarjeta = el("div", "pas-tarjeta"), cab = el("div", "pas-tarjeta-cab"), num = el("span", "pas-tarjeta-num");
    const bAnt = boton("pas-flecha", "‹", () => ir(siguiente(-1), true)), bSig = boton("pas-flecha", "›", () => ir(siguiente(1), true));
    bAnt.setAttribute("aria-label", T.anterior); bSig.setAttribute("aria-label", T.siguiente);
    const bPista = boton("pas-boton pas-pista", "", pista);
    cab.append(bAnt, num, bSig, bPista);
    const textos = el("div", "pas-textos"); textos.lang = "es";
    const enTarjeta = P.map((p, i) => {
      const caja = el("div", "pas-texto"), d = el("p"); d.innerHTML = p.d; d.id = `cruci-def-${i}`;
      const letras = el("div", "pas-casillas cruci-letras"); letras.style.setProperty("--l", p.p.length); letras.setAttribute("aria-hidden", "true");
      p.k.forEach((k, j) => { const s = el("span"); s.addEventListener("click", () => ir(i, true, j)); letras.append(s); });
      caja.append(d, letras); textos.append(caja); return { caja, letras };
    });
    tarjeta.append(cab, textos);
    [bAnt, bSig, bPista].forEach((b) => b.addEventListener("pointerdown", (ev) => ev.preventDefault())); // no cierra el teclado del móvil

    // Cuadrícula
    const tablero = el("div", "cruci-tablero"); tablero.style.setProperty("--cols", datos.cols); tablero.style.setProperty("--filas", datos.filas);
    tablero.style.gridTemplateRows = `repeat(${datos.filas}, 1fr)`;
    const celdas = {};
    for (const k in casillas) {
      const [f, c] = k.split(",").map(Number), n = el("div", "cruci-celda"), l = el("span");
      n.style.gridArea = `${f + 1} / ${c + 1}`; n.setAttribute("aria-hidden", "true");
      if (casillas[k].num) n.append(el("span", "cruci-num", casillas[k].num));
      n.append(l); n.addEventListener("pointerdown", (ev) => ev.preventDefault()); n.addEventListener("click", () => pulsar(k));
      tablero.append(n); celdas[k] = { n, l };
    }
    const entrada = el("input", "cruci-entrada"); entrada.type = "text"; entrada.lang = "es";
    for (const [a, v] of [["autocomplete", "off"], ["autocorrect", "off"], ["autocapitalize", "characters"], ["spellcheck", "false"], ["enterkeyhint", "next"]]) entrada.setAttribute(a, v);
    tablero.append(entrada);
    const mensaje = el("p", "pas-mensaje"); mensaje.setAttribute("role", "status");
    const juego = el("div", "pas-juego"); juego.append(tarjeta, tablero, mensaje);

    const panel = el("div", "pas-panel"), enPanel = [];
    for (const d of ["H", "V"]) {
      const defs = el("ol", "pas-defs"); defs.lang = "es";
      P.forEach((p, i) => {
        if (p.dir !== d) return;
        const li = el("li"), b = boton("pas-def", null, () => ir(i, true)), t = el("span", "pas-def-texto"), s = el("span"), w = el("strong", "pas-def-palabra");
        s.innerHTML = p.d; t.append(s, w); b.append(el("span", "pas-def-num", p.n), t); li.append(b); defs.append(li); enPanel[i] = { b, w };
      });
      panel.append(el("h2", "cruci-defs-titulo", d === "H" ? T.horizontales : T.verticales), defs);
    }
    const cuerpo = el("div", "pas-cuerpo"); cuerpo.append(juego, panel);
    app.append(barra, lista, fin, cuerpo);

    /* ---------- Dibujo ---------- */
    const decir = (t, clase) => { mensaje.textContent = t; mensaje.className = "pas-mensaje" + (clase ? " pas-" + clase : ""); };
    function pintar() {
      const n = hechas(), a = E.activa, kCursor = P[a].k[E.pos], enPalabra = new Set(P[a].k);
      relleno.style.width = (100 * n) / TOTAL + "%"; cuenta.textContent = poner(T.progreso, { n, t: TOTAL });
      bLista.textContent = E.lista ? T.lista_ocultar : T.lista_ver; bLista.setAttribute("aria-expanded", E.lista); lista.hidden = !E.lista;
      enLista.forEach(([i, li]) => li.classList.toggle("pas-tachada", i in E.hechas));
      num.textContent = nombre(a);
      bPista.hidden = a in E.hechas; bPista.textContent = (E.pistas[a] || 0) < PISTAS ? T.pista : T.ver_palabra;
      for (const k in celdas) {
        const { n: c, l } = celdas[k]; l.textContent = E.letras[k] || "";
        c.classList.toggle("cruci-en-palabra", enPalabra.has(k)); c.classList.toggle("cruci-cursor", k === kCursor);
        c.classList.toggle("cruci-fija", k in E.fijas); c.classList.toggle("cruci-hecha", Object.values(casillas[k].pal).some((i) => i in E.hechas));
      }
      enTarjeta.forEach(({ caja, letras }, i) => {
        caja.classList.toggle("pas-activa", i === a);
        if (i !== a) return;
        Array.from(letras.children).forEach((s, j) => { const k = P[i].k[j]; s.textContent = E.letras[k] || ""; s.className = (k in E.fijas ? "cruci-fija " : "") + (j === E.pos ? "cruci-cursor" : ""); });
        letras.classList.toggle("pas-resuelta", i in E.hechas);
      });
      enPanel.forEach(({ b, w }, i) => {
        b.classList.toggle("pas-activa", i === a); b.classList.toggle("pas-hecha", i in E.hechas); b.classList.toggle("pas-c" + (i % COLORES), i in E.hechas);
        if (i === a) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
        w.textContent = i in E.hechas ? P[i].t : "";
      });
      entrada.style.gridArea = celdas[kCursor].n.style.gridArea;
      entrada.setAttribute("aria-label", poner(T.casilla, { w: nombre(a), n: E.pos + 1, t: P[a].k.length, l: E.letras[kCursor] || T.vacia }));
      entrada.setAttribute("aria-describedby", `cruci-def-${a}`);
      fin.hidden = n < TOTAL;
      if (n === TOTAL) {
        const h = P.filter((_, i) => E.pistas[i] || E.hechas[i] === "vista").length;
        finTexto.textContent = poner(T.fin, { t: TOTAL, s: TOTAL - h, h, f: E.fallos });
      }
    }

    /* ---------- Moverse ---------- */
    const siguiente = (d) => (E.activa + d + TOTAL) % TOTAL;
    function enfocar() { entrada.focus({ preventScroll: true }); limpiar(); requestAnimationFrame(aLaVista); }
    function aLaVista() { // que la casilla del cursor no quede tapada por la tarjeta ni por el teclado del móvil
      const r = celdas[P[E.activa].k[E.pos]].n.getBoundingClientRect(), v = window.visualViewport, t = tarjeta.getBoundingClientRect();
      const arriba = Math.max(v ? v.offsetTop : 0, getComputedStyle(tarjeta).position === "sticky" && t.top < r.top ? t.bottom : 0) + 6;
      const abajo = (v ? v.offsetTop + v.height : innerHeight) - 6;
      const d = r.top < arriba ? r.top - arriba : r.bottom > abajo ? r.bottom - abajo : 0;
      if (d) scrollBy({ top: d, behavior: "instant" });
    }
    if (window.visualViewport) visualViewport.addEventListener("resize", () => { if (document.activeElement === entrada) aLaVista(); });
    function ir(i, conFoco, j) { // activa la palabra i; j: letra en la que se pone el cursor
      clearTimeout(avance); decir("");
      // Al principio, aunque la primera letra ya esté fijada por un cruce (se puede escribir la palabra entera o solo lo que
      // falta, ver escribir()); si se había dejado a medias, en el primer hueco
      const K = P[i].k, aMedias = K.some((k) => E.letras[k] && !bloqueada(k)), hueco = K.findIndex((k) => !E.letras[k]);
      predictivo = ""; E.activa = i; E.pos = j != null ? j : aMedias ? Math.max(0, hueco) : 0;
      guardar(); pintar();
      if (conFoco) {
        const t = juego.getBoundingClientRect(); // desde la lista de definiciones (debajo, en el móvil) se vuelve a la cuadrícula
        if (t.bottom < 120 || t.top > innerHeight - 120) juego.scrollIntoView({ block: "start", behavior: "instant" });
        enfocar();
      }
    }
    function pulsar(k) {
      const c = casillas[k].pal, a = P[E.activa], actual = a.k.indexOf(k);
      let i;
      if (actual >= 0 && E.pos === actual && "H" in c && "V" in c) i = c[a.dir === "H" ? "V" : "H"]; // segunda pulsación: cambia de dirección
      else if (actual >= 0) i = E.activa;
      else i = a.dir in c ? c[a.dir] : c[a.dir === "H" ? "V" : "H"];
      ir(i, true, P[i].k.indexOf(k));
    }
    function mover(df, dc) { // flechas: si la casilla se cruza con otra palabra en esa dirección, cambia a ella
      const k = P[E.activa].k[E.pos], c = casillas[k].pal, d = dc ? "H" : "V";
      if (P[E.activa].dir !== d && d in c) return ir(c[d], false, P[c[d]].k.indexOf(k));
      let [f, col] = k.split(",").map(Number);
      for (f += df, col += dc; f >= 0 && col >= 0 && f < datos.filas && col < datos.cols; f += df, col += dc) { // salta los huecos en blanco
        const q = casillas[`${f},${col}`]; if (!q) continue;
        const i = d in q.pal ? q.pal[d] : Object.values(q.pal)[0]; return ir(i, false, P[i].k.indexOf(`${f},${col}`));
      }
    }

    /* ---------- Escribir ---------- */
    const limpiar = () => { entrada.value = RELLENO; try { entrada.setSelectionRange(1, 1); } catch (e) {} };
    function escribir(l) {
      const a = E.activa, K = P[a].k;
      if (a in E.hechas) return;
      // Sobre una letra ya fijada: si se escribe esa misma, se avanza; si es otra, va a la siguiente casilla libre
      while (E.pos < K.length && bloqueada(K[E.pos])) { if (casillas[K[E.pos]].sol === l) { E.pos = Math.min(E.pos + 1, K.length - 1); return acabar(a); } if (E.pos === K.length - 1) return; E.pos++; }
      E.letras[K[E.pos]] = l; const k = K[E.pos];
      if (E.pos < K.length - 1) E.pos++;
      decir(""); acabar(a, k);
    }
    function acabar(a, k) { // corrige la palabra activa y, si también se ha completado bien, la que se cruza en la casilla k
      if (k) Object.values(casillas[k].pal).forEach((i) => { if (i !== a && !(i in E.hechas) && correcta(i)) E.hechas[i] = true; });
      if (correcta(a)) return resolver(a, true);
      if (completa(a)) {
        const intento = a + ":" + P[a].k.map((x) => E.letras[x]).join("");
        if (intento !== fallada) { fallada = intento; E.fallos++; }
        decir(T.mal, "mal");
      }
      guardar(); pintar(); aLaVista();
    }
    function resolver(i, como) {
      P[i].k.forEach((k) => { E.letras[k] = casillas[k].sol; });
      E.hechas[i] = como;
      P.forEach((_, x) => { if (!(x in E.hechas) && correcta(x)) E.hechas[x] = como === "vista" ? "vista" : true; }); // cruces que quedan completos
      decir(poner(como === "vista" ? T.vista : T.ok, { p: P[i].t }), "bien"); guardar(); pintar();
      clearTimeout(avance);
      if (hechas() < TOTAL) avance = setTimeout(() => { // pasa a la siguiente palabra sin resolver
        let s = i; do s = (s + 1) % TOTAL; while (s in E.hechas);
        const foco = document.activeElement === entrada, m = mensaje.textContent; ir(s, false); decir(m, "bien"); if (foco) enfocar();
      }, 1200);
      else { entrada.blur(); fin.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" }); }
    }
    function borrar() {
      const K = P[E.activa].k; if (E.activa in E.hechas) return;
      if (!E.letras[K[E.pos]] || bloqueada(K[E.pos])) { if (E.pos > 0) E.pos--; }
      if (!bloqueada(K[E.pos])) delete E.letras[K[E.pos]];
      decir(""); guardar(); pintar();
    }
    function pista() {
      const a = E.activa, K = P[a].k, n = (E.pistas[a] || 0) + 1;
      if (a in E.hechas) return;
      if (n > PISTAS) return resolver(a, "vista");
      const mal = (j) => E.letras[K[j]] !== casillas[K[j]].sol, j = mal(E.pos) ? E.pos : K.findIndex((_, x) => mal(x)), k = K[j];
      E.pistas[a] = n; E.letras[k] = casillas[k].sol; E.fijas[k] = 1;
      const hueco = K.findIndex((x) => !E.letras[x]); if (hueco >= 0) E.pos = hueco;
      decir(""); acabar(a, k);
    }

    // predictivo: los teclados predictivos (Android) pueden mandar toda la palabra que llevan escrita, no solo la última letra
    entrada.addEventListener("input", (ev) => {
      let v = entrada.value.replace(/\s/g, "");
      if (ev.inputType === "insertCompositionText") {
        const d = (ev.data || "").trim();
        v = d.length > predictivo.length && d.startsWith(predictivo) ? d.slice(predictivo.length) : d;
        predictivo = d;
      } else predictivo = "";
      if (!entrada.value) borrar(); // se ha borrado el relleno: tecla de borrar del móvil
      else for (const c of v) { const l = letra(c); if (/^[A-ZÑ]$/.test(l)) escribir(l); }
      limpiar();
    });
    entrada.addEventListener("focus", () => { limpiar(); pintar(); });
    entrada.addEventListener("keydown", (ev) => {
      if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
      const m = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[ev.key];
      if (m) { mover(m[0], m[1]); limpiar(); aLaVista(); }
      else if (ev.key === "Backspace" || ev.key === "Delete") borrar();
      else if (ev.key === "Enter") ir(siguiente(ev.shiftKey ? -1 : 1), true);
      else if (ev.key === " ") pulsar(P[E.activa].k[E.pos]);
      else return; // Tab no se toca: sirve para salir de la cuadrícula
      ev.preventDefault();
    });

    pintar();
  }
  document.querySelectorAll(".cruci").forEach(iniciar);
})();
