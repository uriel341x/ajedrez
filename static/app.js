"use strict";
// La página solo dibuja. Las reglas del ajedrez están en ajedrez.py.

const $ = (id) => document.getElementById(id);
const COLUMNAS = "abcdefgh";
const NOMBRES = { k: "rey", q: "dama", r: "torre", b: "alfil", n: "caballo", p: "peón" };
const FEMENINAS = ["q", "r"];

const FORMAS = {
  p: '<path class="cuerpo" d="M17 20h11l-2 3c0 5 3 8 5 12H14c2-4 5-7 5-12z"/><circle class="cuerpo" cx="22.5" cy="14" r="6.5"/>',
  r: '<path class="cuerpo" d="M12 8h5v4h3.5V8h4v4H28V8h5v9l-4 3v11l3 4H13l3-4V20l-4-3z"/><path class="detalle" d="M17 20h11"/>',
  b: '<path class="cuerpo" d="M22.5 11c6 5 9 9 9 14 0 3-2 5-4 6l2 4h-14l2-4c-2-1-4-3-4-6 0-5 3-9 9-14z"/><circle class="cuerpo" cx="22.5" cy="8" r="3"/><path class="detalle" d="M25.5 18l-6 7"/>',
  q: '<path class="cuerpo" d="M9 14l6 14 .5-17 5 16 2-18 2 18 5-16 .5 17 6-14-4 21H13z"/><g class="cuerpo"><circle cx="8" cy="13" r="2.6"/><circle cx="15.5" cy="10" r="2.6"/><circle cx="22.5" cy="8" r="2.6"/><circle cx="29.5" cy="10" r="2.6"/><circle cx="37" cy="13" r="2.6"/></g>',
  k: '<path class="cuerpo" d="M22.5 17c3-5 14-4 14 4 0 5-6 8-6 14h-16c0-6-6-9-6-14 0-8 11-9 14-4z"/><path class="cuerpo" d="M21 3h3v4h4v3h-4v6h-3v-6h-4V7h4z"/>',
  n: '<path class="cuerpo" d="M13 35c0-9 6-12 9-17l-6 4c-3 2-7 1-7-2 0-3 4-6 7-11l2-1 1-4 5 4c8 1 13 9 13 18v9z"/><circle class="detalle" cx="19" cy="13.5" r=".8"/><path class="detalle" d="M28 13c3 3 5 7 5 12"/>',
};
const BASE = '<path class="cuerpo" d="M11 35h23v5H11z"/>';
const CORAZON = '<path d="M12 21C-6 9 6-3 12 6c6-9 18 3 0 15z"/>';
const ESTRELLA = '<svg class="estrella" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.6 7 .8-5.2 4.8 1.4 7.1L12 17.7l-6.2 3.6 1.4-7.1L2 9.4l7-.8z"/></svg>';

function dibujo(pieza) {
  const tipo = pieza.toLowerCase();
  const color = pieza === tipo ? "b" : "w";
  return `<svg class="pieza ${color}" viewBox="0 0 45 45" aria-hidden="true">${FORMAS[tipo]}${BASE}</svg>`;
}
function nombrePieza(pieza) {
  const tipo = pieza.toLowerCase();
  const blanca = pieza !== tipo;
  const color = FEMENINAS.includes(tipo) ? (blanca ? "blanca" : "negra") : (blanca ? "blanco" : "negro");
  return `${NOMBRES[tipo]} ${color}`;
}
const nombreCasilla = (i) => COLUMNAS[i % 8] + (8 - Math.floor(i / 8));
const esOscura = (i) => (Math.floor(i / 8) + (i % 8)) % 2 === 1;

function piezasDeFen(fen) {
  const t = [];
  for (const c of fen.split(" ")[0]) {
    if (c >= "1" && c <= "8") t.push(...Array(+c).fill(""));
    else if (c !== "/") t.push(c);
  }
  return t;
}

// En tu computadora responde app.py. Publicada en internet, Python corre en el navegador.
const ES_LOCAL = ["127.0.0.1", "localhost"].includes(location.hostname) && !location.search.includes("web");
let motor = null;
const pendientes = new Map();
let pedido = 0;

