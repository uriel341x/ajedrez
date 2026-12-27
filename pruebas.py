"""Comprueba las reglas y que todos los ejercicios tengan solución.  python pruebas.py"""
import unittest

import ajedrez as a
from lecciones import LECCIONES


def contar(e, n):
    if n == 0:
        return 1
    return sum(contar(a.aplicar(e, j), n - 1) for j in a.legales(e))


class Reglas(unittest.TestCase):
    def test_conteo_de_jugadas(self):
        # Valores de referencia conocidos (perft).
        casos = [
            (a.INICIAL, [20, 400, 8902, 197281]),
            ("r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1", [48, 2039, 97862]),
            ("8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1", [14, 191, 2812, 43238]),
            ("rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8", [44, 1486, 62379]),
        ]
        for fen, esperado in casos:
            for n, total in enumerate(esperado, 1):
                self.assertEqual(contar(a.leer_fen(fen), n), total, (fen, n))

    def test_mate_del_loco(self):
        fen, historia = a.INICIAL, []
        for de, hasta in [("f2", "f3"), ("e7", "e5"), ("g2", "g4"), ("d8", "h4")]:
            r = a.mover(fen, de, hasta, historia=historia)
            fen = r["fen"]
        self.assertEqual(r["estado"], "mate")
        self.assertEqual(r["jugada"]["san"], "Dh4#")

    def test_computadora_da_mate(self):
        r = a.elegir("6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1", "media")
        self.assertEqual(r["estado"], "mate")


class Ejercicios(unittest.TestCase):
    def actividades(self, tipo):
        return [x for l in LECCIONES for x in l["actividades"] if x["tipo"] == tipo]

    def test_retos_tienen_solucion(self):
        for reto in self.actividades("reto"):
            e = a.leer_fen(reto["fen"])
            self.assertFalse(a.en_jaque(e, a.rival(e["turno"])), reto["titulo"])
            tipo, _, pieza = reto["objetivo"].partition(":")
            soluciones = []
            for j in a.legales(e):
                r = a.mover(reto["fen"], a.nombre(j[0]), a.nombre(j[1]), j[2])
                d = r["jugada"]
                if {"mate": r["estado"] == "mate",
                    "huir": d["pieza"].lower() == "k",
                    "bloquear": d["pieza"].lower() != "k" and not d["capturada"],
                    "capturar": d["capturada"].lower() == pieza}.get(tipo, d["marca"] == tipo):
                    soluciones.append(d["san"])
            self.assertTrue(soluciones, reto["titulo"])

    def test_estrellas_alcanzables(self):
        for reto in self.actividades("estrellas"):
            inicio = a.leer_fen(reto["fen"])
            cola = [(inicio, frozenset(reto["metas"]))]
            vistos = set()
            while cola:
                e, faltan = cola.pop(0)
                if not faltan:
                    break
                for j in a.legales(e):
                    s = a.aplicar(e, j)
                    s["turno"], s["alpaso"] = "w", None
                    resto = faltan - {a.nombre(j[1])}
                    llave = (tuple(s["tablero"]), resto)
                    if llave not in vistos:
                        vistos.add(llave)
                        cola.append((s, resto))
            else:
                self.fail("Sin solución: " + reto["fen"])

    def test_flechas_de_los_diagramas(self):
        for leccion in LECCIONES:
            for f in leccion["figuras"]:
                for flecha in f["flechas"]:
                    de, hasta = flecha.removeprefix("x:").split("-")
                    e = a.leer_fen(f["fen"])
                    e["turno"] = a.color(e["tablero"][a.indice(de)])
                    destinos = [j[1] for j in a._seudolegales(e) if j[0] == a.indice(de)]
                    self.assertIn(a.indice(hasta), destinos, (leccion["id"], flecha))

    def test_diagrama_de_mate(self):
        ganar = next(l for l in LECCIONES if l["id"] == "ganar")
        self.assertEqual(a.estado(a.leer_fen(ganar["figuras"][1]["fen"])), "mate")


if __name__ == "__main__":
    unittest.main()
