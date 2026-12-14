"""Gera as imagens e vídeos da página.  uso: python gerar.py modos quant formas exemplos hero bandas"""
import sys, time, warnings
warnings.filterwarnings("ignore")
from base import *

ED = "65b1189a637d"            # Electro Dub
T0 = 105.15
BG, INK, LILAC = "#0b2025", "#ece8f6", "#c9c3e6"
CLEAN = dict(bg_color=BG, line_color=INK, grid_color=LILAC, color_mode="fixed", show_grid=True,
             grid_alpha=0.18, line_width=1.3, gain=0.85)


def tone():
    sr, d = 44100, 3.0
    t = np.arange(int(sr * d)) / sr
    return oc.audio_from_array(np.vstack([np.sin(2 * np.pi * 220 * t), np.sin(2 * np.pi * 330 * t + np.pi / 4)]), sr, "tom")


def modos():
    tom, mus = tone(), track(ED)
    for tag, a, t0, win in (("tom", tom, 1.0, 1000 / 110 * 2), ("mus", mus, T0, 30.0)):
        base = oc.OscState(t0=t0, window_ms=win, xy_source="LR", **CLEAN)
        save(render(a, replace(base, mode="sweep"), 640, 640), f"m-sweep-{tag}.webp")
        save(render(a, replace(base, mode="xy"), 640, 640), f"m-xy-{tag}.webp")
        save(render(a, replace(base, mode="3d", z_source="time", yaw_deg=38, pitch_deg=22, perspective=0.35,
                                depth=1.2, depth_fade=0.3, zoom=0.95), 640, 640), f"m-3d-{tag}.webp")


QN = [0, 33, 17, 9, 5, 3]


def quant():
    a = track(ED)
    base = oc.OscState(t0=T0, mode="sweep", window_ms=14, linearization=1.0, method="rdp", max_vertices=48,
                       tolerance=0.0, show_original=True, original_alpha=0.35, original_color=LILAC,
                       show_vertices=True, vertex_size=5, vertex_color="#f2c14e", grid_style="quant",
                       **{**CLEAN, "line_color": "#f2c14e", "line_width": 1.8, "grid_alpha": 0.3})
    for i, n in enumerate(QN):
        st = replace(base, quant_levels=n, show_grid=n > 0)
        save(render(a, st, 900, 900), f"q-{i}.webp")
    xy = oc.OscState(t0=T0, mode="xy", xy_source="hilbert", upsample=2, period_lock=True, periods=1, window_ms=30,
                     linearization=1.0, max_vertices=14, close_path=True, quant_grid="lattice",
                     lattice_show=True, lattice_alpha=0.45, lattice_step=0.25, show_original=True,
                     original_alpha=0.3, original_color=LILAC, show_vertices=True, vertex_size=5,
                     vertex_color="#f2c14e", **{**CLEAN, "show_grid": False, "line_color": "#f2c14e", "line_width": 1.8})
    for kind in ("square", "triangular", "bisect"):
        save(render(a, replace(xy, lattice_kind=kind, lattice_step=1.0 if kind == "bisect" else 0.25,
                               lattice_levels=4, lattice_density=0.7), 640, 640), f"q-lat-{kind}.webp")