function pedirAlMotor(ruta, datos) {
  if (!motor) {
    motor = new Worker("motor.js");
    motor.onmessage = ({ data }) => {
      const p = pendientes.get(data.id);
      pendientes.delete(data.id);
      if (data.error) p.reject(new Error(data.error));
      else p.resolve(JSON.parse(data.json));
    };
    motor.onerror = () => {
      pendientes.forEach((p) => p.reject(new Error("No se pudo cargar Python")));
      pendientes.clear();
    };
  }
  return new Promise((resolve, reject) => {
    pendientes.set(++pedido, { resolve, reject });
    motor.postMessage({ id: pedido, ruta, datos });
  });
}

async function api(ruta, datos) {
  if (!ES_LOCAL) return pedirAlMotor(ruta, datos);
  const r = await fetch("/api/" + ruta, datos && { method: "POST", body: JSON.stringify(datos) });
  const json = await r.json();
  if (!r.ok) throw new Error(json.error);
  return json;
}

// ---------- Estado ----------
let lecciones = [];
let actual = 0;
let act = null;      // actividad en curso
let turnoCarga = 0;  // descarta respuestas que llegan tarde
let foco = 52;       // casilla con foco de teclado (e2)
const vistas = new Set(leerGuardado());

function leerGuardado() {
  try { return JSON.parse(localStorage.getItem("ajedrez-vistas")) || []; } catch { return []; }
}
function guardar() {
  try { localStorage.setItem("ajedrez-vistas", JSON.stringify([...vistas])); } catch { /* sin almacenamiento */ }
}

function decir(texto, clase = "") {
  $("mensaje").textContent = texto;
  $("mensaje").className = "mensaje " + clase;
}
function boton(texto, alPulsar, clase = "boton suave") {
  const b = document.createElement("button");
  b.type = "button";
  b.className = clase;
  b.textContent = texto;
  b.addEventListener("click", alPulsar);
  return b;
}

// ---------- Índice y lecciones ----------
function pintarIndice() {
  $("indice").replaceChildren(...lecciones.map((l, i) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.innerHTML = `${dibujo(l.icono)}<span class="nombre ${vistas.has(l.id) ? "visto" : ""}">${l.titulo}</span>`;
    if (i === actual) b.setAttribute("aria-current", "page");
    b.addEventListener("click", () => irA(i));
    li.append(b);
    return li;
  }));
  const total = lecciones.length;
  const n = lecciones.filter((l) => vistas.has(l.id)).length;
  $("avance").max = total;
  $("avance").value = n;
  $("avanceTexto").textContent = `${n} de ${total} lecciones`;
}

function irA(i, moverVista = true) {
  actual = Math.max(0, Math.min(i, lecciones.length - 1));
  const l = lecciones[actual];
  vistas.add(l.id);
  guardar();
  turnoCarga++;
  history.replaceState(null, "", "#" + l.id);
  pintarIndice();

  $("leccion").hidden = Boolean(l.final);
  $("final").hidden = !l.final;
  $("anterior").disabled = actual === 0;
  $("siguiente").disabled = actual === lecciones.length - 1;

  if (l.final) {
    pintarFinal(l.final);
  } else {
    $("titulo").textContent = l.titulo;
    $("texto").innerHTML = l.texto;
    $("figuras").replaceChildren(...l.figuras.map(pintarFigura));
    $("leccion").classList.toggle("sin-practica", !l.actividades.length);
    $("practica").hidden = !l.actividades.length;
    if (l.actividades.length) abrirActividad(0);
    else act = null;
  }
  $("indice").querySelector("[aria-current]").scrollIntoView({ block: "nearest", inline: "nearest" });
  if (moverVista) {
    window.scrollTo(0, 0);
    $("hoja").focus({ preventScroll: true });
  }
}

function pintarFigura(f) {
  const figura = document.createElement("figure");
  const tablero = document.createElement("div");
  tablero.className = "tablero";
  tablero.setAttribute("role", "img");
  tablero.setAttribute("aria-label", "Diagrama: " + f.pie);
  piezasDeFen(f.fen).forEach((p, i) => {
    const c = document.createElement("div");
    c.className = "casilla" + (esOscura(i) ? " oscura" : "") + (f.marcas.includes(nombreCasilla(i)) ? " marcada" : "");
    c.innerHTML = p ? dibujo(p) : "";
    tablero.append(c);
  });
  const pie = document.createElement("figcaption");
  pie.textContent = f.pie;
  figura.append(tablero, pie);
  return figura;
}

