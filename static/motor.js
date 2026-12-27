// Versión web: ejecuta los mismos archivos .py dentro del navegador (Pyodide).
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
importScripts(PYODIDE + "pyodide.js");

const listo = (async () => {
  const py = await loadPyodide({ indexURL: PYODIDE });
  for (const archivo of ["ajedrez.py", "lecciones.py", "api.py"]) {
    const r = await fetch("../" + archivo);
    if (!r.ok) throw new Error("No se pudo cargar " + archivo);
    py.FS.writeFile(archivo, await r.text());
  }
  py.runPython(`
import json, sys
sys.path.insert(0, ".")
from api import atender

def pedir(ruta, datos):
    return json.dumps(atender(ruta, json.loads(datos)))
`);
  return py.globals.get("pedir");
})();

onmessage = async ({ data: { id, ruta, datos } }) => {
  try {
    const pedir = await listo;
    postMessage({ id, json: pedir(ruta, JSON.stringify(datos || {})) });
  } catch (error) {
    postMessage({ id, error: String(error.message || error) });
  }
};
