"""Imágenes de un episodio de Relatos del Mezquite con OpenRouter.

Lee <ep>/planos.json (estilo, personajes, escenas con lugar y planos) y <ep>/guion.md
(quién habla en cada escena) y genera en <ep>/imgs/:
  e{escena:02d}_p{n}.png   planos de escena
  e{escena:02d}_{PERS}.png primer plano de cada personaje que habla en la escena
Ya generadas se saltan. Modelo por defecto: recraft/recraft-v4.1-flash-v2:free (0 USD).
Uso: python execution/relatos_imagenes.py <carpeta_ep> [--modelo M] [--hilos 3]
"""
import argparse
import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CLAVES = [("grandmother", "CHAYO"), ("boy", "BETO"), ("hacendado", "SEVERO"),
          ("lawyer", "PONCE"), ("commander", "LUGO"), ("stranger", "SANTIAGO"),
          ("judge", "SANTIAGO_JUEZ"), ("engineer", "TREVINO"), ("village woman", "CUCA")]
JOVEN_CHAYO = "a 38-year-old Mexican woman with a long black braid, grey-blue rebozo, sepia tones"
ESCENA_JUEZ = 24  # desde esta escena Santiago va de juez


def clave_api():
    for l in Path(__file__).resolve().parents[1].joinpath(".env").read_text(encoding="utf-8").splitlines():
        if "OPENROUTER_API_KEY" in l:
            return l.split("=", 1)[1].strip().strip('"')
    return os.environ["OPENROUTER_API_KEY"]


def hablantes(guion: Path):
    cuerpo = guion.read_text(encoding="utf-8").split("\n---", 1)[1]
    esc, out = 0, {}
    for l in cuerpo.splitlines():
        if l.startswith("[ESCENA:"):
            esc += 1
        m = re.match(r"^([A-ZÑ]+): ", l)
        if m and m.group(1) != "NARRADOR":
            out.setdefault(esc, []).append(m.group(1).replace("Ñ", "N"))
    return {k: list(dict.fromkeys(v)) for k, v in out.items()}


def trabajos(ep: Path):
    P = json.loads((ep / "planos.json").read_text(encoding="utf-8"))
    est, per = P["estilo"], P["personajes"]
    out = {}
    for k, e in P["escenas"].items():
        n = int(k)
        sepia = n == 9
        for i, plano in enumerate(e["planos"]):
            desc = []
            if not sepia:
                for palabra, pj in CLAVES:
                    if palabra in plano and per.get(pj):
                        desc.append(f"The {palabra} is {per[pj]}.")
            out[f"e{n:02d}_p{i}"] = f"{est} {plano}. Setting: {e['lugar']}. {' '.join(desc)}"
    for n, quienes in hablantes(ep / "guion.md").items():
        lugar = P["escenas"][str(n)]["lugar"]
        for pj in quienes:
            d = per["SANTIAGO_JUEZ"] if (pj == "SANTIAGO" and n >= ESCENA_JUEZ) else per[pj]
            if n == 9 and pj == "CHAYO":
                d = JOVEN_CHAYO
            out[f"e{n:02d}_{pj}"] = (f"{est} Medium close-up portrait of {d}, speaking with a natural "
                                     f"expression, shallow depth of field. Setting: {lugar}.")
    return out


def generar(nombre, prompt, ep, modelo, k):
    dst = ep / "imgs" / f"{nombre}.png"
    if dst.exists():
        return nombre, "ya", 0
    body = json.dumps({"model": modelo, "messages": [{"role": "user", "content": prompt}],
                       "modalities": ["image"], "image_config": {"aspect_ratio": "16:9"}}).encode()
    for intento in range(8):
        try:
            req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body,
                                         headers={"Authorization": "Bearer " + k,
                                                  "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=180))
            imgs = r["choices"][0]["message"].get("images") or []
            if not imgs:
                raise RuntimeError("sin imagen: " + json.dumps(r)[:200])
            dst.write_bytes(base64.b64decode(imgs[0]["image_url"]["url"].split(",", 1)[1]))
            return nombre, "ok", (r.get("usage") or {}).get("cost") or 0
        except urllib.error.HTTPError as e:
            msg = e.read()[:200]
            if e.code in (429, 500, 502, 503) and intento < 7:
                time.sleep(10 * (intento + 1))
                continue
            return nombre, f"HTTP {e.code} {msg}", 0
        except Exception as e:
            if intento < 7:
                time.sleep(5)
                continue
            return nombre, f"error {e}", 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--modelo", default="recraft/recraft-v4.1-flash-v2:free")
    ap.add_argument("--hilos", type=int, default=3)
    ap.add_argument("--listar", action="store_true", help="solo cuenta los trabajos")
    a = ap.parse_args()
    ep = Path(a.ep)
    (ep / "imgs").mkdir(exist_ok=True)
    tr = trabajos(ep)
    (ep / "imgs" / "prompts.json").write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.listar:
        print(len(tr), "imágenes")
        return
    k, coste, fallos = clave_api(), 0.0, []
    with ThreadPoolExecutor(a.hilos) as ex:
        for nombre, estado, c in ex.map(lambda kv: generar(kv[0], kv[1], ep, a.modelo, k), tr.items()):
            coste += c
            if estado not in ("ok", "ya"):
                fallos.append((nombre, estado))
                print("FALLO", nombre, estado, flush=True)
    print(f"{len(tr) - len(fallos)}/{len(tr)} imágenes, coste {coste:.4f} USD, fallos {len(fallos)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