function pintarFinal(texto) {
  act = null;
  const flotantes = Array.from({ length: 16 }, (_, i) => {
    const lado = 16 + (i % 4) * 9;
    return `<svg class="flota" viewBox="0 0 24 24" aria-hidden="true" width="${lado}" height="${lado}" style="left:${(i * 37) % 97}%;animation-duration:${7 + (i % 5)}s;animation-delay:-${(i * 1.3) % 9}s">${CORAZON}</svg>`;
  }).join("");
  $("final").innerHTML = `${flotantes}<svg viewBox="0 0 24 24" aria-hidden="true">${CORAZON}</svg><h1></h1>`;
  $("final").querySelector("h1").textContent = texto;
  $("final").append(boton("Jugar una partida", () => irA(lecciones.findIndex((l) => l.id === "jugar")), "boton"));
}

// ---------- Actividades ----------
function abrirActividad(n) {
  const lista = lecciones[actual].actividades;
  const datos = lista[n];
  turnoCarga++;
  act = { datos, n, pos: null, elegida: null, ultima: [], ocupado: false };

  $("pestanas").replaceChildren(...(lista.length > 1 ? lista.map((a, i) => {
    const b = boton(a.titulo, () => abrirActividad(i));
    b.setAttribute("aria-pressed", String(i === n));
    return b;
  }) : []));
  $("orden").textContent = datos.orden;
  $("controles").replaceChildren();
  $("jugadas").replaceChildren();
  $("quiz").replaceChildren();
  $("coronar").hidden = true;
  $("zonaTablero").hidden = datos.tipo === "quiz";
  $("mensaje").hidden = datos.tipo === "quiz";
  decir("");

  if (datos.tipo === "quiz") return pintarQuiz(datos.preguntas);
  if (datos.tipo === "casillas") return iniciarCasillas();
  if (datos.tipo === "partida") prepararPartida();
  else $("controles").append(boton("Reiniciar", () => abrirActividad(act.n)));
  cargarPosicion(datos.fen);
}

async function cargarPosicion(fen) {
  const turno = turnoCarga;
  if (act.datos.tipo === "estrellas") act.metas ??= new Set(act.datos.metas);
  try {
    const pos = await api("posicion", { fen });
    if (turno !== turnoCarga) return;
    act.pos = pos;
    if (act.datos.tipo === "partida") {
      act.pila = [{ pos, san: null, ultima: [] }];
      estadoPartida();
    }
    pintarTablero();
  } catch {
    sinConexion();
  }
}
const sinConexion = () => decir(ES_LOCAL ? "No hay conexión con el programa. Comprueba que la ventana de app.py siga abierta." : "Algo falló. Vuelve a cargar la página.", "mal");

function pintarTablero() {
  const pos = act.pos;
  const piezas = pos ? pos.tablero : piezasDeFen(act.datos.fen);
  const destinos = new Set(pos && act.elegida ? pos.jugadas.filter((j) => j.de === act.elegida).map((j) => j.a) : []);
  const tenia = $("tablero").contains(document.activeElement);

  $("tablero").replaceChildren(...piezas.map((p, i) => {
    const nombre = nombreCasilla(i);
    const c = document.createElement("button");
    c.type = "button";
    c.tabIndex = i === foco ? 0 : -1;
    const clases = ["casilla"];
    if (esOscura(i)) clases.push("oscura");
    if (act.ultima.includes(nombre)) clases.push("ultima");
    if (pos?.rey_en_jaque === nombre) clases.push("jaque");
    if (act.elegida === nombre) clases.push("elegida");
    if (destinos.has(nombre)) clases.push("posible");
    if (p) clases.push("ocupada");
    c.className = clases.join(" ");
    const estrella = act.metas?.has(nombre);
    c.setAttribute("aria-label", [nombre, p && nombrePieza(p), estrella && "estrella", destinos.has(nombre) && "se puede mover aquí"].filter(Boolean).join(", "));
    c.innerHTML =
      (estrella ? ESTRELLA : "") + (p ? dibujo(p) : "") +
      (i % 8 === 0 ? `<span class="fil" aria-hidden="true">${nombre[1]}</span>` : "") +
      (i >= 56 ? `<span class="col" aria-hidden="true">${nombre[0]}</span>` : "");
    c.addEventListener("click", () => { foco = i; tocar(nombre); });
    return c;
  }));
  if (tenia) $("tablero").children[foco].focus();
}

