"""Utilitários para gerar as imagens e vídeos da página com o próprio oscilo_core."""
import json, os, re, sys, subprocess
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__))
# o repositório do osciloscópio (código, estados, músicas): OSCILO_ROOT ou, por padrão, a pasta ao lado
ROOT = os.path.abspath(os.environ.get("OSCILO_ROOT") or os.path.join(HERE, "..", "..", "..", "..", "novak-osciloscopio"))
PAGE = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import oscilo_core as oc

GAL = json.load(open(os.path.join(ROOT, "estados", "galeria.json")))["items"]
_cache = {}


def track(tid):
    if tid in _cache:
        return _cache[tid]
    if tid.startswith("stems-"):
        for name in os.listdir(os.path.join(ROOT, "stems")):
            if "stems-" + re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-") == tid:
                a = oc.load_stemset(os.path.join(ROOT, "stems", name), name)
                break
        else:
            raise KeyError(tid)
    else:
        f = next(n for n in os.listdir(os.path.join(ROOT, "uploads")) if n.startswith(tid + "_"))
        a = oc.load_audio(os.path.join(ROOT, "uploads", f))
    _cache[tid] = a
    return a


def item(i):
    it = GAL[i]
    return track(it["track"]), oc.state_from_dict(it["state"])


def render(audio, st, w=900, h=900, view_memory=None):
    fig, _ = oc.render_figure(audio, st, width=w, height=h, view_memory=view_memory)
    fig.canvas.draw()
    a = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
    plt.close(fig)
    im = Image.fromarray(a)
    if im.size != (w, h):
        im = im.resize((w, h), Image.LANCZOS)
    return im


def save(im, name, q=86):
    p = os.path.join(PAGE, "img", name)
    im.save(p, "WEBP", quality=q, method=6)
    return p


def video(frames_iter, name, fps=30, w=900, h=900, crf=26):
    """Escreve um MP4 H.264 a partir de imagens PIL."""
    p = os.path.join(PAGE, "vid", name)
    cmd = [oc.ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-crf", str(crf), "-preset", "slow", "-movflags", "+faststart", p]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for im in frames_iter:
        pr.stdin.write(np.asarray(im.convert("RGB")).tobytes())
    pr.stdin.close()
    pr.wait()
    return p