P = oc.PRESETS
FORMAS = [  # (arquivo, preset, ajustes)
    ("contorno", "polígono", dict(bg_color=BG, line_color=INK, line_width=1.6)),
    ("chapado", "uzui · 3D fatias coloridas", dict(mode="xy", fill_mode="flat", fill_offset=2)),
    ("facetas", "uzui · gema facetada", {}),
    ("facetas-tons", "uzui · gema em tons", {}),
    ("ecos", "uzui · ecos concêntricos", {}),
    ("rosacea", "uzui · rosácea em ecos", {}),
    ("aprox", "leituras · onde discordam", {}),
    ("residuo", "resíduo · o que a linha deixa de fora", dict(bg_color=BG, original_color=INK, original_alpha=0.6)),
    ("faixas-grade", "uzui · mosaico triangular", dict(fill_mode="lattice", lattice_step=0.25)),
    ("celulas", "uzui · mosaico triangular", dict(lattice_kind="square", lattice_step=0.12)),
    ("mosaico-tri", "uzui · mosaico triangular", {}),
    ("bissecao", "uzui · mosaico de bisseção", {}),
    ("refinado", "uzui · mosaico refinado na curva", {}),
    ("truchet", "uzui · mosaico de bisseção", dict(lattice_kind="truchet", lattice_step=0.25)),
    ("cordilheira", "uzui · 3D cordilheira", {}),
    ("fatias", "uzui · 3D fatias coloridas", {}),
    ("mola", "uzui · 3D mola em fita", {}),
    ("fita-chao", "uzui · 3D fita na grade do chão", {}),
    ("paineis", "uzui · 3D painéis no chão", dict(bg_color=BG, original_color=INK, original_alpha=0.6)),
    ("piramides", "pirâmides · grade fixa", {}),
    ("sweep-pintado", "sweep · bandas em faixas", {}),
    ("memoria", "memória · o passado simplifica", {}),
]


def formas(only=None):
    a = track(ED)
    for f, pre, over in FORMAS:
        if only and f not in only:
            continue
        st = replace(oc.apply_preset(oc.OscState(t0=T0), pre), **over)
        save(render(a, st, 640, 640), f"f-{f}.webp")
        print("forma", f)


EXEMPLOS = [43, 49, 58, 62, 30, "pirâmides · grade fixa", "uzui · 3D cordilheira"]
DT = 0.15
NT = 6


def exemplos():
    for r, i in enumerate(EXEMPLOS):
        if isinstance(i, str):
            a, st = track(ED), oc.apply_preset(oc.OscState(t0=T0), i)
        else:
            a, st = item(i)
        st = replace(st, grid_labels=False)
        mem = {}
        for k in range(NT):
            im = render(a, replace(st, t0=st.t0 + k * DT), 480, 480, view_memory=mem)
            save(im, f"e-{r}-{k}.webp", q=82)
        print("exemplo", i)


def clip(name, a, st, dur, speed, w, h, fps=30, t_start=None):
    """Vídeo com o tempo da música a `speed` × o tempo real (devagar)."""
    t_start = st.t0 if t_start is None else t_start
    n = int(dur * fps)
    mem = {}

    def frames():
        for i in range(n):
            yield render(a, replace(st, t0=t_start + i / fps * speed), w, h, view_memory=mem)
            if i % 60 == 0:
                print(name, i, "/", n, flush=True)
    video(frames(), name, fps, w, h)


def hero():
    a, st = item(43)
    clip("hero.mp4", a, replace(st, fluidity=0.85), 14, 0.45, 900, 900, t_start=st.t0 - 3)


def bandas():
    a = track(ED)
    st = oc.apply_preset(oc.OscState(t0=T0), "sweep · bandas em faixas")
    clip("bandas.mp4", a, replace(st, fluidity=0.85), 12, 0.4, 1280, 640, t_start=T0 - 2)



def aprox():
    """Controle da aproximação: mínimos quadrados (pwl_fit), λ de 0 a 1 em 11 passos."""
    a = track(ED)
    base = oc.OscState(t0=T0, mode="xy", xy_source="hilbert", upsample=2, period_lock=True, periods=1,
                       auto_center=True, close_path=False, method="pwl_fit", transition="schedule",
                       max_vertices=7, tolerance=0.0, show_original=True, original_alpha=0.55,
                       original_color=LILAC, show_vertices=True, vertex_size=7, vertex_color="#f2c14e",
                       **{**CLEAN, "show_grid": False, "line_color": "#f2c14e", "line_width": 2.4})
    counts = []
    for i in range(11):
        st = replace(base, linearization=i / 10)
        fr = oc.build_frame(a, st)
        counts.append(len(fr.V))
        save(render(a, st, 900, 900), f"s4-aprox-{i:02d}.webp")
    print("counts", counts, "n", fr.n)


if __name__ == "__main__":
    for job in sys.argv[1:]:
        t = time.time()
        globals()[job]()
        print(job, "ok", round(time.time() - t, 1), "s", flush=True)