$("tablero").addEventListener("keydown", (e) => {
  const paso = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -8, ArrowDown: 8 }[e.key];
  if (!paso) return;
  e.preventDefault();
  const nuevo = foco + paso;
  if (nuevo < 0 || nuevo > 63 || (Math.abs(paso) === 1 && Math.floor(nuevo / 8) !== Math.floor(foco / 8))) return;
  $("tablero").children[foco].tabIndex = -1;
  foco = nuevo;
  const c = $("tablero").children[foco];
  c.tabIndex = 0;
  c.focus();
});

function tocar(nombre) {
  if (act.datos.tipo === "casillas") return tocarCasilla(nombre);
  if (act.ocupado || !act.pos) return;
  $("coronar").hidden = true;

  const candidatas = act.pos.jugadas.filter((j) => j.de === act.elegida && j.a === nombre);
  if (candidatas.length > 1) return pedirCoronacion(act.elegida, nombre);
  if (candidatas.length) return jugar(act.elegida, nombre);

  const i = (8 - +nombre[1]) * 8 + COLUMNAS.indexOf(nombre[0]);
  const pieza = act.pos.tablero[i];
  const puede = act.pos.jugadas.some((j) => j.de === nombre);
  act.elegida = pieza && act.elegida !== nombre ? nombre : null;
  if (act.elegida) {
    const suya = (pieza === pieza.toUpperCase()) === (act.pos.turno === "w");
    let aviso = `${nombrePieza(pieza)} en ${nombre}.`;
    aviso = aviso[0].toUpperCase() + aviso.slice(1);
    if (!suya) aviso += ` Ahora juegan las ${act.pos.turno === "w" ? "blancas" : "negras"}.`;
    else if (!puede) aviso += " Ahora mismo no puede moverse.";
    decir(aviso);
  }
  pintarTablero();
}

function pedirCoronacion(de, a) {
  const blanca = act.pos.turno === "w";
  const titulo = document.createElement("p");
  titulo.textContent = "¿En qué se convierte tu peón?";
  $("coronar").replaceChildren(titulo, ...["q", "r", "b", "n"].map((t) => {
    const b = document.createElement("button");
    b.type = "button";
    b.setAttribute("aria-label", NOMBRES[t]);
    b.innerHTML = dibujo(blanca ? t.toUpperCase() : t);
    b.addEventListener("click", () => { $("coronar").hidden = true; jugar(de, a, t); });
    return b;
  }));
  $("coronar").hidden = false;
  $("coronar").querySelector("button").focus();
}

async function jugar(de, a, nueva = "") {
  const turno = turnoCarga;
  act.ocupado = true;
  try {
    const historia = act.pila ? act.pila.map((x) => x.pos.clave) : [];
    const pos = await api("mover", { fen: act.pos.fen, de, a, nueva, historia });
    if (turno !== turnoCarga) return;
    act.elegida = null;
    act.ultima = [de, a];
    const antes = act.pos;
    act.pos = pos;
    act.ocupado = false;
    if (act.datos.tipo === "estrellas") await trasEstrella(a);
    else if (act.datos.tipo === "reto") trasReto(antes);
    else if (act.datos.tipo === "partida") await trasPartida();
    else {
      decir(`Jugada ${pos.jugada.san}. Ahora juegan las ${pos.turno === "w" ? "blancas" : "negras"}.`);
      pintarTablero();
    }
  } catch {
    if (turno === turnoCarga) { act.ocupado = false; sinConexion(); }
  }
}

async function trasEstrella(casilla) {
  const turno = turnoCarga;
  const gano = act.metas.delete(casilla);
  act.movidas = (act.movidas || 0) + 1;
  // Siguen jugando las blancas.
  const partes = act.pos.fen.split(" ");
  partes[1] = "w";
  partes[3] = "-";
  act.ocupado = true;
  const pos = await api("posicion", { fen: partes.join(" ") });
  if (turno !== turnoCarga) return;
  act.pos = pos;
  act.ocupado = false;
  if (!act.metas.size) {
    act.ocupado = true;
    decir(`¡Todas las estrellas en ${act.movidas} jugadas! Pasa a la siguiente lección.`, "bien");
  } else {
    const faltan = act.metas.size === 1 ? "Falta 1 estrella." : `Faltan ${act.metas.size} estrellas.`;
    decir(gano ? `¡Muy bien! ${faltan}` : `${faltan} Si te atascas, pulsa Reiniciar.`, gano ? "bien" : "");
  }
  pintarTablero();
}

