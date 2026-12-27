"""Peticiones que hace la página. Las usan app.py (en tu computadora) y la versión web."""
import ajedrez
from lecciones import LECCIONES


def atender(ruta, d):
    if ruta == "lecciones":
        return LECCIONES
    historia = d.get("historia", [])
    if ruta == "posicion":
        return ajedrez.resumen(ajedrez.leer_fen(d["fen"]), historia)
    if ruta == "mover":
        return ajedrez.mover(d["fen"], d["de"], d["a"], d.get("nueva", ""), historia)
    if ruta == "computadora":
        return ajedrez.elegir(d["fen"], d.get("nivel", "facil"), historia)
    raise ValueError("No existe")
