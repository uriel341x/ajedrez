"""Todo el contenido (versión de 5 minutos). Para cambiar un texto, edítalo aquí."""


def estrellas(pieza, fen, metas):
    return {"tipo": "estrellas", "titulo": pieza, "orden": "Toca los puntos y atrapa las estrellas.",
            "fen": fen, "metas": metas}


def leccion(id, titulo, icono, texto, actividad=None, **extra):
    return {"id": id, "titulo": titulo, "icono": icono, "texto": texto, "figuras": [],
            "actividades": [actividad] if actividad else [], **extra}


LECCIONES = [
    leccion("inicio", "Empecemos", "K",
            "<p>Las <strong>blancas</strong> empiezan y luego se turnan: una jugada cada quien.</p>"
            "<p>Para capturar, pon tu pieza donde está la del rival.</p>",
            {"tipo": "explorar", "titulo": "Tus piezas", "orden": "Toca una pieza para conocerla.",
             "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"}),
    leccion("torre", "La torre", "R",
            "<p>En <strong>línea recta</strong>, lo que quiera. No salta.</p>",
            estrellas("La torre", "8/8/8/8/8/8/8/R7 w - - 0 1", ["a5", "e5"])),
    leccion("alfil", "El alfil", "B",
            "<p>En <strong>diagonal</strong>, lo que quiera. Siempre pisa el mismo color.</p>",
            estrellas("El alfil", "8/8/8/8/8/8/8/2B5 w - - 0 1", ["f4", "d6"])),
    leccion("dama", "La dama", "Q",
            "<p><strong>Recto y diagonal</strong>. Es la más poderosa.</p>",
            estrellas("La dama", "8/8/8/8/8/8/8/3Q4 w - - 0 1", ["d5", "h5"])),
    leccion("rey", "El rey", "K",
            "<p><strong>Una sola casilla</strong>, hacia cualquier lado.</p>",
            estrellas("El rey", "8/8/8/8/8/8/8/4K3 w - - 0 1", ["e2", "f3"])),
    leccion("caballo", "El caballo", "N",
            "<p>En forma de <strong>L</strong>: dos y una. Es el único que <strong>salta</strong>.</p>",
            estrellas("El caballo", "8/8/8/8/8/8/8/1N6 w - - 0 1", ["c3", "e4"])),
    leccion("peon", "El peón", "P",
            "<p>Avanza <strong>de a una</strong> (dos en su primer paso) y "
            "<strong>captura en diagonal</strong>.</p>"
            "<p>Si llega al final, se convierte en otra pieza.</p>",
            estrellas("El peón", "8/8/8/3p4/8/8/4P3/8 w - - 0 1", ["e4", "d5"])),
    leccion("ganar", "Cómo se gana", "K",
            "<p><strong>Jaque</strong>: el rey está atacado y hay que salvarlo.</p>"
            "<p><strong>Jaque mate</strong>: no puede salvarse. ¡Ganaste!</p>",
            {"tipo": "reto", "titulo": "Da jaque mate", "orden": "Da jaque mate con tu torre.",
             "fen": "6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1", "objetivo": "mate",
             "exito": "¡Jaque mate! Ya sabes jugar.",
             "pista": "Lleva la torre hasta la última fila."}),
    leccion("jugar", "¡A jugar!", "Q",
            "<p>Si quieres, juega una partida. Si no, pulsa <strong>Siguiente</strong>.</p>",
            {"tipo": "partida", "titulo": "Partida", "orden": "",
             "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"}),
    leccion("final", "Para terminar", "K", "", final="53 am9 Xiomara"),
]
