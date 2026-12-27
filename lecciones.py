"""Todo el contenido didáctico. Para cambiar un texto, edítalo aquí.

Cada lección tiene texto (HTML sencillo), figuras (tableros de ejemplo) y
actividades (lo que se puede hacer en el tablero grande).
"""

VACIO = "8/8/8/8/8/8/8/8 w - - 0 1"


def estrellas(titulo, orden, fen, metas):
    return {"tipo": "estrellas", "titulo": titulo, "orden": orden, "fen": fen, "metas": metas}


def reto(titulo, orden, fen, objetivo, exito, pista):
    return {"tipo": "reto", "titulo": titulo, "orden": orden, "fen": fen,
            "objetivo": objetivo, "exito": exito, "pista": pista}


def explorar(titulo, orden, fen):
    return {"tipo": "explorar", "titulo": titulo, "orden": orden, "fen": fen}


def figura(fen, pie, marcas=()):
    return {"fen": fen, "pie": pie, "marcas": list(marcas)}


LECCIONES = [
    {
        "id": "tablero", "titulo": "El tablero", "icono": "K",
        "texto": """
<p>El ajedrez es un juego para <strong>dos personas</strong>: una juega con las piezas
<strong>blancas</strong> y la otra con las <strong>negras</strong>.</p>
<p>La meta es una sola: <strong>atrapar al rey contrario</strong>. Eso se llama
<em>jaque mate</em>.</p>
<ul>
<li>El tablero tiene <strong>64 casillas</strong> (8 × 8), claras y oscuras.</li>
<li>Se coloca con una casilla <strong>clara a tu derecha</strong>.</li>
<li>Las columnas se llaman con letras, de la <strong>a</strong> a la <strong>h</strong>.</li>
<li>Las filas se llaman con números, del <strong>1</strong> al <strong>8</strong>.</li>
</ul>
<p>Cada casilla tiene nombre: primero la letra y después el número. Por ejemplo,
<strong>e4</strong>.</p>""",
        "figuras": [figura(VACIO, "La casilla marcada es e4: columna e, fila 4.", ["e4"])],
        "actividades": [{"tipo": "casillas", "titulo": "Encuentra la casilla",
                         "orden": "Toca la casilla que te pida. Acierta 5 seguidas o con calma, como quieras.",
                         "fen": VACIO, "cuantas": 5}],
    },
    {
        "id": "inicio", "titulo": "Cómo se colocan", "icono": "Q",
        "texto": """
<p>Cada jugador empieza con <strong>16 piezas</strong>: 1 rey, 1 dama (o reina),
2 torres, 2 alfiles, 2 caballos y 8 peones.</p>
<ul>
<li>En las <strong>esquinas</strong> van las torres.</li>
<li>A su lado, los caballos; después, los alfiles.</li>
<li>La <strong>dama va en su color</strong>: la blanca en casilla clara (d1), la negra en casilla oscura (d8).</li>
<li>El rey ocupa la casilla que queda (e1 y e8).</li>
<li>Los 8 peones van delante de todos.</li>
</ul>
<p><strong>Las blancas siempre mueven primero</strong> y luego se turnan: una jugada cada quien.
No se puede pasar el turno.</p>""",
        "figuras": [],
        "actividades": [explorar("La posición inicial",
                                 "Toca cualquier pieza para saber su nombre y a dónde puede ir.",
                                 "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")],
    },
    {
        "id": "torre", "titulo": "La torre", "icono": "R",
        "texto": """
<p>La torre se mueve en <strong>línea recta</strong>: hacia arriba, abajo, izquierda o derecha,
todas las casillas que quiera.</p>
<p>No puede saltar por encima de otras piezas. Para <strong>capturar</strong> (comer), se coloca
en la casilla de la pieza contraria, que sale del tablero. Nunca puedes capturar una pieza tuya.</p>""",
        "figuras": [figura("8/3p4/8/8/1P1R4/8/8/8 w - - 0 1",
                           "Puede capturar el peón negro. Su propio peón le corta el paso.",
                           ["d5", "d6", "d7", "d3", "d2", "d1", "c4", "e4", "f4", "g4", "h4"])],
        "actividades": [estrellas("Recoge las estrellas",
                                  "Mueve la torre hasta cada estrella.",
                                  "8/8/8/8/8/8/8/R7 w - - 0 1", ["a5", "e5", "e2"])],
    },
    {
        "id": "alfil", "titulo": "El alfil", "icono": "B",
        "texto": """
<p>El alfil se mueve en <strong>diagonal</strong>, todas las casillas que quiera y sin saltar.</p>
<p>Fíjate: <strong>nunca cambia de color</strong>. Tienes un alfil para las casillas claras
y otro para las oscuras.</p>""",
        "figuras": [figura("8/8/8/8/3B4/8/8/8 w - - 0 1", "Las diagonales desde d4.",
                           ["c5", "b6", "a7", "e5", "f6", "g7", "h8", "c3", "b2", "a1", "e3", "f2", "g1"])],
        "actividades": [estrellas("Recoge las estrellas",
                                  "Todas las estrellas están en casillas del mismo color.",
                                  "8/8/8/8/8/8/8/2B5 w - - 0 1", ["f4", "d6", "a3"])],
    },
    {
        "id": "dama", "titulo": "La dama", "icono": "Q",
        "texto": """
<p>La dama (también llamada <strong>reina</strong>) es la pieza más poderosa: se mueve como la
<strong>torre y el alfil juntos</strong>.</p>
<p>En recto o en diagonal, todas las casillas que quiera, sin saltar piezas. Cuídala mucho.</p>""",
        "figuras": [figura("8/8/8/8/3Q4/8/8/8 w - - 0 1", "Desde el centro controla 27 casillas.",
                           ["c5", "b6", "a7", "e5", "f6", "g7", "h8", "c3", "b2", "a1", "e3", "f2", "g1",
                            "d5", "d6", "d7", "d8", "d3", "d2", "d1", "c4", "b4", "a4", "e4", "f4", "g4", "h4"])],
        "actividades": [estrellas("Recoge las estrellas",
                                  "Intenta hacerlo en las menos jugadas posibles.",
                                  "8/8/8/8/8/8/8/3Q4 w - - 0 1", ["d5", "h5", "e8"])],
    },
    {
        "id": "rey", "titulo": "El rey", "icono": "K",
        "texto": """
<p>El rey se mueve <strong>una sola casilla</strong> en cualquier dirección.</p>
<p>Es la pieza más importante: si queda atrapado, se acaba la partida. Por eso
<strong>nunca puede ir a una casilla atacada</strong>, y los dos reyes jamás pueden
estar pegados.</p>""",
        "figuras": [figura("8/8/8/8/3K4/8/8/8 w - - 0 1", "Sus 8 casillas posibles.",
                           ["c5", "d5", "e5", "c4", "e4", "c3", "d3", "e3"])],
        "actividades": [estrellas("Recoge las estrellas", "Paso a paso: una casilla por jugada.",
                                  "8/8/8/8/8/8/8/4K3 w - - 0 1", ["e2", "f3", "e4"])],
    },
    {
        "id": "caballo", "titulo": "El caballo", "icono": "N",
        "texto": """
<p>El caballo se mueve en forma de <strong>L</strong>: dos casillas en recto y una hacia el lado.</p>
<p>Es la <strong>única pieza que salta</strong> por encima de las demás. Y siempre cae en una
casilla de color distinto al que tenía.</p>""",
        "figuras": [figura("8/8/8/2PPP3/2PNP3/2PPP3/8/8 w - - 0 1",
                           "Aunque esté rodeado, salta.",
                           ["c6", "e6", "b5", "f5", "b3", "f3", "c2", "e2"])],
        "actividades": [estrellas("Recoge las estrellas", "Dibuja la L antes de tocar.",
                                  "8/8/8/8/8/8/8/1N6 w - - 0 1", ["c3", "e4", "f6"])],
    },
    {
        "id": "peon", "titulo": "El peón", "icono": "P",
        "texto": """
<p>El peón es pequeño pero especial:</p>
<ul>
<li>Avanza <strong>hacia adelante</strong> una casilla. Nunca retrocede.</li>
<li>En su <strong>primera jugada</strong> puede avanzar una o dos.</li>
<li>Captura <strong>en diagonal</strong>, una casilla hacia adelante.</li>
<li>Si tiene una pieza justo enfrente, se queda bloqueado.</li>
</ul>""",
        "figuras": [figura("8/8/8/8/8/3p1p2/4P3/8 w - - 0 1",
                           "Puede avanzar a e3 o e4, o capturar en d3 y f3.",
                           ["e3", "e4", "d3", "f3"])],
        "actividades": [estrellas("Avanza y captura",
                                  "Recoge las estrellas. La última se consigue capturando.",
                                  "8/8/3p4/8/8/8/4P3/8 w - - 0 1", ["e4", "e5", "d6"])],
    },
    {
        "id": "valor", "titulo": "Cuánto vale cada una", "icono": "R",
        "texto": """
<p>Estos puntos no son una regla: son una guía para saber si un intercambio te conviene.</p>
<table>
<tr><th>Pieza</th><th>Puntos</th></tr>
<tr><td>Peón</td><td>1</td></tr>
<tr><td>Caballo</td><td>3</td></tr>
<tr><td>Alfil</td><td>3</td></tr>
<tr><td>Torre</td><td>5</td></tr>
<tr><td>Dama</td><td>9</td></tr>
<tr><td>Rey</td><td>No tiene precio</td></tr>
</table>
<p>Ejemplo: cambiar tu caballo (3) por una torre (5) es un buen negocio.</p>""",
        "figuras": [],
        "actividades": [reto("Elige la mejor captura",
                             "Tu caballo puede capturar dos piezas. Quédate con la que más vale.",
                             "4k3/8/1r3p2/3N4/8/8/8/4K3 w - - 0 1", "capturar:r",
                             "¡Así se hace! La torre vale 5 y el peón solo 1.",
                             "Una vale 5 puntos y la otra 1.")],
    },
    {
        "id": "jaque", "titulo": "El jaque", "icono": "K",
        "texto": """
<p><strong>Jaque</strong> significa que el rey está atacado. Es obligatorio resolverlo
en esa misma jugada. Hay tres maneras:</p>
<ol>
<li><strong>Huir</strong>: mover el rey a una casilla segura.</li>
<li><strong>Capturar</strong> a la pieza que da jaque.</li>
<li><strong>Bloquear</strong>: poner una pieza en medio (no sirve contra un caballo).</li>
</ol>
<p>Si una jugada dejaría a tu rey en jaque, no está permitida.</p>""",
        "figuras": [],
        "actividades": [
            reto("Huye", "La torre negra ataca a tu rey. Muévelo a un lugar seguro.",
                 "4r1k1/8/8/8/8/8/8/4K3 w - - 0 1", "huir",
                 "Tu rey está a salvo.", "Sal de la columna e."),
            reto("Captura", "Esta vez elimina la pieza que da jaque.",
                 "4r1k1/8/8/8/B7/8/3P1P2/4K3 w - - 0 1", "capturar:r",
                 "Sin atacante no hay jaque.", "Mira la diagonal de tu alfil."),
            reto("Bloquea", "Pon una pieza entre tu rey y la torre.",
                 "4r1k1/8/8/8/8/8/R7/4K3 w - - 0 1", "bloquear",
                 "El escudo funciona.", "Tu torre puede llegar a la columna e."),
        ],
    },
    {
        "id": "mate", "titulo": "Jaque mate", "icono": "K",
        "texto": """
<p><strong>Jaque mate</strong>: el rey está en jaque y <strong>no hay forma</strong> de huir,
capturar ni bloquear. La partida termina y gana quien dio el mate.</p>
<p><strong>Ahogado</strong>: le toca mover a alguien, <em>no</em> está en jaque, pero no tiene
ninguna jugada legal. Es <strong>empate</strong>. Cuidado cuando vayas ganando.</p>""",
        "figuras": [
            figura("7k/6Q1/6K1/8/8/8/8/8 b - - 0 1", "Mate: la dama ataca y el rey blanco la protege.", ["h8"]),
            figura("7k/5Q2/6K1/8/8/8/8/8 b - - 0 1", "Ahogado: no hay jaque, pero tampoco jugadas. Empate.", ["h8"]),
        ],
        "actividades": [
            reto("Mate en una", "Juegan las blancas. Da jaque mate en una sola jugada.",
                 "6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1", "mate",
                 "¡Jaque mate! El rey quedó encerrado por sus propios peones.",
                 "La última fila del rival está indefensa."),
            reto("Otro mate", "Usa la dama con la ayuda de tu rey.",
                 "7k/8/6K1/8/8/8/8/1Q6 w - - 0 1", "mate",
                 "¡Jaque mate! La dama y el rey hacen buen equipo.",
                 "Busca una casilla donde la dama no pueda ser capturada."),
        ],
    },
    {
        "id": "especiales", "titulo": "Jugadas especiales", "icono": "R",
        "texto": """
<h3>Enroque</h3>
<p>El rey avanza <strong>dos casillas</strong> hacia una torre y la torre salta al otro lado.
Solo se puede si: el rey y esa torre no se han movido, no hay piezas en medio, el rey no está
en jaque y no pasa ni termina en una casilla atacada.</p>
<h3>Captura al paso</h3>
<p>Si un peón rival avanza dos casillas y queda justo al lado del tuyo, puedes capturarlo como
si solo hubiera avanzado una. Solo en la jugada inmediata.</p>
<h3>Coronación</h3>
<p>Cuando un peón llega a la última fila se convierte en dama, torre, alfil o caballo.
Casi siempre conviene la dama.</p>""",
        "figuras": [],
        "actividades": [
            reto("Enroca", "Toca tu rey y muévelo dos casillas hacia una torre.",
                 "r3k2r/pppppppp/8/8/8/8/PPPPPPPP/R3K2R w KQkq - 0 1", "enroque",
                 "Enrocado: el rey queda protegido y la torre entra en juego.",
                 "El rey va a g1 o a c1."),
            reto("Captura al paso", "El peón negro acaba de avanzar de d7 a d5. Captúralo.",
                 "4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1", "alpaso",
                 "Eso fue al paso: tu peón terminó en d6 y el negro desapareció.",
                 "Mueve tu peón en diagonal hacia d6."),
            reto("Corona", "Lleva tu peón a la última fila.",
                 "8/P6k/8/8/8/8/7K/8 w - - 0 1", "coronacion",
                 "¡Coronado!", "Solo le falta un paso."),
        ],
    },
    {
        "id": "empates", "titulo": "Empates y cortesía", "icono": "N",
        "texto": """
<h3>Una partida puede quedar empatada (tablas)</h3>
<ul>
<li><strong>Ahogado</strong>: sin jugadas y sin jaque.</li>
<li><strong>Falta de material</strong>: por ejemplo, rey contra rey, o rey y alfil contra rey.</li>
<li><strong>Triple repetición</strong>: la misma posición aparece tres veces.</li>
<li><strong>Regla de las 50 jugadas</strong>: 50 jugadas de cada lado sin capturas ni avances de peón.</li>
<li><strong>Acuerdo</strong>: los dos aceptan el empate.</li>
</ul>
<p>También puedes <strong>rendirte</strong> si ya no ves salida. En torneos, repetición y 50
jugadas normalmente se reclaman al árbitro.</p>
<h3>Buenas costumbres</h3>
<ul>
<li><strong>Pieza tocada, pieza movida</strong>: si tocas una pieza tuya, debes moverla si puede.</li>
<li>Saluda antes y después de la partida.</li>
<li>Si juegan con reloj y se te acaba el tiempo, pierdes (salvo que el rival no tenga cómo darte mate).</li>
</ul>""",
        "figuras": [figura("8/8/4k3/8/8/3BK3/8/8 w - - 0 1",
                           "Rey y alfil contra rey: imposible dar mate. Tablas.")],
        "actividades": [],
    },
    {
        "id": "consejos", "titulo": "Anotar y empezar bien", "icono": "P",
        "texto": """
<h3>Cómo se escriben las jugadas</h3>
<p>Letra de la pieza y casilla de llegada: <strong>R</strong> rey, <strong>D</strong> dama,
<strong>T</strong> torre, <strong>A</strong> alfil, <strong>C</strong> caballo. El peón no lleva letra.</p>
<ul>
<li><strong>e4</strong>: un peón va a e4.</li>
<li><strong>Cf3</strong>: un caballo va a f3.</li>
<li><strong>Axc6</strong>: un alfil captura en c6.</li>
<li><strong>O-O</strong> enroque corto; <strong>O-O-O</strong> enroque largo.</li>
<li><strong>+</strong> jaque; <strong>#</strong> jaque mate.</li>
</ul>
<h3>Para tus primeras partidas</h3>
<ol>
<li>Ocupa el <strong>centro</strong> con tus peones.</li>
<li>Saca pronto <strong>caballos y alfiles</strong>.</li>
<li><strong>Enroca</strong> para proteger al rey.</li>
<li>No saques la dama demasiado temprano.</li>
<li>Antes de mover, pregúntate: ¿qué quiere hacer mi rival?</li>
</ol>""",
        "figuras": [figura("r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 0 1",
                           "Una buena apertura: centro ocupado y piezas fuera.", ["e4", "f3", "c4"])],
        "actividades": [],
    },
    {
        "id": "quiz", "titulo": "Pon a prueba lo aprendido", "icono": "B",
        "texto": "<p>Siete preguntas rápidas. Si fallas una, lee la explicación y sigue.</p>",
        "figuras": [],
        "actividades": [{
            "tipo": "quiz", "titulo": "Preguntas", "orden": "", "preguntas": [
                {"p": "¿Quién mueve primero?", "o": ["Las negras", "Las blancas", "Se sortea cada jugada"],
                 "c": 1, "e": "Las blancas siempre empiezan."},
                {"p": "¿Qué pieza puede saltar sobre otras?", "o": ["El alfil", "La torre", "El caballo"],
                 "c": 2, "e": "Solo el caballo salta (en el enroque, la torre pasa junto al rey)."},
                {"p": "¿Cómo captura el peón?", "o": ["Hacia adelante", "En diagonal", "Hacia atrás"],
                 "c": 1, "e": "Avanza en recto, captura en diagonal."},
                {"p": "¿Cuál vale más?", "o": ["La torre", "El alfil", "El caballo"],
                 "c": 0, "e": "La torre vale 5; alfil y caballo, 3."},
                {"p": "No estás en jaque y no tienes jugadas legales. ¿Qué pasa?",
                 "o": ["Pierdes", "Empate por ahogado", "Pasas el turno"],
                 "c": 1, "e": "Es ahogado: empate."},
                {"p": "¿Dónde empieza la dama blanca?", "o": ["En d1", "En e1", "En a1"],
                 "c": 0, "e": "La dama va en su color: d1 es clara."},
                {"p": "¿Puedes enrocar estando en jaque?", "o": ["Sí", "No"],
                 "c": 1, "e": "No se puede enrocar para escapar de un jaque."},
            ],
        }],
    },
    {
        "id": "jugar", "titulo": "¡A jugar!", "icono": "Q",
        "texto": """
<p>Ya sabes todo lo necesario. Juega contra otra persona en la misma pantalla, o contra la
computadora (tú llevas las blancas).</p>
<p>Los puntos marcan a dónde puede ir la pieza que toques. Si te equivocas, puedes deshacer.</p>""",
        "figuras": [],
        "actividades": [{"tipo": "partida", "titulo": "Partida", "orden": "",
                         "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"}],
    },
    {
        "id": "final", "titulo": "Para terminar", "icono": "K",
        "texto": "", "figuras": [], "actividades": [], "final": "53 am9 Xiomara",
    },
]
