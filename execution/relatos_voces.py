"""Voces de un episodio de Relatos del Mezquite con edge-tts (gratis).

Lee el guion (`PERSONAJE: texto`, líneas `[ESCENA: ...]`), genera un mp3 por réplica
con la voz del personaje, los une con silencios y deja:
  <ep>/audio/voz.wav        audio completo normalizado (-16 LUFS, la música va aparte)
  <ep>/audio/tiempos.json   [{i, escena, personaje, texto, ini, fin}] para las imágenes

Uso: python execution/relatos_voces.py <carpeta_ep> [--solo N]
Ojo: el uso comercial de edge-tts no está claro (directives/canal_relatos.md §3).
"""
import argparse
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import edge_tts

VOCES = {  # personaje: (voz, rate, pitch)
    "NARRADOR": ("es-MX-JorgeNeural", "-8%", "-4Hz"),
    "CHAYO": ("es-MX-DaliaNeural", "-14%", "-14Hz"),
    "SANTIAGO": ("es-US-AlonsoNeural", "-6%", "-2Hz"),
    "SEVERO": ("es-CO-GonzaloNeural", "-4%", "-12Hz"),
    "BETO": ("es-PE-AlexNeural", "+4%", "+18Hz"),
    "PONCE": ("es-VE-SebastianNeural", "+2%", "+4Hz"),
    "LUGO": ("es-GT-AndresNeural", "-6%", "-8Hz"),
    "TREVINO": ("es-EC-LuisNeural", "+0%", "+0Hz"),
    "CUCA": ("es-US-PalomaNeural", "-6%", "-8Hz"),
}
PAUSA = {"mismo": 0.35, "cambio": 0.55, "escena": 1.1}


def parsear(guion: Path):
    cuerpo = guion.read_text(encoding="utf-8").split("\n---", 1)[1]
    lineas, escena = [], 0
    for l in cuerpo.splitlines():
        l = l.strip()
        if l.startswith("[ESCENA:"):
            escena += 1
            continue
        m = re.match(r"^([A-ZÑ]+): (.+)$", l)
        if m:
            p = m.group(1).replace("Ñ", "N")
            lineas.append({"escena": escena, "personaje": p, "texto": m.group(2)})
    return lineas


async def tts(texto, voz, rate, pitch, out: Path):
    if out.exists() and out.stat().st_size > 0:
        return
    for intento in range(4):
        try:
            await edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch).save(str(out))
            return
        except Exception as e:  # red inestable: reintentar
            if intento == 3:
                raise
            print("reintento", out.name, e, file=sys.stderr)
            await asyncio.sleep(2 + intento * 3)


def duracion(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip())


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--solo", type=int, default=0, help="solo las N primeras réplicas (prueba)")
    a = ap.parse_args()
    ep = Path(a.ep)
    lineas = parsear(ep / "guion.md")
    if a.solo:
        lineas = lineas[: a.solo]
    faltan = {l["personaje"] for l in lineas} - VOCES.keys()
    assert not faltan, f"personajes sin voz: {faltan}"
    tmp = ep / "audio" / "lineas"
    tmp.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(6)

    async def una(i, l):
        async with sem:
            voz, rate, pitch = VOCES[l["personaje"]]
            await tts(l["texto"], voz, rate, pitch, tmp / f"{i:04d}.mp3")

    await asyncio.gather(*(una(i, l) for i, l in enumerate(lineas)))

    # concat con silencios: se construye una lista para el demuxer concat a 24 kHz mono
    lista, t, prev = [], 0.0, None
    silencios = {}
    for i, l in enumerate(lineas):
        if prev is not None:
            pausa = PAUSA["escena"] if l["escena"] != prev["escena"] else (
                PAUSA["mismo"] if l["personaje"] == prev["personaje"] else PAUSA["cambio"])
            if pausa not in silencios:
                s = tmp / f"sil_{int(pausa*1000)}.wav"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                                "anullsrc=r=24000:cl=mono", "-t", str(pausa), s], check=True)
                silencios[pausa] = s
            lista.append(silencios[pausa])
            t += pausa
        wav = tmp / f"{i:04d}.wav"
        if not wav.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp / f"{i:04d}.mp3",
                            "-ar", "24000", "-ac", "1", wav], check=True)
        d = duracion(wav)
        l.update(i=i, ini=round(t, 3), fin=round(t + d, 3))
        lista.append(wav)
        t += d
        prev = l
    (tmp / "concat.txt").write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in lista),
                                    encoding="utf-8")
    bruto = ep / "audio" / "voz_bruta.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
                    tmp / "concat.txt", "-c", "copy", bruto], check=True)
    out = ep / "audio" / "voz.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", bruto, "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", out], check=True)
    (ep / "audio" / "tiempos.json").write_text(json.dumps(lineas, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
    print(f"{len(lineas)} réplicas, {t/60:.1f} min -> {out} (medido: {duracion(out)/60:.2f} min)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    asyncio.run(main())
