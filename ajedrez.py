"""Reglas del ajedrez y una computadora sencilla. Solo librería estándar.

El tablero es una lista de 64 casillas: el índice 0 es a8 y el 63 es h1.
Las piezas blancas van en mayúscula (PNBRQK) y las negras en minúscula.
"""
import random

INICIAL = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
COLUMNAS = "abcdefgh"
VALORES = {"p": 100, "n": 300, "b": 320, "r": 500, "q": 900, "k": 0}
LETRAS_ES = {"n": "C", "b": "A", "r": "T", "q": "D", "k": "R", "p": ""}

SALTOS = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
RECTAS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIAGONALES = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def nombre(i):
    return COLUMNAS[i % 8] + str(8 - i // 8)


def indice(casilla):
    return (8 - int(casilla[1])) * 8 + COLUMNAS.index(casilla[0])


def color(pieza):
    return "w" if pieza.isupper() else "b"


def rival(turno):
    return "b" if turno == "w" else "w"


def leer_fen(fen):
    partes = fen.split()
    tablero = []
    for c in partes[0]:
        if c.isdigit():
            tablero += [""] * int(c)
        elif c != "/":
            tablero.append(c)
    if len(tablero) != 64:
        raise ValueError("FEN inválido")
    partes += ["w", "-", "-", "0", "1"][len(partes) - 1:]
    return {
        "tablero": tablero,
        "turno": partes[1],
        "enroques": "" if partes[2] == "-" else partes[2],
        "alpaso": None if partes[3] == "-" else indice(partes[3]),
        "medias": int(partes[4]),
        "numero": int(partes[5]),
    }


def escribir_fen(e):
    filas = []
    for f in range(8):
        texto, vacias = "", 0
        for p in e["tablero"][f * 8:f * 8 + 8]:
            if p:
                texto += (str(vacias) if vacias else "") + p
                vacias = 0
            else:
                vacias += 1
        filas.append(texto + (str(vacias) if vacias else ""))
    alpaso = "-" if e["alpaso"] is None else nombre(e["alpaso"])
    return " ".join(["/".join(filas), e["turno"], e["enroques"] or "-", alpaso,
                     str(e["medias"]), str(e["numero"])])


def _desde(i, df, dc):
    f, c = i // 8 + df, i % 8 + dc
    return f * 8 + c if 0 <= f < 8 and 0 <= c < 8 else None


def atacada(tablero, casilla, por):
    """¿El bando `por` ataca esta casilla?"""
    def es(i, letra):
        p = tablero[i]
        return p != "" and color(p) == por and p.lower() in letra

    # Un peón blanco ataca hacia arriba, así que se busca una fila más abajo.
    df = 1 if por == "w" else -1
    for dc in (-1, 1):
        i = _desde(casilla, df, dc)
        if i is not None and es(i, "p"):
            return True
    for saltos, letra in ((SALTOS, "n"), (RECTAS + DIAGONALES, "k")):
        for d in saltos:
            i = _desde(casilla, *d)
            if i is not None and es(i, letra):
                return True
    for direcciones, letras in ((RECTAS, "rq"), (DIAGONALES, "bq")):
        for d in direcciones:
            i = _desde(casilla, *d)
            while i is not None:
                if tablero[i]:
                    if es(i, letras):
                        return True
                    break
                i = _desde(i, *d)
    return False


def rey_de(tablero, turno):
    pieza = "K" if turno == "w" else "k"
    return tablero.index(pieza) if pieza in tablero else None


def en_jaque(e, turno=None):
    turno = turno or e["turno"]
    rey = rey_de(e["tablero"], turno)
    return rey is not None and atacada(e["tablero"], rey, rival(turno))


def _seudolegales(e):
    """Jugadas según cómo se mueve cada pieza, sin mirar si el rey queda en jaque."""
    t, turno = e["tablero"], e["turno"]
    for i, pieza in enumerate(t):
        if not pieza or color(pieza) != turno:
            continue
        tipo = pieza.lower()
        if tipo == "p":
            df = -1 if turno == "w" else 1
            inicio, final = (6, 0) if turno == "w" else (1, 7)
            destinos = []
            uno = _desde(i, df, 0)
            if uno is not None and not t[uno]:
                destinos.append((uno, ""))
                dos = _desde(i, 2 * df, 0)
                if i // 8 == inicio and not t[dos]:
                    destinos.append((dos, "doble"))
            for dc in (-1, 1):
                d = _desde(i, df, dc)
                if d is None:
                    continue
                if t[d] and color(t[d]) != turno:
                    destinos.append((d, ""))
                elif d == e["alpaso"]:
                    destinos.append((d, "alpaso"))
            for d, marca in destinos:
                if d // 8 == final:
                    for nueva in "qrbn":
                        yield (i, d, nueva, "coronacion")
                else:
                    yield (i, d, "", marca)
        elif tipo in "nk":
            for paso in (SALTOS if tipo == "n" else RECTAS + DIAGONALES):
                d = _desde(i, *paso)
                if d is not None and (not t[d] or color(t[d]) != turno):
                    yield (i, d, "", "")
            if tipo == "k":
                yield from _enroques(e, i)
        else:
            direcciones = {"r": RECTAS, "b": DIAGONALES, "q": RECTAS + DIAGONALES}[tipo]
            for paso in direcciones:
                d = _desde(i, *paso)
                while d is not None:
                    if not t[d]:
                        yield (i, d, "", "")
                    else:
                        if color(t[d]) != turno:
                            yield (i, d, "", "")
                        break
                    d = _desde(d, *paso)


def _enroques(e, i):
    t, turno = e["tablero"], e["turno"]
    base = 56 if turno == "w" else 0
    enemigo = rival(turno)
    if i != base + 4 or atacada(t, i, enemigo):
        return
    torre = "R" if turno == "w" else "r"
    corto, largo = ("K", "Q") if turno == "w" else ("k", "q")
    if (corto in e["enroques"] and t[base + 7] == torre
            and not t[base + 5] and not t[base + 6]
            and not atacada(t, base + 5, enemigo)
            and not atacada(t, base + 6, enemigo)):
        yield (i, base + 6, "", "enroque")
    if (largo in e["enroques"] and t[base] == torre
            and not t[base + 1] and not t[base + 2] and not t[base + 3]
            and not atacada(t, base + 2, enemigo)
            and not atacada(t, base + 3, enemigo)):
        yield (i, base + 2, "", "enroque")


def aplicar(e, jugada):
    origen, destino, nueva, marca = jugada
    t = e["tablero"][:]
    pieza, capturada = t[origen], t[destino]
    t[origen] = ""
    t[destino] = pieza
    if nueva:
        t[destino] = nueva.upper() if pieza.isupper() else nueva
    if marca == "alpaso":
        t[destino + (8 if e["turno"] == "w" else -8)] = ""
        capturada = "p"
    if marca == "enroque":
        desde, hasta = ((destino + 1, destino - 1) if destino % 8 == 6
                        else (destino - 2, destino + 1))
        t[hasta], t[desde] = t[desde], ""

    enroques = e["enroques"]
    for casilla, perdidos in ((60, "KQ"), (4, "kq"), (63, "K"), (56, "Q"), (7, "k"), (0, "q")):
        if casilla in (origen, destino):
            for letra in perdidos:
                enroques = enroques.replace(letra, "")
    return {
        "tablero": t,
        "turno": rival(e["turno"]),
        "enroques": enroques,
        "alpaso": (origen + destino) // 2 if marca == "doble" else None,
        "medias": 0 if capturada or pieza.lower() == "p" else e["medias"] + 1,
        "numero": e["numero"] + (e["turno"] == "b"),
    }


def legales(e):
    return [j for j in _seudolegales(e) if not en_jaque(aplicar(e, j), e["turno"])]


def material_insuficiente(tablero):
    resto = [p.lower() for p in tablero if p and p.lower() != "k"]
    return not resto or (len(resto) == 1 and resto[0] in "bn")


def clave(e):
    """Lo que define una posición repetida: piezas, turno, enroques y al paso."""
    return " ".join(escribir_fen(e).split()[:4])


def estado(e, historia=()):
    if not legales(e):
        return "mate" if en_jaque(e) else "ahogado"
    if rey_de(e["tablero"], "w") is not None and rey_de(e["tablero"], "b") is not None:
        if material_insuficiente(e["tablero"]):
            return "material"
        if e["medias"] >= 100:
            return "cincuenta"
        if list(historia).count(clave(e)) >= 3:
            return "repeticion"
    return "jaque" if en_jaque(e) else "juego"


def notacion(e, jugada):
    """Anotación algebraica en español (R, D, T, A, C)."""
    origen, destino, nueva, marca = jugada
    t = e["tablero"]
    tipo = t[origen].lower()
    if marca == "enroque":
        texto = "O-O" if destino % 8 == 6 else "O-O-O"
    else:
        captura = bool(t[destino]) or marca == "alpaso"
        texto = LETRAS_ES[tipo]
        if tipo == "p":
            if captura:
                texto += nombre(origen)[0]
        else:
            otras = [j[0] for j in legales(e)
                     if j[1] == destino and j[0] != origen and t[j[0]] == t[origen]]
            if otras:
                if all(o % 8 != origen % 8 for o in otras):
                    texto += nombre(origen)[0]
                elif all(o // 8 != origen // 8 for o in otras):
                    texto += nombre(origen)[1]
                else:
                    texto += nombre(origen)
        texto += ("x" if captura else "") + nombre(destino)
        if nueva:
            texto += "=" + LETRAS_ES[nueva]
    siguiente = aplicar(e, jugada)
    if en_jaque(siguiente):
        texto += "+" if legales(siguiente) else "#"
    return texto


def resumen(e, historia=()):
    """Todo lo que la página necesita saber de una posición."""
    rey = rey_de(e["tablero"], e["turno"])
    return {
        "fen": escribir_fen(e),
        "clave": clave(e),
        "tablero": e["tablero"],
        "turno": e["turno"],
        "estado": estado(e, historia),
        "rey_en_jaque": nombre(rey) if en_jaque(e) else None,
        "jugadas": [{"de": nombre(o), "a": nombre(d), "nueva": n, "marca": m}
                    for o, d, n, m in legales(e)],
    }


def mover(fen, de, a, nueva="", historia=()):
    e = leer_fen(fen)
    for j in legales(e):
        if nombre(j[0]) == de and nombre(j[1]) == a and (not j[2] or j[2] == (nueva or "q")):
            siguiente = aplicar(e, j)
            r = resumen(siguiente, list(historia) + [clave(siguiente)])
            r["jugada"] = {"de": de, "a": a, "marca": j[3], "san": notacion(e, j),
                           "pieza": e["tablero"][j[0]],
                           "capturada": e["tablero"][j[1]] or ("p" if j[3] == "alpaso" else "")}
            return r
    raise ValueError("Esa jugada no es legal")


# --- Computadora -----------------------------------------------------------

def _puntos(e):
    """Ventaja del bando que mueve."""
    total = 0
    for i, p in enumerate(e["tablero"]):
        if not p:
            continue
        tipo = p.lower()
        centro = 7 - int(abs(3.5 - i % 8) + abs(3.5 - i // 8))
        valor = VALORES[tipo] + (0 if tipo == "k" else centro * (6 if tipo in "pnb" else 2))
        total += valor if color(p) == e["turno"] else -valor
    return total


def _negamax(e, profundidad, alfa, beta):
    if profundidad == 0:
        return _puntos(e)
    jugadas = legales(e)
    if not jugadas:
        return -100000 - profundidad if en_jaque(e) else 0
    jugadas.sort(key=lambda j: e["tablero"][j[1]] == "")
    for j in jugadas:
        valor = -_negamax(aplicar(e, j), profundidad - 1, -beta, -alfa)
        if valor >= beta:
            return beta
        alfa = max(alfa, valor)
    return alfa


def elegir(fen, nivel="facil", historia=()):
    e = leer_fen(fen)
    jugadas = legales(e)
    if not jugadas:
        raise ValueError("No hay jugadas")
    random.shuffle(jugadas)
    if nivel == "facil":
        capturas = [j for j in jugadas if e["tablero"][j[1]]]
        j = random.choice(capturas) if capturas and random.random() < 0.5 else jugadas[0]
    else:
        j = max(jugadas, key=lambda x: -_negamax(aplicar(e, x), 2, -200000, 200000))
    return mover(fen, nombre(j[0]), nombre(j[1]), j[2], historia)
