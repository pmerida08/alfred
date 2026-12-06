"""Montaje de un episodio de Relatos del Mezquite: imágenes con movimiento + voces.

Entrada: <ep>/audio/voz.wav, <ep>/audio/tiempos.json, <ep>/imgs/*.png
Salida:  <ep>/render/episodio.mp4 (1920x1080, 30 fps, H.264 + AAC) y render/plan.json

Reglas: la primera réplica de cada escena abre con su plano general (p0); las réplicas de
personajes alternan primer plano del que habla y planos de escena; el narrador va con planos
de escena; ningún plano pasa de MAX_SEG segundos (se parte con el siguiente plano). Movimiento
lento en rotación: acercar, alejar, paneo izquierda, paneo derecha.
Trampa conocida: zoompan resella timestamps; por eso cada plano se renderiza aparte desde UNA
imagen (d = fotogramas exactos) y al final se comprueban duración y fotogramas con ffprobe.
Uso: python execution/relatos_montaje.py <carpeta_ep> [--solo-min N] [--cpu]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

FPS, W, H, MAX_SEG = 30, 1920, 1080, 9.0
MOVS = [
    ("z='1+0.10*on/{D}'", "x='iw/2-(iw/zoom/2)'", "y='ih/2-(ih/zoom/2)'"),          # acercar
    ("z='1.10-0.10*on/{D}'", "x='iw/2-(iw/zoom/2)'", "y='ih/2-(ih/zoom/2)'"),       # alejar
    ("z='1.12'", "x='(iw-iw/zoom)*on/{D}'", "y='ih/2-(ih/zoom/2)'"),                # paneo der.
    ("z='1.12'", "x='(iw-iw/zoom)*(1-on/{D})'", "y='ih/2-(ih/zoom/2)'"),            # paneo izq.
]


def probe(p, campo="format=duration"):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", campo, "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return r.stdout.strip()


def plan(ep: Path):
    L = json.loads((ep / "audio" / "tiempos.json").read_text(encoding="utf-8"))
    total = float(probe(ep / "audio" / "voz.wav"))
    imgs = {p.stem for p in (ep / "imgs").glob("*.png")}
    segs, prev_esc, cursor, alterna = [], None, {}, {}
    for i, l in enumerate(L):
        e = l["escena"]
        ini = 0.0 if i == 0 else l["ini"]
        fin = L[i + 1]["ini"] if i + 1 < len(L) else total
        planos = sorted(x for x in imgs if x.startswith(f"e{e:02d}_p"))
        cursor.setdefault(e, 0)

        def siguiente():
            if not planos:
                return None
            n = planos[cursor[e] % len(planos)]
            cursor[e] += 1
            return n

        if e != prev_esc and f"e{e:02d}_p0" in imgs:
            img = f"e{e:02d}_p0"
            cursor[e] = 1
        else:
            cerca = f"e{e:02d}_{l['personaje']}"
            alterna[e] = not alterna.get(e, False)
            img = cerca if (l["personaje"] != "NARRADOR" and cerca in imgs and alterna[e]) else siguiente()
        img = img or (segs[-1]["img"] if segs else sorted(imgs)[0])
        t = ini
        while fin - t > MAX_SEG * 1.4:  # partir planos largos
            segs.append({"img": img, "ini": t, "fin": t + MAX_SEG})
            t += MAX_SEG
            img = siguiente() or img
        segs.append({"img": img, "ini": t, "fin": fin})
        prev_esc = e
    # fusionar planos consecutivos con la misma imagen
    out = []
    for s in segs:
        if out and out[-1]["img"] == s["img"] and s["fin"] - out[-1]["ini"] <= MAX_SEG * 1.4:
            out[-1]["fin"] = s["fin"]
        else:
            out.append(dict(s))
    # fotogramas enteros acumulados para que la suma cuadre con el audio
    acum = 0
    for k, s in enumerate(out):
        f_fin = round(s["fin"] * FPS)
        s["frames"] = max(1, f_fin - acum)
        acum += s["frames"]
        s["mov"] = k % len(MOVS)
    return out, total


def render(ep: Path, solo_min: float, cpu: bool):
    segs, total = plan(ep)
    if solo_min:
        lim = solo_min * 60 * FPS
        acc, recorte = 0, []
        for s in segs:
            if acc >= lim:
                break
            recorte.append(s)
            acc += s["frames"]
        segs, total = recorte, acc / FPS
    rd = ep / "render"
    (rd / "clips").mkdir(parents=True, exist_ok=True)
    (rd / "plan.json").write_text(json.dumps(segs, indent=1), encoding="utf-8")
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20"] if cpu else \
          ["-c:v", "h264_nvenc", "-preset", "p5", "-cq", "21"]
    lista = []
    for k, s in enumerate(segs):
        clip = rd / "clips" / f"{k:04d}.mp4"
        lista.append(clip)
        if clip.exists() and probe(clip, "stream=nb_frames") == str(s["frames"]):
            continue
        z, x, y = (m.format(D=s["frames"]) for m in MOVS[s["mov"]])
        vf = (f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
              f"zoompan={z}:{x}:{y}:d={s['frames']}:s={W}x{H}:fps={FPS},format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ep / "imgs" / f"{s['img']}.png",
                        "-vf", vf, "-frames:v", str(s["frames"]), *enc, "-r", str(FPS), clip],
                       check=True)
        if k % 25 == 0:
            print(f"plano {k}/{len(segs)}", flush=True)
    (rd / "concat.txt").write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in lista),
                                   encoding="utf-8")
    video = rd / "video_sin_audio.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
                    rd / "concat.txt", "-c", "copy", video], check=True)
    out = rd / ("episodio.mp4" if not solo_min else f"prueba_{solo_min:g}min.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", ep / "audio" / "voz.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-t", f"{total:.3f}", "-movflags", "+faststart", out], check=True)
    dur = float(probe(out))
    fr = int(probe(out, "stream=nb_frames").splitlines()[0])
    res = probe(out, "stream=width,height").splitlines()[0]
    esperado = sum(s["frames"] for s in segs)
    print(f"{out}: {dur/60:.2f} min, {fr} fotogramas (esperados {esperado}), {res}, "
          f"audio {total/60:.2f} min, {len(segs)} planos")
    assert abs(dur - total) < 0.5 and abs(fr - esperado) <= 2, "duración o fotogramas no cuadran"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--solo-min", type=float, default=0)
    ap.add_argument("--cpu", action="store_true")
    a = ap.parse_args()
    render(Path(a.ep), a.solo_min, a.cpu)