function trasReto(antes) {
  const { objetivo, exito, pista } = act.datos;
  const j = act.pos.jugada;
  const [tipo, pieza] = objetivo.split(":");
  const logrado = {
    mate: () => act.pos.estado === "mate",
    huir: () => j.pieza.toLowerCase() === "k",
    bloquear: () => j.pieza.toLowerCase() !== "k" && !j.capturada,
    capturar: () => j.capturada.toLowerCase() === pieza,
    enroque: () => j.marca === "enroque",
    alpaso: () => j.marca === "alpaso",
    coronacion: () => j.marca === "coronacion",
  }[tipo]();

  act.ocupado = true;
  pintarTablero();
  if (logrado) return decir(exito, "bien");
  decir("Es legal, pero no es lo que pide el reto. " + pista, "mal");
  const turno = turnoCarga;
  setTimeout(() => {
    if (turno !== turnoCarga) return;
    act.pos = antes;
    act.ultima = [];
    act.ocupado = false;
    pintarTablero();
  }, 1100);
}

// ---------- Encontrar casillas ----------
function iniciarCasillas() {
  act.aciertos = 0;
  act.meta = null;
  $("controles").append(boton("Empezar de nuevo", () => abrirActividad(act.n)));
  nuevaCasilla();
  pintarTablero();
}
function nuevaCasilla() {
  let c;
  do c = nombreCasilla(Math.floor(Math.random() * 64)); while (c === act.meta);
  act.meta = c;
  $("orden").textContent = `Toca la casilla ${c}  (${act.aciertos} de ${act.datos.cuantas})`;
}
function tocarCasilla(nombre) {
  if (act.aciertos >= act.datos.cuantas) return;
  if (nombre !== act.meta) return decir(`Esa es ${nombre}. Busca la columna ${act.meta[0]} y la fila ${act.meta[1]}.`, "mal");
  act.aciertos++;
  act.ultima = [nombre];
  if (act.aciertos < act.datos.cuantas) {
    decir("¡Correcto!", "bien");
    nuevaCasilla();
  } else {
    $("orden").textContent = `${act.aciertos} de ${act.datos.cuantas}`;
    decir("¡Ya sabes leer el tablero! Pasa a la siguiente lección.", "bien");
  }
  pintarTablero();
}

// ---------- Partida ----------
function prepararPartida() {
  const selector = document.createElement("select");
  selector.id = "rival";
  selector.innerHTML = '<option value="dos">2 jugadores</option><option value="facil">Computadora fácil</option><option value="media">Computadora más lista</option>';
  selector.value = prepararPartida.ultimo || "facil";
  selector.addEventListener("change", () => { prepararPartida.ultimo = selector.value; abrirActividad(act.n); });
  const etiqueta = document.createElement("label");
  etiqueta.htmlFor = "rival";
  etiqueta.textContent = "Rival";
  const deshacer = boton("Deshacer", deshacerJugada);
  deshacer.id = "deshacer";
  deshacer.disabled = true;
  $("controles").append(etiqueta, selector, boton("Nueva partida", () => abrirActividad(act.n)), deshacer);
}

function estadoPartida() {
  const { estado, turno } = act.pos;
  const quien = turno === "w" ? "blancas" : "negras";
  const otro = turno === "w" ? "negras" : "blancas";
  const textos = {
    juego: [`Juegan las ${quien}.`, ""],
    jaque: [`¡Jaque! Las ${quien} deben proteger a su rey.`, "mal"],
    mate: [`¡Jaque mate! Ganan las ${otro}.`, "bien"],
    ahogado: ["Ahogado: la partida termina en tablas.", "bien"],
    material: ["Tablas: no queda material para dar mate.", "bien"],
    cincuenta: ["Tablas por la regla de las 50 jugadas.", "bien"],
    repeticion: ["Tablas por triple repetición.", "bien"],
  };
  decir(...textos[estado]);
  act.ocupado = !["juego", "jaque"].includes(estado);
  $("deshacer").disabled = act.pila.length < 2;
  const sans = act.pila.slice(1).map((x) => x.san);
  const filas = [];
  for (let i = 0; i < sans.length; i += 2) {
    const li = document.createElement("li");
    li.textContent = `${i / 2 + 1}. ${sans[i]} ${sans[i + 1] || ""}`;
    filas.push(li);
  }
  $("jugadas").replaceChildren(...filas);
  $("jugadas").scrollTop = $("jugadas").scrollHeight;
}

