"""Todo el contenido (versión de 5 minutos). Para cambiar un texto, edítalo aquí."""


def estrellas(pieza, fen, metas):
    return {"tipo": "estrellas", "titulo": pieza, "orden": "Toca los puntos y atrapa las estrellas.",
            "fen": fen, "metas": metas}


def figura(fen, pie, flechas=(), marcas=()):
    """Diagrama de ejemplo. Flecha "a1-a8" = movimiento; "x:e4-d5" = captura o ataque."""
    return {"fen": fen, "pie": pie, "flechas": list(flechas), "marcas": list(marcas)}


def leccion(id, titulo, icono, texto, actividad=None, figuras=(), **extra):
    return {"id": id, "titulo": titulo, "icono": icono, "texto": texto, "figuras": list(figuras),
            "actividades": [actividad] if actividad else [], **extra}


LECCIONES = [
    leccion("inicio", "Empecemos", "K",
            "<p>Las <strong>blancas</strong> empiezan y luego se turnan: una jugada cada quien.</p>"
            "<p>Para capturar, pon tu pieza donde está la del rival.</p>"
            "<p>El objetivo es atrapar al rey rival.</p>",
            {"tipo": "explorar", "titulo": "Tus piezas", "orden": "Toca una pieza para conocerla.",
             "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"},
            figuras=[
                figura("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w - - 0 1", "Así empieza la partida. Cada dama va en una casilla de su color.", marcas=["d1", "d8"]),
                figura("8/8/8/3p4/8/8/8/3R4 w - - 0 1", "Ejemplo de captura: la torre toma el lugar del peón.", ["x:d1-d5"]),
            ]),
    leccion("torre", "La torre", "R",
            "<p>En <strong>línea recta</strong>, lo que quiera. No salta.</p>"
            "<p>Sube, baja o va de lado. Empieza en una esquina.</p>",
            estrellas("La torre", "8/8/8/8/8/8/8/R7 w - - 0 1", ["a5", "e5"]),
            figuras=[
                figura("8/8/8/8/3R4/8/8/8 w - - 0 1", "Desde d4 la torre tiene cuatro caminos rectos.", ["d4-d8", "d4-d1", "d4-a4", "d4-h4"]),
            ]),
    leccion("alfil", "El alfil", "B",
            "<p>En <strong>diagonal</strong>, lo que quiera. Siempre pisa el mismo color.</p>"
            "<p>Tienes dos: uno de casillas claras y otro de oscuras. No salta.</p>",
            estrellas("El alfil", "8/8/8/8/8/8/8/2B5 w - - 0 1", ["f4", "d6"]),
            figuras=[
                figura("8/8/8/8/3B4/8/8/8 w - - 0 1", "Desde d4 el alfil tiene cuatro caminos en diagonal.", ["d4-a7", "d4-h8", "d4-a1", "d4-g1"]),
            ]),
    leccion("dama", "La dama", "Q",
            "<p><strong>Recto y diagonal</strong>. Es la más poderosa.</p>"
            "<p>Es una torre y un alfil juntos. No salta.</p>",
            estrellas("La dama", "8/8/8/8/8/8/8/3Q4 w - - 0 1", ["d5", "h5"]),
            figuras=[
                figura("8/8/8/8/3Q4/8/8/8 w - - 0 1", "Desde d4 la dama tiene ocho caminos.", ["d4-d8", "d4-d1", "d4-a4", "d4-h4", "d4-a7", "d4-h8", "d4-a1", "d4-g1"]),
            ]),
    leccion("rey", "El rey", "K",
            "<p><strong>Una sola casilla</strong>, hacia cualquier lado.</p>"
            "<p>Nunca puede ir donde lo ataquen. Cuídalo.</p>",
            estrellas("El rey", "8/8/8/8/8/8/8/4K3 w - - 0 1", ["e2", "f3"]),
            figuras=[
                figura("8/8/8/8/3K4/8/8/8 w - - 0 1", "Las ocho casillas a las que puede ir.", ["d4-c5", "d4-d5", "d4-e5", "d4-c4", "d4-e4", "d4-c3", "d4-d3", "d4-e3"]),
            ]),
    leccion("caballo", "El caballo", "N",
            "<p>En forma de <strong>L</strong>: dos y una. Es el único que <strong>salta</strong>.</p>"
            "<p>Dos casillas en recto y una hacia el lado.</p>",
            estrellas("El caballo", "8/8/8/8/8/8/8/1N6 w - - 0 1", ["c3", "e4"]),
            figuras=[
                figura("8/8/8/2PPP3/2PNP3/2PPP3/8/8 w - - 0 1", "Rodeado, igual salta. Las casillas marcadas son sus destinos.", ["d4-e6", "d4-b3"], ["c6", "e6", "b5", "f5", "b3", "f3", "c2", "e2"]),
            ]),
    leccion("peon", "El peón", "P",
            "<p>Avanza <strong>de a una</strong> (dos en su primer paso) y "
            "<strong>captura en diagonal</strong>.</p>"
            "<p>Si llega al final, se convierte en otra pieza.</p>"
            "<p>Nunca retrocede, y si tiene algo enfrente, no avanza.</p>",
            estrellas("El peón", "8/8/8/3p4/8/8/4P3/8 w - - 0 1", ["e4", "d5"]),
            figuras=[
                figura("8/8/8/8/8/8/4P3/8 w - - 0 1", "Primer paso: puede avanzar una o dos casillas.", ["e2-e4"], ["e3", "e4"]),
                figura("8/8/8/3p1p2/4P3/8/8/8 w - - 0 1", "Avanza en recto (oscuro) y captura en diagonal (rojo).", ["e4-e5", "x:e4-d5", "x:e4-f5"]),
            ]),
    leccion("ganar", "Cómo se gana", "K",
            "<p><strong>Jaque</strong>: el rey está atacado y hay que salvarlo.</p>"
            "<p><strong>Jaque mate</strong>: no puede salvarse. ¡Ganaste!</p>"
            "<p>Se salva huyendo, capturando al atacante o tapando el camino.</p>",
            {"tipo": "reto", "titulo": "Da jaque mate", "orden": "Da jaque mate con tu torre.",
             "fen": "6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1", "objetivo": "mate",
             "exito": "¡Jaque mate! Ya sabes jugar.",
             "pista": "Lleva la torre hasta la última fila."},
            figuras=[
                figura("4k3/8/8/8/8/8/8/4R1K1 b - - 0 1", "Jaque: la torre ataca al rey, pero él puede apartarse.", ["x:e1-e8"]),
                figura("R5k1/5ppp/8/8/8/8/8/6K1 b - - 0 1", "Jaque mate: sus peones lo encierran y no tiene salida.", ["x:a8-g8"]),
            ]),
    leccion("jugar", "¡A jugar!", "Q",
            "<p>Si quieres, juega una partida. Si no, pulsa <strong>Siguiente</strong>.</p>",
            {"tipo": "partida", "titulo": "Partida", "orden": "",
             "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"}),
    leccion("final", "Para terminar", "K", "", final="53 am9 Xiomara"),
]