function anotar() {
  act.pila.push({ pos: act.pos, san: act.pos.jugada.san, ultima: act.ultima });
  estadoPartida();
  pintarTablero();
}

async function trasPartida() {
  anotar();
  const nivel = $("rival").value;
  if (nivel === "dos" || act.ocupado) return;
  const turno = turnoCarga;
  act.ocupado = true;
  decir("La computadora está pensando…");
  const [pos] = await Promise.all([
    api("computadora", { fen: act.pos.fen, nivel, historia: act.pila.map((x) => x.pos.clave) }),
    new Promise((r) => setTimeout(r, 450)),
  ]);
  if (turno !== turnoCarga) return;
  act.pos = pos;
  act.ultima = [pos.jugada.de, pos.jugada.a];
  anotar();
}

function deshacerJugada() {
  turnoCarga++;
  // Contra la computadora se vuelve hasta tu turno.
  do act.pila.pop();
  while ($("rival").value !== "dos" && act.pila.length > 1 && act.pila.at(-1).pos.turno !== "w");
  const previo = act.pila.at(-1);
  act.pos = previo.pos;
  act.ultima = previo.ultima;
  act.elegida = null;
  $("coronar").hidden = true;
  estadoPartida();
  pintarTablero();
}

// ---------- Preguntas ----------
function pintarQuiz(preguntas) {
  let hechas = 0;
  let bien = 0;
  const resultado = document.createElement("p");
  resultado.className = "mensaje";
  resultado.setAttribute("role", "status");
  const bloques = preguntas.map((q) => {
    const campo = document.createElement("fieldset");
    const titulo = document.createElement("legend");
    titulo.textContent = q.p;
    const explica = document.createElement("p");
    explica.className = "mensaje";
    explica.setAttribute("role", "status");
    const opciones = q.o.map((texto, i) => boton(texto, () => {
      opciones.forEach((o) => { o.disabled = true; });
      opciones[q.c].classList.add("bien");
      const acerto = i === q.c;
      if (!acerto) opciones[i].classList.add("mal");
      explica.textContent = (acerto ? "¡Correcto! " : "Casi. ") + q.e;
      explica.classList.add(acerto ? "bien" : "mal");
      bien += acerto;
      if (++hechas === preguntas.length) {
        resultado.textContent = `Acertaste ${bien} de ${preguntas.length}. ${bien >= 6 ? "¡Ya puedes jugar!" : "Repasa lo que falló y vuelve a intentarlo."}`;
        resultado.append(document.createElement("br"), boton("Repetir preguntas", () => abrirActividad(act.n)));
      }
    }, "opcion"));
    campo.append(titulo, ...opciones, explica);
    return campo;
  });
  $("quiz").replaceChildren(...bloques, resultado);
}

// ---------- Arranque ----------
$("anterior").addEventListener("click", () => irA(actual - 1));
$("siguiente").addEventListener("click", () => irA(actual + 1));
window.addEventListener("hashchange", () => {
  const i = lecciones.findIndex((l) => "#" + l.id === location.hash);
  if (i >= 0 && i !== actual) irA(i);
});

$("titulo").textContent = "Preparando el tablero…";
api("lecciones").then((datos) => {
  lecciones = datos;
  const i = lecciones.findIndex((l) => "#" + l.id === location.hash);
  irA(Math.max(i, 0), false);
}).catch(() => {
  $("titulo").textContent = "No se pudo cargar";
  $("texto").textContent = ES_LOCAL ? "Abre la página con «Abrir ajedrez» o con python app.py, y deja esa ventana abierta." : "Revisa tu conexión a internet y vuelve a cargar la página.";
});
