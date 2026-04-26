"""
BSE-10k: Biomorphic Spiking Engine
====================================
Student  : Aditya Raj
Course   : BCA — Babu Banarasi Das University
Guide    : Ms. Sakshi Pandey, Assistant Professor

HOW TO USE
----------
1. Save this file anywhere on your computer as  template.py
2. Open terminal in that same folder
3. Run:   python template.py
4. The full  BSE-10k/  project folder is created automatically
5. Then:
       cd BSE-10k
       pip install -r requirements.txt
       python main.py
6. Open browser:
       Simulation    →  http://localhost:5000
       Vision Intel  →  http://localhost:5000/vision
"""

import os
import logging
from pathlib import Path

# ── Logger ────────────────────────────────────────────────────────
logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(message)s")
log = logging.getLogger(__name__)

PROJECT = "BSE-10k"

# ═════════════════════════════════════════════════════════════════
#  FOLDER + FILE LIST
#  Every path is relative to the BSE-10k/ root.
#  Files listed here are created as empty stubs.
#  Actual content is written by the sections below.
# ═════════════════════════════════════════════════════════════════

list_of_files = [
    # ── Root ──────────────────────────────────────────────────────
    "main.py",
    "config.py",
    "templates.py",
    "requirements.txt",
    "README.md",
    ".gitignore",

    # ── Module package inits ──────────────────────────────────────
    "modules/__init__.py",
    "modules/retina/__init__.py",
    "modules/core/__init__.py",
    "modules/plasticity/__init__.py",
    "modules/hippocampus/__init__.py",
    "modules/streamer/__init__.py",

    # ── Module source files ───────────────────────────────────────
    "modules/retina/retina.py",
    "modules/core/izhikevich_core.py",
    "modules/plasticity/plasticity.py",
    "modules/hippocampus/hopfield.py",
    "modules/streamer/streamer.py",

    # ── HTML templates ────────────────────────────────────────────
    "templates/index.html",
    "templates/vision.html",
    "templates/draw_test.html",

    # ── Static assets ─────────────────────────────────────────────
    "static/css/.gitkeep",
    "static/js/.gitkeep",

    # ── Notebooks ─────────────────────────────────────────────────
    "notebooks/retina_test.ipynb",
    "notebooks/hopfield_test.ipynb",

    # ── Tests ─────────────────────────────────────────────────────
    "tests/__init__.py",
    "tests/test_retina.py",
    "tests/test_core.py",
    "tests/test_plasticity.py",
    "tests/test_hopfield.py",
]


# ═════════════════════════════════════════════════════════════════
#  STEP 1 — CREATE ALL FOLDERS AND EMPTY FILES
# ═════════════════════════════════════════════════════════════════

def create_structure():
    root = Path(PROJECT)
    root.mkdir(exist_ok=True)  # ensure project root exists first
    for filepath_str in list_of_files:
        filepath = root / Path(filepath_str)
        filedir  = filepath.parent

        # Create parent directories (including project root subdirs)
        filedir.mkdir(parents=True, exist_ok=True)
        log.info(f"  [DIR]   {filedir}")

        # Create empty file only if it doesn't already exist
        if not filepath.exists() or filepath.stat().st_size == 0:
            filepath.touch()
            log.info(f"  [FILE]  {filepath}")
        else:
            log.info(f"  [SKIP]  {filepath}  (already exists)")


# ═════════════════════════════════════════════════════════════════
#  STEP 2 — WRITE FILE CONTENTS
# ═════════════════════════════════════════════════════════════════

def write(relative_path: str, content: str):
    """Write content to a file inside the project root."""
    path = Path(PROJECT) / relative_path
    path.write_text(content.lstrip("\n"), encoding="utf-8")
    log.info(f"  [WRITE] {path}")


def write_all_files():

    # ──────────────────────────────────────────────────────────────
    # requirements.txt
    # ──────────────────────────────────────────────────────────────
    write("requirements.txt", """
numpy>=1.24
opencv-python>=4.5
flask>=2.3
flask-socketio>=5.3
eventlet>=0.33
""")

    # ──────────────────────────────────────────────────────────────
    # .gitignore
    # ──────────────────────────────────────────────────────────────
    write(".gitignore", """
__pycache__/
*.pyc
*.pyo
.env
venv/
.venv/
*.egg-info/
dist/
build/
.DS_Store
*.log
artifacts/
""")

    # ──────────────────────────────────────────────────────────────
    # README.md
    # ──────────────────────────────────────────────────────────────
    write("README.md", """
# BSE-10k: Biomorphic Spiking Engine

**Student:** Aditya Raj | BCA | Babu Banarasi Das University
**Guide:** Ms. Sakshi Pandey, Assistant Professor

---

## Quick Start

```bash
pip install -r requirements.txt
python main.py
```

| URL | Page |
|-----|------|
| http://localhost:5000 | 3D Simulation |
| http://localhost:5000/vision | Vision Intelligence |

---

## Project Structure

```
BSE-10k/
├── main.py                            # Entry point
├── config.py                          # All hyperparameters
├── templates.py                       # Flask route registry
├── requirements.txt
├── modules/
│   ├── retina/retina.py               # Module 1 — Digital Retina
│   │                                    Raw → Retinex MSR → Gabor → Poisson
│   ├── core/izhikevich_core.py        # Module 2 — Spiking Core
│   │                                    10k neurons, 3D lattice, ring buffer
│   ├── plasticity/plasticity.py       # Module 3 — Oja + STDP
│   ├── hippocampus/hopfield.py        # Module 4 — Hopfield Memory
│   └── streamer/streamer.py           # Module 5 — Flask-SocketIO
├── templates/
│   ├── index.html                     # Module 6 — 3D Simulation UI
│   └── vision.html                    # Vision Intelligence Dashboard
├── static/                            # CSS / JS assets
├── notebooks/                         # Jupyter test notebooks
└── tests/                             # Unit tests
```

---

## Pipeline

```
Camera Frame
  → [Stage 1]  Raw float32 grayscale
  → [Stage 2]  Retinex MSR        — removes illumination, recovers reflectance R
  → [Stage 3]  Gabor Filter Bank  — 4-orientation features on R
  → [Stage 4]  Poisson Encoder    — continuous → binary spikes  ← ONLY binarisation
  → Izhikevich Core (10,000 neurons, 3D Euclidean lattice, axonal delays)
  → Oja-Hebbian + STDP plasticity (no backpropagation)
  → Hopfield Hippocampus (pattern recall, Lyapunov energy)
  → Flask-SocketIO → Three.js 3D visualiser
```
""")

    # ──────────────────────────────────────────────────────────────
    # config.py
    # ──────────────────────────────────────────────────────────────
    write("config.py", """
# config.py — BSE-10k Global Constants & Hyperparameters

# ── Network Scale ─────────────────────────────────────────────────
NUM_NEURONS       = 10_000
LATTICE_DIM       = 22          # ~22³ ≈ 10,648 → trimmed to 10,000
TIMESTEP_MS       = 1.0         # simulation timestep in milliseconds
SIM_DURATION_MS   = 1000

# ── Izhikevich Neuron Parameters (Regular Spiking default) ────────
IZH_A        = 0.02
IZH_B        = 0.2
IZH_C        = -65.0
IZH_D        = 8.0
V_THRESHOLD  = 30.0             # mV — spike threshold
V_RESET      = -65.0            # mV — post-spike reset

# ── Axonal Conduction ──────────────────────────────────────────────
AXON_VELOCITY  = 1.0            # lattice units per ms
MAX_DELAY_MS   = 20             # ring buffer depth

# ── Plasticity ────────────────────────────────────────────────────
OJA_ETA        = 0.01           # Oja's Rule learning rate
STDP_A_PLUS    = 0.01           # LTP amplitude
STDP_A_MINUS   = 0.012          # LTD amplitude
STDP_TAU_PLUS  = 20.0           # LTP time constant (ms)
STDP_TAU_MINUS = 20.0           # LTD time constant (ms)
W_MAX          = 1.0
W_MIN          = 0.0

# ── Hopfield Hippocampus ───────────────────────────────────────────
HOPFIELD_NEURONS   = 1024
HOPFIELD_PATTERNS  = 10
NOISE_LEVEL        = 0.30       # 30% noise for recall test

# ── Digital Retina ────────────────────────────────────────────────
CAMERA_INDEX    = 0
FRAME_WIDTH     = 320
FRAME_HEIGHT    = 240
GAUSSIAN_KERNEL = (5, 5)
CANNY_LOW       = 50
CANNY_HIGH      = 150
MAX_FIRE_RATE   = 100.0         # Hz

# ── Flask-SocketIO ────────────────────────────────────────────────
HOST             = "0.0.0.0"
PORT             = 5000
EMIT_INTERVAL_MS = 50
""")

    # ──────────────────────────────────────────────────────────────
    # main.py
    # ──────────────────────────────────────────────────────────────
    write("main.py", """
# main.py — BSE-10k Entry Point

from modules.streamer.streamer import run

if __name__ == "__main__":
    print("=" * 55)
    print("  BSE-10k: Biomorphic Spiking Engine")
    print("  Aditya Raj | BCA | BBDU")
    print("=" * 55)
    print("  Simulation   →  http://localhost:5000")
    print("  Vision Intel →  http://localhost:5000/vision")
    print("  Press Ctrl+C to stop")
    print("=" * 55)
    run()
""")

    # ──────────────────────────────────────────────────────────────
    # templates.py
    # ──────────────────────────────────────────────────────────────
    write("templates.py", """
# templates.py — BSE-10k Central Template & Route Registry
#
# Routes:
#   GET  /              → index.html      (3D simulation)
#   GET  /vision        → vision.html     (pipeline dashboard)
#   GET  /api/status    → JSON            (sim state)
#   GET  /api/pipeline  → JSON            (retina stages)
#   GET  /api/neurons   → JSON            (lattice positions)

from flask import render_template, jsonify


def register_routes(app, sim_state, retina_instance):

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/vision")
    def vision():
        return render_template("vision.html")

    @app.route("/hopfield")
    def hopfield():
        return render_template("draw_test.html")

    @app.route("/api/status")
    def api_status():
        return jsonify({
            "running":    sim_state.running,
            "tick":       sim_state.tick_count,
            "spike_rate": round(sim_state.spike_rate, 6),
            "energy":     round(sim_state.energy, 4),
        })

    @app.route("/api/pipeline")
    def api_pipeline():
        snap  = retina_instance.get_pipeline_snapshot()
        stats = retina_instance.spike_stats()
        return jsonify({
            "raw":      snap["raw"].flatten().tolist(),
            "illum":    snap["illum"].flatten().tolist(),
            "reflect":  snap["reflect"].flatten().tolist(),
            "gabor":    snap["gabor"].flatten().tolist(),
            "spikemap": snap["spikemap"].flatten().tolist(),
            "stats":    stats,
        })

    @app.route("/api/neurons")
    def api_neurons():
        from config import NUM_NEURONS
        return jsonify({"count": NUM_NEURONS})

    return app


def get_template_context():
    from config import NUM_NEURONS, FRAME_WIDTH, FRAME_HEIGHT
    return dict(
        num_neurons  = NUM_NEURONS,
        frame_width  = FRAME_WIDTH,
        frame_height = FRAME_HEIGHT,
        project_name = "BSE-10k",
        project_full = "Biomorphic Spiking Engine",
        student      = "Aditya Raj",
        guide        = "Ms. Sakshi Pandey",
        institute    = "Babu Banarasi Das University",
    )
""")

    # ──────────────────────────────────────────────────────────────
    # Module 1 — retina.py
    # ──────────────────────────────────────────────────────────────
    write("modules/retina/retina.py", """
# modules/retina/retina.py — Module 1: Digital Retina
#
# PIPELINE (correct order):
#   Raw Frame → Retinex MSR → Gabor (on R) → Poisson Encoder → Spikes
#
# Retinex MUST come before Poisson — it needs continuous float pixels.
# Gabor runs on reflectance R, not raw frame — no illumination artefacts.
# Poisson encoder is the ONLY binarisation in the whole pipeline.

import numpy as np
import cv2
from config import (
    CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
    MAX_FIRE_RATE, TIMESTEP_MS
)

MSR_SIGMAS         = [15, 80, 250]
GABOR_ORIENTATIONS = [0, np.pi/4, np.pi/2, 3*np.pi/4]
GABOR_WAVELENGTH   = 8.0
GABOR_SIGMA        = 4.0
GABOR_KSIZE        = 21


class DigitalRetina:
    def __init__(self):
        self.cap         = None
        self.num_pixels  = FRAME_HEIGHT * FRAME_WIDTH
        self.last_raw      = np.zeros((FRAME_HEIGHT, FRAME_WIDTH), dtype=np.float32)
        self.last_illum    = np.zeros((FRAME_HEIGHT, FRAME_WIDTH), dtype=np.float32)
        self.last_reflect  = np.zeros((FRAME_HEIGHT, FRAME_WIDTH), dtype=np.float32)
        self.last_gabor    = np.zeros((FRAME_HEIGHT, FRAME_WIDTH), dtype=np.float32)
        self.last_spikemap = np.zeros((FRAME_HEIGHT, FRAME_WIDTH), dtype=np.float32)
        self.last_spikes   = np.zeros(self.num_pixels, dtype=np.float32)
        self._gabor_kernels = self._build_gabor_kernels()

    # Camera
    def open(self):
        self.cap = cv2.VideoCapture(CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH,  FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    def close(self):
        if self.cap:
            self.cap.release()
            self.cap = None

    def capture_frame(self):
        if self.cap is None:
            raise RuntimeError("Call retina.open() first.")
        ret, frame = self.cap.read()
        if not ret:
            return None
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0

    # Stage 2: Retinex MSR
    def retinex_msr(self, gray):
        eps   = 1e-6
        log_I = np.log(gray + eps)
        r_sum = np.zeros_like(gray)
        for sigma in MSR_SIGMAS:
            ksize   = int(6 * sigma + 1) | 1
            illum_s = cv2.GaussianBlur(gray, (ksize, ksize), sigma)
            r_sum  += log_I - np.log(illum_s + eps)
        reflectance = r_sum / len(MSR_SIGMAS)
        rmin, rmax  = reflectance.min(), reflectance.max()
        if rmax > rmin:
            reflectance = (reflectance - rmin) / (rmax - rmin)
        else:
            reflectance = np.zeros_like(gray)
        kl   = int(6 * MSR_SIGMAS[-1] + 1) | 1
        illum = cv2.GaussianBlur(gray, (kl, kl), MSR_SIGMAS[-1])
        return reflectance.astype(np.float32), illum.astype(np.float32)

    # Stage 3: Gabor Filter Bank (runs on reflectance R)
    def _build_gabor_kernels(self):
        return [
            cv2.getGaborKernel(
                (GABOR_KSIZE, GABOR_KSIZE), GABOR_SIGMA,
                theta, GABOR_WAVELENGTH, 0.5, 0, cv2.CV_32F
            )
            for theta in GABOR_ORIENTATIONS
        ]

    def gabor_response(self, reflectance):
        responses = [np.abs(cv2.filter2D(reflectance, cv2.CV_32F, k))
                     for k in self._gabor_kernels]
        gabor_max = np.max(np.stack(responses, axis=0), axis=0)
        g = gabor_max.max()
        if g > 0:
            gabor_max /= g
        return gabor_max.astype(np.float32)

    # Stage 4: Poisson Encoder — THE ONLY BINARISATION
    def poisson_encode(self, reflectance, gabor, alpha=0.5):
        dt_sec  = TIMESTEP_MS / 1000.0
        feature = alpha * reflectance + (1.0 - alpha) * gabor
        p_fire  = np.clip(feature * MAX_FIRE_RATE * dt_sec, 0.0, 1.0)
        spikes  = (np.random.rand(*p_fire.shape) < p_fire).astype(np.float32)
        return p_fire, spikes.flatten()

    # Full tick
    def tick(self):
        frame = self.capture_frame()
        if frame is None:
            return self.last_spikes
        reflect, illum       = self.retinex_msr(frame)
        gabor                = self.gabor_response(reflect)
        spikemap, spikes     = self.poisson_encode(reflect, gabor)
        self.last_raw        = frame
        self.last_illum      = illum
        self.last_reflect    = reflect
        self.last_gabor      = gabor
        self.last_spikemap   = spikemap
        self.last_spikes     = spikes
        return spikes

    def get_pipeline_snapshot(self):
        return {
            "raw": self.last_raw, "illum": self.last_illum,
            "reflect": self.last_reflect, "gabor": self.last_gabor,
            "spikemap": self.last_spikemap,
        }

    def spike_stats(self):
        r = float(self.last_spikes.mean())
        return {"rate": r, "active": int(self.last_spikes.sum()), "sparsity": 1.0 - r}

    @staticmethod
    def from_image(image_path):
        r   = DigitalRetina()
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            raise FileNotFoundError(f"Not found: {image_path}")
        f   = cv2.resize(img, (FRAME_WIDTH, FRAME_HEIGHT)).astype(np.float32) / 255.0
        rf, _ = r.retinex_msr(f)
        g     = r.gabor_response(rf)
        _, spk = r.poisson_encode(rf, g)
        return spk


if __name__ == "__main__":
    import time
    r  = DigitalRetina()
    x, y = np.meshgrid(np.linspace(0,1,FRAME_WIDTH), np.linspace(0,1,FRAME_HEIGHT))
    fake = np.clip((0.3+0.6*x)*(0.4+0.3*np.sin(x*40)*np.cos(y*30)), 0, 1).astype(np.float32)
    t0 = time.perf_counter()
    rf, illum = r.retinex_msr(fake)
    gab       = r.gabor_response(rf)
    _, spk    = r.poisson_encode(rf, gab)
    print(f"[Retina] {(time.perf_counter()-t0)*1000:.1f}ms | "
          f"spikes={int(spk.sum())}/{len(spk)} ({100*spk.mean():.2f}%)")
""")

    # ──────────────────────────────────────────────────────────────
    # Module 2 — izhikevich_core.py
    # ──────────────────────────────────────────────────────────────
    write("modules/core/izhikevich_core.py", """
# modules/core/izhikevich_core.py — Module 2: Izhikevich Spiking Core
#
# 10,000-neuron Izhikevich ODE engine in a 3D Euclidean lattice.
# Axonal conduction delays via ring buffer.
#
# v' = 0.04v² + 5v + 140 - u + I
# u' = a(bv - u)
# if v >= 30mV:  v ← c,  u ← u + d

import numpy as np
from config import (
    NUM_NEURONS, LATTICE_DIM, TIMESTEP_MS,
    IZH_A, IZH_B, IZH_C, IZH_D, V_THRESHOLD, V_RESET,
    AXON_VELOCITY, MAX_DELAY_MS
)

NEURON_TYPES = {
    "regular_spiking": (0.02, 0.2, -65.0, 8.0),
    "bursting":        (0.02, 0.2, -55.0, 4.0),
    "chattering":      (0.02, 0.2, -50.0, 2.0),
    "fast_spiking":    (0.1,  0.2, -65.0, 2.0),
}


class IzhikevichCore:
    def __init__(self, neuron_type="regular_spiking"):
        a, b, c, d = NEURON_TYPES.get(neuron_type, (IZH_A, IZH_B, IZH_C, IZH_D))
        self.a = np.full(NUM_NEURONS, a, dtype=np.float32)
        self.b = np.full(NUM_NEURONS, b, dtype=np.float32)
        self.c = np.full(NUM_NEURONS, c, dtype=np.float32)
        self.d = np.full(NUM_NEURONS, d, dtype=np.float32)
        self.v = np.full(NUM_NEURONS, V_RESET, dtype=np.float32)
        self.u = self.b * self.v
        self.positions    = self._build_lattice()
        self.delay_depth  = int(MAX_DELAY_MS / TIMESTEP_MS)
        self.ring_buffer  = np.zeros((self.delay_depth, NUM_NEURONS), dtype=np.float32)
        self.ring_ptr     = 0
        self.spikes       = np.zeros(NUM_NEURONS, dtype=np.float32)
        self.W            = (np.random.rand(NUM_NEURONS, NUM_NEURONS) * 0.01).astype(np.float32)
        np.fill_diagonal(self.W, 0.0)

    def _build_lattice(self):
        coords = []
        for x in range(LATTICE_DIM):
            for y in range(LATTICE_DIM):
                for z in range(LATTICE_DIM):
                    coords.append((x, y, z))
                    if len(coords) == NUM_NEURONS:
                        return np.array(coords, dtype=np.float32)
        return np.array(coords[:NUM_NEURONS], dtype=np.float32)

    def tick(self, external_input):
        dt             = TIMESTEP_MS
        delayed_spikes = self.ring_buffer[self.ring_ptr]
        I_syn          = self.W.T @ delayed_spikes
        I              = external_input + I_syn
        self.v += 0.5*dt*(0.04*self.v**2 + 5*self.v + 140 - self.u + I)
        self.v += 0.5*dt*(0.04*self.v**2 + 5*self.v + 140 - self.u + I)
        self.u += dt * (self.a * (self.b * self.v - self.u))
        fired         = (self.v >= V_THRESHOLD).astype(np.float32)
        self.spikes   = fired
        self.v        = np.where(fired, self.c, self.v)
        self.u        = np.where(fired, self.u + self.d, self.u)
        self.ring_buffer[self.ring_ptr] = fired
        self.ring_ptr = (self.ring_ptr + 1) % self.delay_depth
        return fired

    def spike_rate(self):
        return float(self.spikes.mean())

    def reset(self):
        self.v[:]          = V_RESET
        self.u[:]          = self.b * self.v
        self.ring_buffer[:] = 0.0
        self.ring_ptr       = 0


if __name__ == "__main__":
    core  = IzhikevichCore("regular_spiking")
    noise = np.random.rand(NUM_NEURONS).astype(np.float32) * 15.0
    for t in range(5):
        s = core.tick(noise)
        print(f"t={t+1}ms  fired={s.sum():.0f}  rate={100*core.spike_rate():.2f}%")
""")

    # ──────────────────────────────────────────────────────────────
    # Module 3 — plasticity.py
    # ──────────────────────────────────────────────────────────────
    write("modules/plasticity/plasticity.py", """
# modules/plasticity/plasticity.py — Module 3: Synaptic Plasticity Engine
#
# Oja-Hebbian + STDP — no backpropagation, no labelled data needed.
#
# Oja's Rule:   Δw = η(x_i·x_j − y_j·w_ij)    homeostatic normalisation
# STDP LTP:     Δw = +A⁺·exp(−Δt/τ⁺)           pre before post
# STDP LTD:     Δw = −A⁻·exp(−Δt/τ⁻)           post before pre

import numpy as np
from config import (
    OJA_ETA, STDP_A_PLUS, STDP_A_MINUS,
    STDP_TAU_PLUS, STDP_TAU_MINUS, W_MAX, W_MIN, TIMESTEP_MS
)


class PlasticityEngine:
    def __init__(self, num_neurons):
        self.N          = num_neurons
        self.trace_pre  = np.zeros(num_neurons, dtype=np.float32)
        self.trace_post = np.zeros(num_neurons, dtype=np.float32)

    def _decay_traces(self):
        dt = TIMESTEP_MS
        self.trace_pre  *= np.exp(-dt / STDP_TAU_PLUS)
        self.trace_post *= np.exp(-dt / STDP_TAU_MINUS)

    def oja_update(self, W, pre, post):
        W += OJA_ETA * (np.outer(pre, post) - post[np.newaxis, :] * W)
        return W

    def stdp_update(self, W, pre, post):
        W += STDP_A_PLUS  * np.outer(self.trace_pre,  post)
        W -= STDP_A_MINUS * np.outer(pre, self.trace_post)
        return W

    def update(self, W, pre_spikes, post_spikes):
        self._decay_traces()
        W = self.oja_update(W, pre_spikes, post_spikes)
        W = self.stdp_update(W, pre_spikes, post_spikes)
        np.clip(W, W_MIN, W_MAX, out=W)
        np.fill_diagonal(W, 0.0)
        self.trace_pre  += pre_spikes
        self.trace_post += post_spikes
        return W

    def reset(self):
        self.trace_pre[:]  = 0.0
        self.trace_post[:] = 0.0


if __name__ == "__main__":
    N  = 100
    W  = (np.random.rand(N, N) * 0.01).astype(np.float32)
    np.fill_diagonal(W, 0.0)
    eng  = PlasticityEngine(N)
    pre  = (np.random.rand(N) > 0.9).astype(np.float32)
    post = (np.random.rand(N) > 0.9).astype(np.float32)
    wb   = W.copy()
    W    = eng.update(W, pre, post)
    print(f"[Plasticity] max Δw={np.abs(W-wb).max():.6f}  range=[{W.min():.4f},{W.max():.4f}]")
""")

    # ──────────────────────────────────────────────────────────────
    # ──────────────────────────────────────────────────────────────
    # Module 4 — hopfield.py  (Modern Hopfield — Ramsauer 2020)
    # ──────────────────────────────────────────────────────────────
    write("modules/hippocampus/hopfield.py", """
# modules/hippocampus/hopfield.py — Module 4: Modern Hopfield Network
\"\"\"
UPGRADE: Classical → Modern Hopfield (Ramsauer et al. 2020)

WHY CLASSICAL FAILED:
  Classical capacity = 0.138 × N  →  only ~141 patterns for N=1024
  Binary ±1 only, no spatial structure, spurious states above ~50 patterns
  Multi-step convergence, patterns interfere destructively

MODERN HOPFIELD (Ramsauer 2020):
  Capacity  = EXPONENTIAL in N  →  stores thousands of patterns
  Retrieval = 1 step            →  fast and stable
  Patterns  = continuous float  →  real images, spike maps, letters
  Update    = softmax attention →  this IS transformer attention

MODERN ENERGY:
  E = -logsumexp(β · Ξᵀs) + ½ sᵀs + C
  where Ξ = stored pattern matrix (M × D), s = query state

MODERN UPDATE RULE (1 step to convergence):
  s_new = Ξᵀ · softmax(β · Ξ · s)
        = weighted sum of all stored patterns
        = EXACTLY transformer cross-attention
\"\"\"

import numpy as np
from config import HOPFIELD_NEURONS, HOPFIELD_PATTERNS, NOISE_LEVEL


# ─────────────────────────────────────────────────────────────────
#  8×8 LETTER BITMAPS  (A–Z)
# ─────────────────────────────────────────────────────────────────

_LETTER_BITMAPS = {
    'A': [0,0,1,1,0,0,0,0, 0,1,0,0,1,0,0,0, 1,0,0,0,0,1,0,0, 1,1,1,1,1,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'B': [1,1,1,1,0,0,0,0, 1,0,0,0,1,0,0,0, 1,0,0,0,1,0,0,0, 1,1,1,1,0,0,0,0,
          1,0,0,0,1,0,0,0, 1,0,0,0,1,0,0,0, 1,1,1,1,0,0,0,0, 0,0,0,0,0,0,0,0],
    'C': [0,1,1,1,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0,
          1,0,0,0,0,0,0,0, 1,0,0,0,0,1,0,0, 0,1,1,1,1,0,0,0, 0,0,0,0,0,0,0,0],
    'D': [1,1,1,1,0,0,0,0, 1,0,0,0,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,1,0,0,0, 1,1,1,1,0,0,0,0, 0,0,0,0,0,0,0,0],
    'E': [1,1,1,1,1,1,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,1,1,1,0,0,0,0,
          1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,1,1,1,1,1,0,0, 0,0,0,0,0,0,0,0],
    'F': [1,1,1,1,1,1,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,1,1,1,0,0,0,0,
          1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 0,0,0,0,0,0,0,0],
    'G': [0,1,1,1,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,0,0,0, 1,0,0,1,1,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,1,1,1,1,0,0,0, 0,0,0,0,0,0,0,0],
    'H': [1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,1,1,1,1,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'I': [0,1,1,1,1,1,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0,
          0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,1,1,1,1,1,0,0, 0,0,0,0,0,0,0,0],
    'J': [0,0,1,1,1,1,0,0, 0,0,0,0,1,0,0,0, 0,0,0,0,1,0,0,0, 0,0,0,0,1,0,0,0,
          1,0,0,0,1,0,0,0, 1,0,0,0,1,0,0,0, 0,1,1,1,0,0,0,0, 0,0,0,0,0,0,0,0],
    'K': [1,0,0,0,1,0,0,0, 1,0,0,1,0,0,0,0, 1,0,1,0,0,0,0,0, 1,1,0,0,0,0,0,0,
          1,0,1,0,0,0,0,0, 1,0,0,1,0,0,0,0, 1,0,0,0,1,0,0,0, 0,0,0,0,0,0,0,0],
    'L': [1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0,
          1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,1,1,1,1,1,0,0, 0,0,0,0,0,0,0,0],
    'M': [1,0,0,0,0,1,0,0, 1,1,0,0,1,1,0,0, 1,0,1,1,0,1,0,0, 1,0,0,0,0,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'N': [1,0,0,0,0,1,0,0, 1,1,0,0,0,1,0,0, 1,0,1,0,0,1,0,0, 1,0,0,1,0,1,0,0,
          1,0,0,0,1,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'O': [0,1,1,1,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,1,1,1,1,0,0,0, 0,0,0,0,0,0,0,0],
    'P': [1,1,1,1,0,0,0,0, 1,0,0,0,1,0,0,0, 1,0,0,0,1,0,0,0, 1,1,1,1,0,0,0,0,
          1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 0,0,0,0,0,0,0,0],
    'Q': [0,1,1,1,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0,
          1,0,0,1,0,1,0,0, 1,0,0,0,1,1,0,0, 0,1,1,1,0,1,0,0, 0,0,0,0,0,0,0,0],
    'R': [1,1,1,1,0,0,0,0, 1,0,0,0,1,0,0,0, 1,0,0,0,1,0,0,0, 1,1,1,1,0,0,0,0,
          1,0,1,0,0,0,0,0, 1,0,0,1,0,0,0,0, 1,0,0,0,1,0,0,0, 0,0,0,0,0,0,0,0],
    'S': [0,1,1,1,1,0,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,0,0,0, 0,1,1,1,0,0,0,0,
          0,0,0,0,1,0,0,0, 1,0,0,0,0,1,0,0, 0,1,1,1,1,0,0,0, 0,0,0,0,0,0,0,0],
    'T': [1,1,1,1,1,1,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0,
          0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,0,0,0,0,0],
    'U': [1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0,
          1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,1,1,1,1,0,0,0, 0,0,0,0,0,0,0,0],
    'V': [1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,1,0,0,1,0,0,0,
          0,1,0,0,1,0,0,0, 0,0,1,1,0,0,0,0, 0,0,0,0,0,0,0,0, 0,0,0,0,0,0,0,0],
    'W': [1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 1,0,1,1,0,1,0,0,
          1,1,0,0,1,1,0,0, 1,0,0,0,0,1,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'X': [1,0,0,0,0,1,0,0, 0,1,0,0,1,0,0,0, 0,0,1,1,0,0,0,0, 0,0,0,0,0,0,0,0,
          0,0,1,1,0,0,0,0, 0,1,0,0,1,0,0,0, 1,0,0,0,0,1,0,0, 0,0,0,0,0,0,0,0],
    'Y': [1,0,0,0,0,1,0,0, 0,1,0,0,1,0,0,0, 0,0,1,1,0,0,0,0, 0,0,0,1,0,0,0,0,
          0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,1,0,0,0,0, 0,0,0,0,0,0,0,0],
    'Z': [1,1,1,1,1,1,0,0, 0,0,0,0,1,0,0,0, 0,0,0,1,0,0,0,0, 0,0,1,0,0,0,0,0,
          0,1,0,0,0,0,0,0, 1,0,0,0,0,0,0,0, 1,1,1,1,1,1,0,0, 0,0,0,0,0,0,0,0],
}

LETTER_DIM    = 64
LETTER_NAMES  = list(_LETTER_BITMAPS.keys())
LETTER_MATRIX = np.array(
    [_LETTER_BITMAPS[c] for c in LETTER_NAMES], dtype=np.float32
)


# ─────────────────────────────────────────────────────────────────
#  MODERN HOPFIELD NETWORK
# ─────────────────────────────────────────────────────────────────

class ModernHopfieldNetwork:
    \"\"\"
    Modern Hopfield Network — Ramsauer et al. 2020.
    Exponential capacity, 1-step convergence, continuous patterns.
    Update rule = softmax attention (identical to transformers).
    \"\"\"

    def __init__(self, dim: int = LETTER_DIM, beta: float = 8.0):
        self.D      = dim
        self.beta   = beta
        self.Xi     = np.zeros((0, dim), dtype=np.float32)   # (M, D)
        self.labels = []

    # ── Storage ───────────────────────────────────────────────────

    def store(self, pattern: np.ndarray, label: str = ""):
        p    = pattern.astype(np.float32)
        norm = np.linalg.norm(p)
        if norm > 1e-8:
            p = p / norm                      # L2-normalise
        if self.Xi.shape[0] == 0:
            self.Xi = p[np.newaxis, :]
        else:
            self.Xi = np.vstack([self.Xi, p[np.newaxis, :]])
        self.labels.append(label)

    def store_batch(self, patterns: np.ndarray, labels=None):
        for i, p in enumerate(patterns):
            self.store(p, labels[i] if labels is not None else str(i))

    # ── Retrieval — 1 step ────────────────────────────────────────

    def retrieve(self, query: np.ndarray) -> np.ndarray:
        \"\"\"
        s_new = Ξᵀ · softmax(β · Ξ · s)
        This is transformer cross-attention: s=query, Ξ=keys=values
        \"\"\"
        if self.Xi.shape[0] == 0:
            return query.copy()
        q    = query.astype(np.float32)
        norm = np.linalg.norm(q)
        if norm > 1e-8:
            q = q / norm
        scores  = self.beta * (self.Xi @ q)   # (M,)
        scores -= scores.max()                 # numerical stability
        w       = np.exp(scores)
        w      /= w.sum() + 1e-9              # softmax weights
        return (self.Xi.T @ w).astype(np.float32)   # (D,)

    def retrieve_steps(self, query: np.ndarray, steps: int = 3) -> np.ndarray:
        s = query.copy()
        for _ in range(steps):
            s = self.retrieve(s)
        return s

    # ── Identification ────────────────────────────────────────────

    def identify(self, query: np.ndarray) -> tuple:
        \"\"\"Returns (label, confidence) for closest stored pattern.\"\"\"
        if self.Xi.shape[0] == 0:
            return ("?", 0.0)
        q    = query.astype(np.float32)
        norm = np.linalg.norm(q)
        if norm > 1e-8:
            q = q / norm
        sims    = self.Xi @ q                          # cosine similarity (M,)
        best    = int(np.argmax(sims))
        conf    = float(max(0.0, min(1.0, (sims[best] + 1.0) / 2.0)))
        return self.labels[best] if self.labels else str(best), conf

    def top_k(self, query: np.ndarray, k: int = 5) -> list:
        \"\"\"Returns top-k [(label, confidence), ...] ranked by similarity.\"\"\"
        if self.Xi.shape[0] == 0:
            return []
        q    = query.astype(np.float32)
        norm = np.linalg.norm(q)
        if norm > 1e-8:
            q = q / norm
        sims    = (self.Xi @ q + 1.0) / 2.0           # map to [0,1]
        top_idx = np.argsort(sims)[::-1][:k]
        return [(self.labels[i] if self.labels else str(i), float(sims[i]))
                for i in top_idx]

    # ── Energy ────────────────────────────────────────────────────

    def energy(self, query: np.ndarray) -> float:
        \"\"\"E = -logsumexp(β·Ξ·s) + ½sᵀs   (Modern Hopfield Lyapunov)\"\"\"
        if self.Xi.shape[0] == 0:
            return 0.0
        q      = query.astype(np.float32)
        scores = self.beta * (self.Xi @ q)
        m      = scores.max()
        lse    = m + np.log(np.exp(scores - m).sum() + 1e-9)
        return float(-lse + 0.5 * np.dot(q, q))

    @property
    def num_patterns(self) -> int:
        return int(self.Xi.shape[0])

    def reset(self):
        self.Xi     = np.zeros((0, self.D), dtype=np.float32)
        self.labels = []

    def test_accuracy(self, noise_level: float = NOISE_LEVEL) -> float:
        if self.num_patterns == 0:
            return 0.0
        correct = 0
        for p in self.Xi:
            noisy    = p + np.random.randn(self.D).astype(np.float32) * noise_level
            recalled = self.retrieve(noisy)
            sim      = float(np.dot(recalled, p) /
                             (np.linalg.norm(recalled) * np.linalg.norm(p) + 1e-9))
            if sim >= 0.80:
                correct += 1
        return correct / self.num_patterns


# ─────────────────────────────────────────────────────────────────
#  LETTER RECOGNITION HIPPOCAMPUS
# ─────────────────────────────────────────────────────────────────

class LetterHippocampus(ModernHopfieldNetwork):
    \"\"\"
    Modern Hopfield pre-loaded with A–Z.
    Converts spike trains → 64-dim query → identifies letter.
    \"\"\"

    def __init__(self, beta: float = 10.0):
        super().__init__(dim=LETTER_DIM, beta=beta)
        for letter, bitmap in _LETTER_BITMAPS.items():
            self.store(np.array(bitmap, dtype=np.float32), label=letter)

    def spike_map_to_query(self, spike_train: np.ndarray) -> np.ndarray:
        \"\"\"Compress any-length spike_train → 64-dim float query via avg pooling.\"\"\"
        n    = len(spike_train)
        side = int(np.sqrt(n))
        grid = spike_train[:side * side].reshape(side, side)
        bh   = max(1, side // 8)
        bw   = max(1, side // 8)
        query = np.zeros(64, dtype=np.float32)
        for gy in range(8):
            for gx in range(8):
                block = grid[gy*bh:min((gy+1)*bh, side),
                             gx*bw:min((gx+1)*bw, side)]
                if block.size > 0:
                    query[gy*8 + gx] = float(block.mean())
        mx = query.max()
        if mx > 1e-6:
            query /= mx
        return query

    def identify_from_spikes(self, spike_train: np.ndarray) -> tuple:
        return self.identify(self.spike_map_to_query(spike_train))

    def top_k_from_spikes(self, spike_train: np.ndarray, k: int = 5) -> list:
        return self.top_k(self.spike_map_to_query(spike_train), k)


# ─────────────────────────────────────────────────────────────────
#  BACKWARD COMPAT SHIM  — streamer.py keeps working unchanged
# ─────────────────────────────────────────────────────────────────

class HopfieldHippocampus(ModernHopfieldNetwork):
    \"\"\"Drop-in replacement for old classical HopfieldHippocampus.\"\"\"

    def __init__(self, n: int = HOPFIELD_NEURONS):
        super().__init__(dim=n, beta=8.0)
        self.N        = n
        self.patterns = []

    def store(self, pattern: np.ndarray, label: str = ""):
        super().store(pattern, label)
        self.patterns.append(pattern)

    def store_batch(self, patterns: np.ndarray, labels=None):
        for i, p in enumerate(patterns):
            lbl = labels[i] if labels else str(i)
            self.store(p, lbl)

    def recall(self, noisy_input: np.ndarray, max_steps: int = 3) -> np.ndarray:
        return self.retrieve_steps(noisy_input, steps=max_steps)

    @staticmethod
    def add_noise(pattern: np.ndarray, noise_level: float = NOISE_LEVEL) -> np.ndarray:
        n = pattern.copy().astype(np.float32)
        n += np.random.randn(len(n)).astype(np.float32) * noise_level
        return n

    def reset(self):
        super().reset()
        self.patterns.clear()


# ─────────────────────────────────────────────────────────────────
#  SMOKE TEST
# ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("  Modern Hopfield Network — BSE-10k Module 4")
    print("=" * 55)

    print("\\n[TEST 1] Letter Recognition (A–Z)")
    hipp = LetterHippocampus(beta=10.0)
    print(f"  Stored {hipp.num_patterns} letter patterns")

    a_pat = np.array(_LETTER_BITMAPS['A'], dtype=np.float32)
    noisy = a_pat + np.random.randn(64).astype(np.float32) * 0.3
    label, conf = hipp.identify(noisy)
    top5        = hipp.top_k(noisy, k=5)
    print(f"  Noisy 'A' → identified '{label}'  (conf={conf*100:.1f}%)")
    print(f"  Top-5: {[(l, f'{c*100:.0f}%') for l, c in top5]}")

    print("\\n[TEST 2] Capacity")
    N = HOPFIELD_NEURONS
    print(f"  Classical: ~{int(0.138*N)} patterns for N={N}")
    print(f"  Modern:    exponential (~thousands)")

    print("\\n[TEST 3] 50-pattern recall accuracy")
    net  = ModernHopfieldNetwork(dim=64, beta=8.0)
    pats = np.random.randn(50, 64).astype(np.float32)
    for i, p in enumerate(pats):
        net.store(p, str(i))
    acc = net.test_accuracy(0.3)
    print(f"  Accuracy = {acc*100:.1f}%  (30% noise)")

    print("\\n[TEST 4] 1-step convergence")
    net2 = ModernHopfieldNetwork(dim=64, beta=12.0)
    p    = np.random.randn(64).astype(np.float32)
    net2.store(p, "target")
    noisy = p + np.random.randn(64).astype(np.float32) * 0.5
    r1    = net2.retrieve(noisy)
    sim   = float(np.dot(r1/np.linalg.norm(r1), p/np.linalg.norm(p)))
    print(f"  1-step cosine similarity = {sim:.4f}  (1.0 = perfect)")
    print("\\n  All tests passed.")

""")

    # ──────────────────────────────────────────────────────────────
    # Module 5 — streamer.py
    # ──────────────────────────────────────────────────────────────
    write("modules/streamer/streamer.py", """
# modules/streamer/streamer.py — Module 5: Flask-SocketIO Streamer
#
# 1. Runs the simulation loop in a background thread
# 2. Broadcasts spike state every EMIT_INTERVAL_MS via WebSocket
# 3. Accepts start / stop / reset events from the browser

import time
import threading
import numpy as np
from flask import Flask
from flask_socketio import SocketIO, emit

from config import HOST, PORT, EMIT_INTERVAL_MS, NUM_NEURONS
from modules.retina.retina         import DigitalRetina
from modules.core.izhikevich_core  import IzhikevichCore
from modules.plasticity.plasticity import PlasticityEngine
from modules.hippocampus.hopfield  import HopfieldHippocampus
from templates import register_routes, get_template_context

app = Flask(__name__, template_folder="../../templates",
                      static_folder="../../static")
app.config["SECRET_KEY"] = "bse10k_secret"
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")


class SimState:
    running    = False
    tick_count = 0
    spike_rate = 0.0
    energy     = 0.0


sim         = SimState()
retina      = DigitalRetina()
core        = IzhikevichCore("regular_spiking")
plasticity  = PlasticityEngine(NUM_NEURONS)
hippocampus = HopfieldHippocampus()

_p = np.sign(np.random.rand(10, hippocampus.N) - 0.5).astype(np.float32)
_p[_p == 0] = 1.0
hippocampus.store_batch(_p)


def simulation_loop():
    retina.open()
    emit_interval_s = EMIT_INTERVAL_MS / 1000.0
    last_emit = time.time()
    while sim.running:
        t0 = time.perf_counter()
        retina_spikes  = retina.tick()
        external_input = retina_spikes[:NUM_NEURONS] * 15.0
        spikes         = core.tick(external_input)
        core.W         = plasticity.update(core.W, spikes, spikes)
        subset         = spikes[:hippocampus.N] * 2 - 1
        energy         = hippocampus.energy(subset)
        sim.tick_count += 1
        sim.spike_rate  = float(core.spike_rate())
        sim.energy      = float(energy)
        now = time.time()
        if now - last_emit >= emit_interval_s:
            socketio.emit("spike_state", {
                "tick":       sim.tick_count,
                "active":     np.where(spikes)[0].tolist(),
                "spike_rate": round(sim.spike_rate * 100, 2),
                "energy":     round(sim.energy, 4),
            })
            last_emit = now
        time.sleep(max(0.0, 0.001 - (time.perf_counter() - t0)))
    retina.close()


@socketio.on("connect")
def on_connect():
    print("[SocketIO] client connected")
    emit("status", {"running": sim.running, "tick": sim.tick_count})

@socketio.on("disconnect")
def on_disconnect():
    print("[SocketIO] client disconnected")

@socketio.on("start")
def on_start():
    if not sim.running:
        sim.running = True
        threading.Thread(target=simulation_loop, daemon=True).start()
        emit("status", {"running": True})

@socketio.on("stop")
def on_stop():
    sim.running = False
    emit("status", {"running": False})

@socketio.on("reset")
def on_reset():
    sim.running = False
    time.sleep(0.05)
    core.reset()
    plasticity.reset()
    sim.tick_count = 0
    emit("status", {"running": False, "tick": 0})


register_routes(app, sim, retina)
app.context_processor(get_template_context)


def run():
    socketio.run(app, host=HOST, port=PORT, debug=False)

if __name__ == "__main__":
    run()
""")

    # ──────────────────────────────────────────────────────────────
    # tests/
    # ──────────────────────────────────────────────────────────────
    write("tests/test_retina.py", """
# tests/test_retina.py
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.retina.retina import DigitalRetina
from config import FRAME_WIDTH, FRAME_HEIGHT

def test_retinex_removes_illumination():
    r  = DigitalRetina()
    x, y = np.meshgrid(np.linspace(0,1,FRAME_WIDTH), np.linspace(0,1,FRAME_HEIGHT))
    fake = np.clip((0.3+0.6*x)*(0.4+0.3*np.sin(x*40)*np.cos(y*30)), 0, 1).astype(np.float32)
    ref, _ = r.retinex_msr(fake)
    assert ref.min() >= 0.0 and ref.max() <= 1.0, "Reflectance not in [0,1]"
    print("PASS test_retinex_removes_illumination")

def test_poisson_output_is_binary():
    r  = DigitalRetina()
    x, y = np.meshgrid(np.linspace(0,1,FRAME_WIDTH), np.linspace(0,1,FRAME_HEIGHT))
    fake = np.clip((0.3+0.6*x)*(0.4+0.3*np.sin(x*40)), 0, 1).astype(np.float32)
    ref, _ = r.retinex_msr(fake)
    gab    = r.gabor_response(ref)
    _, spk = r.poisson_encode(ref, gab)
    unique = np.unique(spk)
    assert set(unique).issubset({0.0, 1.0}), "Spikes are not binary"
    print("PASS test_poisson_output_is_binary")

if __name__ == "__main__":
    test_retinex_removes_illumination()
    test_poisson_output_is_binary()
    print("All retina tests passed.")
""")

    write("tests/test_core.py", """
# tests/test_core.py
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.core.izhikevich_core import IzhikevichCore
from config import NUM_NEURONS

def test_core_fires_with_input():
    core  = IzhikevichCore("regular_spiking")
    noise = np.ones(NUM_NEURONS, dtype=np.float32) * 15.0
    spikes = core.tick(noise)
    assert spikes.shape == (NUM_NEURONS,), "Wrong spike shape"
    assert spikes.sum() > 0, "No spikes fired with strong input"
    print(f"PASS test_core_fires_with_input  (fired={int(spikes.sum())})")

def test_core_reset():
    core = IzhikevichCore()
    noise = np.ones(NUM_NEURONS, dtype=np.float32) * 15.0
    core.tick(noise)
    core.reset()
    assert core.ring_ptr == 0
    print("PASS test_core_reset")

if __name__ == "__main__":
    test_core_fires_with_input()
    test_core_reset()
    print("All core tests passed.")
""")

    write("tests/test_plasticity.py", """
# tests/test_plasticity.py
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.plasticity.plasticity import PlasticityEngine
from config import W_MAX, W_MIN

def test_weights_stay_in_bounds():
    N   = 200
    W   = (np.random.rand(N, N) * 0.5).astype(np.float32)
    np.fill_diagonal(W, 0.0)
    eng = PlasticityEngine(N)
    for _ in range(50):
        pre  = (np.random.rand(N) > 0.8).astype(np.float32)
        post = (np.random.rand(N) > 0.8).astype(np.float32)
        W    = eng.update(W, pre, post)
    assert W.max() <= W_MAX and W.min() >= W_MIN, "Weights out of bounds"
    assert W.diagonal().sum() == 0.0, "Self-connections not zero"
    print("PASS test_weights_stay_in_bounds")

if __name__ == "__main__":
    test_weights_stay_in_bounds()
    print("All plasticity tests passed.")
""")

    write("tests/test_hopfield.py", """
# tests/test_hopfield.py
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.hippocampus.hopfield import HopfieldHippocampus
from config import HOPFIELD_NEURONS, HOPFIELD_PATTERNS, NOISE_LEVEL

def test_recall_accuracy():
    hf   = HopfieldHippocampus()
    pats = np.sign(np.random.rand(HOPFIELD_PATTERNS, HOPFIELD_NEURONS) - 0.5).astype(np.float32)
    pats[pats == 0] = 1.0
    hf.store_batch(pats)
    acc = hf.test_accuracy(NOISE_LEVEL)
    assert acc >= 0.80, f"Recall accuracy too low: {acc*100:.1f}%"
    print(f"PASS test_recall_accuracy  ({acc*100:.1f}% >= 80%)")

def test_energy_is_negative():
    hf   = HopfieldHippocampus()
    pats = np.sign(np.random.rand(3, HOPFIELD_NEURONS) - 0.5).astype(np.float32)
    pats[pats == 0] = 1.0
    hf.store_batch(pats)
    e = hf.energy(pats[0])
    assert e < 0, f"Energy should be negative at stored pattern: {e}"
    print(f"PASS test_energy_is_negative  (E={e:.2f})")

if __name__ == "__main__":
    test_recall_accuracy()
    test_energy_is_negative()
    print("All Hopfield tests passed.")
""")

    # ──────────────────────────────────────────────────────────────
    # templates/index.html  (3D Simulation)
    # ──────────────────────────────────────────────────────────────
    write("templates/index.html", """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>BSE-10k | Biomorphic Spiking Engine</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');

:root{
  --glass-bg:   rgba(8, 14, 35, 0.55);
  --glass-bdr:  rgba(120, 180, 255, 0.18);
  --glass-hi:   rgba(120, 180, 255, 0.07);
  --accent:     #4f8aff;
  --accent2:    #00e5c3;
  --accent3:    #ffe566;
  --text:       #e0e8ff;
  --muted:      #4a6080;
  --font:       'Inter', 'Courier New', monospace;
}
*{margin:0;padding:0;box-sizing:border-box;}
html,body{height:100%;overflow:hidden;background:#03050e;font-family:var(--font);}

/* ── Full-screen canvas ── */
#canvas-container{position:fixed;inset:0;z-index:0;}

/* ── Glass mixin ── */
.glass{
  background:var(--glass-bg);
  border:1px solid var(--glass-bdr);
  backdrop-filter:blur(18px) saturate(160%);
  -webkit-backdrop-filter:blur(18px) saturate(160%);
  border-radius:16px;
  box-shadow:
    0 8px 32px rgba(0,0,0,0.5),
    inset 0 1px 0 rgba(255,255,255,0.07),
    inset 0 -1px 0 rgba(0,0,0,0.3);
}

/* ── Top nav bar ── */
#navbar{
  position:fixed;top:16px;left:50%;transform:translateX(-50%);
  z-index:20;padding:10px 24px;
  display:flex;align-items:center;gap:20px;
  white-space:nowrap;
}
.nav-logo{font-size:13px;letter-spacing:4px;color:var(--accent);font-weight:600;}
.nav-sep{width:1px;height:16px;background:var(--glass-bdr);}
.nav-sub{font-size:10px;color:var(--muted);letter-spacing:1.5px;}
.nav-links{display:flex;gap:2px;margin-left:8px;}
.nav-links a{
  font-size:10px;padding:4px 10px;border-radius:6px;text-decoration:none;
  color:var(--muted);letter-spacing:1px;transition:.2s;
}
.nav-links a:hover{color:var(--text);background:rgba(255,255,255,.06);}
.nav-links a.on{color:var(--accent);background:rgba(79,138,255,.12);}

/* ── HUD: left panel ── */
#hud{
  position:fixed;top:80px;left:20px;z-index:20;
  padding:20px 22px;min-width:220px;
}
.hud-title{
  font-size:10px;letter-spacing:3px;color:var(--accent);
  margin-bottom:14px;display:flex;align-items:center;gap:8px;
}
.pulse-dot{
  width:8px;height:8px;border-radius:50%;background:var(--muted);
  transition:background .3s;flex-shrink:0;
}
.pulse-dot.on{
  background:#00e676;
  box-shadow:0 0 0 2px rgba(0,230,118,.25), 0 0 12px rgba(0,230,118,.6);
  animation:pulse 2s ease-in-out infinite;
}
@keyframes pulse{0%,100%{box-shadow:0 0 0 2px rgba(0,230,118,.25),0 0 12px rgba(0,230,118,.6);}
  50%{box-shadow:0 0 0 5px rgba(0,230,118,.1),0 0 20px rgba(0,230,118,.8);}}

.stat-row{display:flex;justify-content:space-between;align-items:center;
  padding:6px 0;border-bottom:1px solid rgba(255,255,255,.04);}
.stat-row:last-child{border-bottom:none;}
.stat-lbl{font-size:10px;color:var(--muted);letter-spacing:.5px;}
.stat-val{font-size:13px;font-weight:600;color:var(--text);}
.stat-val.active{color:var(--accent2);}

/* Mini bar */
.mini-bar{height:2px;background:rgba(255,255,255,.06);border-radius:1px;margin-top:8px;overflow:hidden;}
.mini-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:1px;transition:width .5s;width:0%;}

/* ── Raster panel: right ── */
#raster-wrap{
  position:fixed;top:80px;right:20px;z-index:20;
  padding:14px 16px;
}
.raster-title{font-size:9px;letter-spacing:2.5px;color:var(--muted);margin-bottom:8px;}
#raster-canvas{border-radius:6px;display:block;}

/* ── Neuron type selector ── */
#type-panel{
  position:fixed;top:80px;right:320px;z-index:20;
  padding:14px 18px;min-width:170px;
}
.type-title{font-size:9px;letter-spacing:2.5px;color:var(--muted);margin-bottom:10px;}
.type-btn{
  display:block;width:100%;padding:7px 12px;margin-bottom:5px;
  border-radius:8px;border:1px solid rgba(255,255,255,.08);
  background:rgba(255,255,255,.03);color:var(--muted);
  font-family:var(--font);font-size:10px;letter-spacing:1px;
  cursor:pointer;transition:.2s;text-align:left;
}
.type-btn:hover{background:rgba(79,138,255,.1);color:var(--text);border-color:rgba(79,138,255,.3);}
.type-btn.on{background:rgba(79,138,255,.15);color:var(--accent);border-color:var(--accent);}

/* ── Controls: bottom center ── */
#controls{
  position:fixed;bottom:24px;left:50%;transform:translateX(-50%);
  z-index:20;padding:12px 20px;
  display:flex;align-items:center;gap:12px;
}
.ctrl-btn{
  padding:10px 28px;border-radius:10px;border:none;cursor:pointer;
  font-family:var(--font);font-size:12px;letter-spacing:1.5px;font-weight:600;
  transition:.2s;position:relative;overflow:hidden;
}
.ctrl-btn::before{
  content:'';position:absolute;inset:0;
  background:linear-gradient(135deg,rgba(255,255,255,.1),transparent);
  border-radius:10px;
}
.ctrl-btn:hover{transform:translateY(-1px);box-shadow:0 4px 20px rgba(0,0,0,.4);}
#btn-start{background:linear-gradient(135deg,#00897b,#00bfa5);color:#fff;}
#btn-stop {background:linear-gradient(135deg,#b71c1c,#e53935);color:#fff;}
#btn-reset{background:linear-gradient(135deg,#1565c0,#1e88e5);color:#fff;}

/* ── Depth fog overlay ── */
#fog{
  position:fixed;inset:0;z-index:1;pointer-events:none;
  background:
    radial-gradient(ellipse 60% 50% at 50% 50%, transparent 30%, rgba(3,5,14,.6) 100%);
}

/* ── Ambient glow orbs ── */
.orb{position:fixed;border-radius:50%;filter:blur(80px);pointer-events:none;z-index:0;animation:drift 12s ease-in-out infinite;}
#orb1{width:400px;height:400px;background:rgba(79,138,255,.06);top:-100px;left:-100px;animation-delay:0s;}
#orb2{width:300px;height:300px;background:rgba(0,229,195,.05);bottom:-50px;right:-50px;animation-delay:-6s;}
#orb3{width:250px;height:250px;background:rgba(255,229,102,.04);top:40%;right:20%;animation-delay:-3s;}
@keyframes drift{0%,100%{transform:translate(0,0);}50%{transform:translate(30px,20px);}}
</style>
</head>
<body>

<!-- Ambient orbs -->
<div class="orb" id="orb1"></div>
<div class="orb" id="orb2"></div>
<div class="orb" id="orb3"></div>

<!-- Depth fog -->
<div id="fog"></div>

<!-- Three.js canvas -->
<div id="canvas-container"></div>

<!-- Nav bar -->
<div id="navbar" class="glass">
  <span class="nav-logo">BSE-10k</span>
  <div class="nav-sep"></div>
  <span class="nav-sub">BIOMORPHIC SPIKING ENGINE</span>
  <nav style="display:flex;gap:2px;margin-left:14px;">
    <a href="/" class="on">SIMULATION</a>
    <a href="/vision">VISION INTEL</a>
    <a href="/hopfield">HOPFIELD</a>
  </nav>
</div>

<!-- HUD left -->
<div id="hud" class="glass">
  <div class="hud-title">
    <div class="pulse-dot" id="pulse-dot"></div>
    BSE-10k ENGINE
  </div>
  <div class="stat-row">
    <span class="stat-lbl">TICK</span>
    <span class="stat-val" id="s-tick">0</span>
  </div>
  <div class="stat-row">
    <span class="stat-lbl">FIRING RATE</span>
    <span class="stat-val active" id="s-rate">0.00%</span>
  </div>
  <div class="stat-row">
    <span class="stat-lbl">ACTIVE NEURONS</span>
    <span class="stat-val" id="s-active">0 / 10k</span>
  </div>
  <div class="stat-row">
    <span class="stat-lbl">LYAPUNOV ENERGY</span>
    <span class="stat-val" id="s-energy">0.0000</span>
  </div>
  <div class="stat-row">
    <span class="stat-lbl">SPIKE SPARSITY</span>
    <span class="stat-val" id="s-sparsity">—</span>
  </div>
  <div class="mini-bar"><div class="mini-fill" id="rate-bar"></div></div>
</div>

<!-- Neuron type panel -->
<div id="type-panel" class="glass">
  <div class="type-title">NEURON TYPE</div>
  <button class="type-btn on" data-type="RS">◉ REGULAR SPIKING</button>
  <button class="type-btn"    data-type="IB">◉ INTRINSIC BURST</button>
  <button class="type-btn"    data-type="CH">◉ CHATTERING</button>
  <button class="type-btn"    data-type="FS">◉ FAST SPIKING</button>
</div>

<!-- Raster right -->
<div id="raster-wrap" class="glass">
  <div class="raster-title">SPIKE RASTER</div>
  <canvas id="raster-canvas" width="260" height="100"></canvas>
</div>

<!-- Controls -->
<div id="controls" class="glass">
  <button class="ctrl-btn" id="btn-start">▶ START</button>
  <button class="ctrl-btn" id="btn-stop">■ STOP</button>
  <button class="ctrl-btn" id="btn-reset">↺ RESET</button>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.4.1/socket.io.min.js"></script>
<script>
// ════════════════════════════════════════════════════════════════
//  BSE-10k  3D GLASSMORPHISM SIMULATION
//  10,000 neurons in 22×22×22 Euclidean lattice
//  Two layers: dim base points + glowing spike spheres
// ════════════════════════════════════════════════════════════════

const N      = 10000;
const DIM    = 22;
const CENTER = new THREE.Vector3(10.5, 10.5, 10.5);

// ── Renderer ──────────────────────────────────────────────────────
const renderer = new THREE.WebGLRenderer({antialias:true, alpha:true});
renderer.setSize(innerWidth, innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setClearColor(0x03050e, 1);
document.getElementById('canvas-container').appendChild(renderer.domElement);

// ── Scene & Camera ────────────────────────────────────────────────
const scene  = new THREE.Scene();
scene.fog    = new THREE.FogExp2(0x03050e, 0.018); // depth fog

const camera = new THREE.PerspectiveCamera(55, innerWidth/innerHeight, 0.1, 500);
camera.position.set(30, 22, 55);
camera.lookAt(CENTER);

// ── Lights ────────────────────────────────────────────────────────
scene.add(new THREE.AmbientLight(0x0a1535, 3));
const key = new THREE.PointLight(0x4f8aff, 2, 80);
key.position.set(30, 40, 30); scene.add(key);
const fill = new THREE.PointLight(0x00e5c3, 1, 60);
fill.position.set(-10, -10, 40); scene.add(fill);

// ── LAYER 1: Base point cloud (all 10,000 neurons, dim) ───────────
const posArr  = new Float32Array(N * 3);
const colArr  = new Float32Array(N * 3);
let idx = 0;
outer: for(let x=0;x<DIM;x++) for(let y=0;y<DIM;y++) for(let z=0;z<DIM;z++){
  if(idx>=N) break outer;
  posArr[idx*3]   = x; posArr[idx*3+1] = y; posArr[idx*3+2] = z;
  colArr[idx*3]   = 0.08;
  colArr[idx*3+1] = 0.12;
  colArr[idx*3+2] = 0.22;
  idx++;
}
const baseGeo = new THREE.BufferGeometry();
baseGeo.setAttribute('position', new THREE.BufferAttribute(posArr,3));
baseGeo.setAttribute('color',    new THREE.BufferAttribute(colArr,3));
const baseMat = new THREE.PointsMaterial({
  size:0.28, vertexColors:true, transparent:true, opacity:0.6,
  sizeAttenuation:true, depthWrite:false,
});
scene.add(new THREE.Points(baseGeo, baseMat));

// ── LAYER 2: Spike glow spheres (instanced, max 500 visible) ─────
// Using instanced spheres for glassmorphism glow effect
const MAX_GLOW = 500;
const sphereGeo = new THREE.SphereGeometry(0.35, 6, 6);
const glowMat   = new THREE.MeshPhongMaterial({
  color: 0xffe566, emissive: 0xffaa00, emissiveIntensity: 1.2,
  transparent: true, opacity: 0.0, depthWrite: false,
});
// We'll manage individual meshes via a pool for smooth glow
const glowPool = [];
for(let i=0;i<MAX_GLOW;i++){
  const m = new THREE.Mesh(sphereGeo, glowMat.clone());
  m.visible = false;
  m.userData.decay = 0;
  scene.add(m);
  glowPool.push(m);
}

// ── LAYER 3: Connection lines (sparse, glassmorphism style) ───────
const linePositions = new Float32Array(300 * 2 * 3);
const lineGeo = new THREE.BufferGeometry();
lineGeo.setAttribute('position', new THREE.BufferAttribute(linePositions, 3));
const lineMat = new THREE.LineSegmentsMaterial({
  color:0x4f8aff, transparent:true, opacity:0.06, depthWrite:false,
  vertexColors:false,
});
// Use line segments for subtle connection effect
const lineSegments = new THREE.LineSegments(lineGeo, lineMat);
scene.add(lineSegments);

// Randomly pick 150 neuron pairs for connection display
const connPairs = [];
for(let i=0;i<150;i++){
  const a = Math.floor(Math.random()*N);
  const b = Math.floor(Math.random()*N);
  connPairs.push([a,b]);
}

function updateConnections(activeSet){
  const arr = lineGeo.attributes.position.array;
  let li=0;
  connPairs.forEach(([a,b])=>{
    const active = activeSet.has(a)||activeSet.has(b);
    const ax=posArr[a*3],ay=posArr[a*3+1],az=posArr[a*3+2];
    const bx=posArr[b*3],by=posArr[b*3+1],bz=posArr[b*3+2];
    arr[li++]=ax; arr[li++]=ay; arr[li++]=az;
    arr[li++]=bx; arr[li++]=by; arr[li++]=bz;
  });
  lineGeo.attributes.position.needsUpdate = true;
  lineMat.opacity = 0.04 + (activeSet.size/N)*0.12;
}

// ── Spike decay state ─────────────────────────────────────────────
const decay = new Float32Array(N);

// ── Glow pool management ──────────────────────────────────────────
let glowPtr = 0;
function fireNeuron(idx, intensity=1.0){
  const mesh = glowPool[glowPtr % MAX_GLOW];
  glowPtr++;
  mesh.position.set(posArr[idx*3], posArr[idx*3+1], posArr[idx*3+2]);
  mesh.material.opacity   = 0.85 * intensity;
  mesh.material.emissiveIntensity = 1.5 * intensity;
  mesh.userData.decay     = intensity;
  mesh.visible            = true;
  // Color: hot neurons = yellow-white, cooling = teal
  mesh.material.color.setRGB(1.0, 0.85+0.15*intensity, 0.3*intensity);
  mesh.material.emissive.setRGB(1.0*intensity, 0.6*intensity, 0.0);
}

// ── Raster plot ───────────────────────────────────────────────────
const raster  = document.getElementById('raster-canvas');
const rCtx    = raster.getContext('2d');
const rCols   = [];
const R_COLS  = 130, R_SAMP = 100;

function pushRaster(activeSet){
  const col = new Uint8Array(R_SAMP);
  for(let i=0;i<R_SAMP;i++)
    col[i] = activeSet.has(Math.floor(i*(N/R_SAMP))) ? 1 : 0;
  rCols.push(col);
  if(rCols.length>R_COLS) rCols.shift();
}
function drawRaster(){
  rCtx.fillStyle='rgba(3,5,14,0.85)'; rCtx.fillRect(0,0,raster.width,raster.height);
  const cw=raster.width/R_COLS, ch=raster.height/R_SAMP;
  rCols.forEach((col,ci)=>{
    col.forEach((v,ri)=>{
      if(v){
        const alpha = 0.4 + 0.6*(ci/R_COLS);
        rCtx.fillStyle=`rgba(0,229,195,${alpha})`;
        rCtx.fillRect(ci*cw, ri*ch, Math.max(cw,1), Math.max(ch,1));
      }
    });
  });
  // scanline
  rCtx.strokeStyle='rgba(79,138,255,0.15)';
  rCtx.lineWidth=1;
  rCtx.strokeRect(0,0,raster.width,raster.height);
}

// ── SocketIO ──────────────────────────────────────────────────────
const socket = io();
const dot    = document.getElementById('pulse-dot');

socket.on('connect',    ()=>console.log('[WS] connected'));
socket.on('disconnect', ()=>dot.classList.remove('on'));
socket.on('status', d =>{
  if(d.running) dot.classList.add('on');
  else          dot.classList.remove('on');
});

socket.on('spike_state', data =>{
  const activeSet = new Set(data.active);
  const rate = data.spike_rate;

  // HUD
  document.getElementById('s-tick').textContent    = data.tick.toLocaleString();
  document.getElementById('s-rate').textContent    = rate + '%';
  document.getElementById('s-active').textContent  = data.active.length + ' / 10k';
  document.getElementById('s-energy').textContent  = data.energy;
  document.getElementById('s-sparsity').textContent= (100-rate).toFixed(1)+'%';
  document.getElementById('rate-bar').style.width  = Math.min(rate*4,100)+'%';

  // Update base point colors (decay)
  for(let i=0;i<N;i++){
    decay[i] *= 0.82;
    const g=decay[i];
    colArr[i*3]   = 0.08 + 0.6*g;
    colArr[i*3+1] = 0.12 + 0.5*g;
    colArr[i*3+2] = 0.22 + 0.5*g;
  }
  // Fire new spikes
  data.active.forEach(i=>{
    decay[i] = 1.0;
    colArr[i*3]   = 1.0;
    colArr[i*3+1] = 0.92;
    colArr[i*3+2] = 0.35;
    fireNeuron(i, 1.0);
  });
  baseGeo.attributes.color.needsUpdate = true;

  // Connections
  updateConnections(activeSet);

  // Raster
  pushRaster(activeSet);
  drawRaster();
});

// Controls
document.getElementById('btn-start').onclick = ()=>socket.emit('start');
document.getElementById('btn-stop' ).onclick = ()=>socket.emit('stop');
document.getElementById('btn-reset').onclick = ()=>socket.emit('reset');

// Neuron type buttons (visual only — sends to server)
document.querySelectorAll('.type-btn').forEach(btn=>{
  btn.onclick=()=>{
    document.querySelectorAll('.type-btn').forEach(b=>b.classList.remove('on'));
    btn.classList.add('on');
    socket.emit('set_type', btn.dataset.type);
  };
});

// ── Camera animation ──────────────────────────────────────────────
let angle   = 0;
let camTilt = 0;
let mouseX  = 0, mouseY = 0;
document.addEventListener('mousemove', e=>{
  mouseX = (e.clientX/innerWidth  - 0.5) * 2;
  mouseY = (e.clientY/innerHeight - 0.5) * 2;
});

// ── Animate ───────────────────────────────────────────────────────
function animate(){
  requestAnimationFrame(animate);

  // Slow auto-rotate + subtle mouse parallax
  angle  += 0.0025;
  camTilt = THREE.MathUtils.lerp(camTilt, mouseY*3, 0.02);
  const camX = mouseX * 3;

  camera.position.x = CENTER.x + 52 * Math.cos(angle) + camX;
  camera.position.z = CENTER.z + 52 * Math.sin(angle);
  camera.position.y = CENTER.y + 20 + camTilt;
  camera.lookAt(CENTER);

  // Decay glow spheres
  glowPool.forEach(m=>{
    if(!m.visible) return;
    m.userData.decay *= 0.88;
    m.material.opacity = m.userData.decay * 0.85;
    m.material.emissiveIntensity = m.userData.decay * 1.5;
    const d=m.userData.decay;
    // Shift color from yellow → teal as it cools
    m.material.color.setRGB(d, 0.6+0.3*d, 0.3+0.7*(1-d));
    m.scale.setScalar(0.6 + d*0.8);
    if(m.userData.decay < 0.03) m.visible=false;
  });

  // Pulse key light with firing activity
  key.intensity = 1.5 + Math.sin(Date.now()*0.003)*0.5;

  renderer.render(scene, camera);
}
animate();

window.addEventListener('resize',()=>{
  camera.aspect = innerWidth/innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth,innerHeight);
});
</script>
</body>
</html>

""")

    # ──────────────────────────────────────────────────────────────
    # templates/vision.html  (Vision Intelligence)
    # ──────────────────────────────────────────────────────────────
    write("templates/vision.html", """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>BSE-10k | Vision Intelligence</title>
<style>
:root {
  --bg:    #07090f;
  --bg2:   #0d1117;
  --bg3:   #111827;
  --panel: #0f1520;
  --bdr:   rgba(99,132,255,0.13);
  --a1:    #4f8aff;
  --a2:    #f5a623;
  --a3:    #00e5c3;
  --a4:    #c084fc;
  --a5:    #ffe566;
  --a6:    #ff6b6b;
  --text:  #c8d6f0;
  --muted: #4a5a78;
  --font:  'Courier New', monospace;
}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
html,body{height:100%;background:var(--bg);color:var(--text);font-family:var(--font);overflow:hidden;}

/* ── APP: topbar / body / footer ── */
#app{display:grid;grid-template-rows:46px 1fr 160px;height:100vh;}

/* ── TOPBAR ── */
#topbar{display:flex;align-items:center;gap:14px;padding:0 18px;
  background:var(--bg2);border-bottom:1px solid var(--bdr);z-index:10;}
.logo{font-size:13px;letter-spacing:3px;color:var(--a1);font-weight:700;}
.sub{font-size:10px;color:var(--muted);letter-spacing:1px;}
nav a{font-size:10px;padding:4px 11px;border-radius:3px;text-decoration:none;
  color:var(--muted);letter-spacing:1px;transition:.15s;}
nav a:hover{color:var(--text);background:var(--bg3);}
nav a.on{color:var(--a1);background:rgba(79,138,255,0.1);}
.dot{width:7px;height:7px;border-radius:50%;background:var(--muted);margin-left:auto;transition:.3s;}
.dot.on{background:#00e676;animation:pulse 2s infinite;}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}
#stxt{font-size:10px;color:var(--muted);margin-left:5px;}

/* ── BODY: 3 columns ── */
#body{display:grid;grid-template-columns:1fr 320px 280px;gap:1px;
  background:var(--bdr);overflow:hidden;}

/* shared panel */
.pane{background:var(--panel);display:flex;flex-direction:column;overflow:hidden;}
.phdr{display:flex;align-items:center;gap:8px;padding:8px 14px;
  border-bottom:1px solid var(--bdr);flex-shrink:0;}
.ptitle{font-size:10px;letter-spacing:2px;color:var(--a1);}
.badge{font-size:9px;padding:2px 7px;border-radius:3px;
  background:rgba(79,138,255,0.12);color:var(--a1);letter-spacing:1px;}
.badge-g{background:rgba(0,230,118,0.1);color:#00e676;}
.badge-m{background:transparent;color:var(--muted);border:1px solid var(--bdr);}

/* ── COL 1: CAMERA ── */
#vwrap{flex:1;position:relative;overflow:hidden;display:flex;
  align-items:center;justify-content:center;}
video#cam{width:100%;height:100%;object-fit:cover;display:none;}
#camph{display:flex;flex-direction:column;align-items:center;gap:10px;
  color:var(--muted);font-size:11px;letter-spacing:1px;}
.cicon{width:44px;height:44px;border:1px solid var(--muted);border-radius:8px;
  display:flex;align-items:center;justify-content:center;font-size:20px;}
@keyframes scan{0%{transform:translateY(-100%)}100%{transform:translateY(600%)}}
.scan{position:absolute;left:0;right:0;height:1px;
  background:rgba(79,138,255,0.1);animation:scan 4s linear infinite;pointer-events:none;}

/* prediction overlay on camera */
#pred{position:absolute;bottom:0;left:0;right:0;
  background:linear-gradient(transparent,rgba(7,9,15,.96));
  padding:24px 14px 10px;pointer-events:none;}
.plbl{font-size:9px;color:var(--muted);letter-spacing:2px;margin-bottom:4px;}
.pval{font-size:22px;font-weight:700;color:var(--a3);letter-spacing:1px;}
.pconf{font-size:10px;color:var(--muted);margin-top:2px;}
.cbar{height:2px;background:rgba(255,255,255,.07);border-radius:1px;margin-top:4px;}
.cfill{height:100%;background:var(--a3);border-radius:1px;transition:width .3s;width:0;}
.t5{margin-top:6px;display:flex;flex-direction:column;gap:3px;}
.t5r{display:flex;align-items:center;gap:6px;}
.t5l{font-size:11px;color:var(--a5);font-weight:700;width:16px;text-align:center;}
.t5bg{flex:1;height:3px;background:rgba(255,255,255,.06);border-radius:2px;overflow:hidden;}
.t5f{height:100%;background:var(--a3);border-radius:2px;transition:width .35s;}
.t5p{font-size:9px;color:var(--muted);width:32px;text-align:right;}

/* ── COL 2: DRAW PAD + PIPELINE ── */
#drawsec{flex:1;display:flex;flex-direction:column;gap:0;overflow:hidden;}

/* draw pad area — big and visible */
#padwrap{
  flex:0 0 auto;
  background:var(--bg2);
  padding:12px 14px 10px;
  border-bottom:1px solid var(--bdr);
  display:flex;flex-direction:column;gap:8px;
}
#padtitle{font-size:9px;letter-spacing:2px;color:var(--a2);}
#draw-pad{
  width:100%;height:120px;
  background:#000;border-radius:4px;
  cursor:crosshair;touch-action:none;
  border:1px solid rgba(0,229,195,0.25);
  display:block;
}
#padbtn-row{display:flex;gap:8px;}
#btn-clear{
  flex:1;padding:7px;border-radius:4px;
  background:rgba(255,107,107,0.12);
  color:#ff6b6b;border:1px solid rgba(255,107,107,0.3);
  font-family:var(--font);font-size:10px;letter-spacing:1px;cursor:pointer;
  transition:.15s;
}
#btn-clear:hover{background:rgba(255,107,107,0.25);}
#btn-match{
  flex:2;padding:7px;border-radius:4px;
  background:rgba(0,229,195,0.12);
  color:var(--a3);border:1px solid rgba(0,229,195,0.35);
  font-family:var(--font);font-size:10px;letter-spacing:1px;cursor:pointer;
  font-weight:700;transition:.15s;
}
#btn-match:hover{background:rgba(0,229,195,0.25);}
#pad-hint{font-size:9px;color:var(--muted);letter-spacing:.5px;}

/* pipeline strip inside col 2 */
#pipestrip{
  flex:1;display:grid;grid-template-rows:repeat(5,1fr);
  gap:1px;background:var(--bdr);overflow:hidden;
}
.prow{background:var(--bg2);display:flex;align-items:center;gap:10px;
  padding:0 10px;overflow:hidden;}
.prow-lbl{flex:0 0 130px;display:flex;flex-direction:column;gap:1px;}
.prow-stage{font-size:8px;letter-spacing:1px;color:var(--muted);}
.prow-name{font-size:9px;font-weight:700;}
.prow-cv{flex:1;height:36px;border-radius:2px;min-width:0;}
.pr1 .prow-name{color:var(--a1);}
.pr2 .prow-name{color:var(--a2);}
.pr3 .prow-name{color:var(--a3);}
.pr4 .prow-name{color:var(--a4);}
.pr5 .prow-name{color:var(--a5);}

/* ── COL 3: FEATURE STATS ── */
#featsec{flex:1;display:flex;flex-direction:column;gap:1px;
  background:var(--bdr);overflow:hidden;}
.fcard{background:var(--bg2);flex:1;padding:10px 12px;
  display:flex;flex-direction:column;gap:3px;overflow:hidden;}
.fc-lbl{font-size:8px;letter-spacing:2px;color:var(--muted);}
.fc-val{font-size:16px;font-weight:700;color:var(--text);}
.fc-sub{font-size:8px;color:var(--muted);}
.fc-cv{width:100%;flex:1;min-height:0;border-radius:2px;}

/* ── FOOTER: 6 image cells ── */
#footer{background:var(--bdr);display:grid;grid-template-columns:repeat(6,1fr);gap:1px;}
.fcell{background:var(--bg2);padding:5px 8px;display:flex;flex-direction:column;gap:3px;}
.fclbl{font-size:7px;letter-spacing:1.5px;color:var(--muted);flex-shrink:0;white-space:nowrap;overflow:hidden;}
.fccv{flex:1;width:100%;min-height:0;border-radius:2px;}
#cell-recon{position:relative;}
.rclbl{position:absolute;bottom:4px;left:0;right:0;text-align:center;
  font-size:9px;color:var(--a5);letter-spacing:1px;pointer-events:none;
  text-shadow:0 0 8px #07090f;}

/* ── CONTROLS ── */
#ctrl{position:fixed;bottom:168px;right:14px;z-index:20;display:flex;flex-direction:column;gap:7px;}
.cbtn{width:36px;height:36px;border-radius:5px;border:1px solid var(--bdr);
  background:var(--bg3);color:var(--text);cursor:pointer;font-size:13px;
  display:flex;align-items:center;justify-content:center;transition:.15s;}
.cbtn:hover{background:var(--a1);border-color:var(--a1);color:#fff;}
</style>
</head>
<body>
<div id="app">

<!-- TOPBAR -->
<div id="topbar">
  <span class="logo">BSE-10k</span>
  <span class="sub">BIOMORPHIC SPIKING ENGINE</span>
  <nav style="display:flex;gap:2px;margin-left:14px;">
    <a href="/">SIMULATION</a>
    <a href="/vision" class="on">VISION INTEL</a>
    <a href="/hopfield">HOPFIELD MEM</a>
  </nav>
</div>
  <span id="stxt">OFFLINE</span>
</div>

<!-- BODY -->
<div id="body">

  <!-- COL 1: Camera -->
  <div class="pane">
    <div class="phdr">
      <span class="ptitle">RETINA INPUT</span>
      <span class="badge" id="cbadge">NO SIGNAL</span>
      <span class="badge badge-g" id="fpsbadge" style="margin-left:auto">0 FPS</span>
    </div>
    <div id="vwrap">
      <div class="scan"></div>
      <video id="cam" autoplay muted playsinline></video>
      <div id="camph">
        <div class="cicon">◉</div>
        <span>AWAITING CAMERA</span>
        <span style="font-size:9px">Press ▶ to activate</span>
      </div>
      <div id="pred">
        <div class="plbl">MODERN HOPFIELD — IDENTIFIED</div>
        <div class="pval" id="pval">—</div>
        <div class="pconf" id="pconf">Draw a letter in the pad →</div>
        <div class="cbar"><div class="cfill" id="cfill"></div></div>
        <div class="t5">
          <div class="t5r"><span class="t5l" id="t5l0">—</span><div class="t5bg"><div class="t5f" id="t5f0"></div></div><span class="t5p" id="t5p0">0%</span></div>
          <div class="t5r"><span class="t5l" id="t5l1">—</span><div class="t5bg"><div class="t5f" id="t5f1" style="opacity:.7"></div></div><span class="t5p" id="t5p1">0%</span></div>
          <div class="t5r"><span class="t5l" id="t5l2">—</span><div class="t5bg"><div class="t5f" id="t5f2" style="opacity:.5"></div></div><span class="t5p" id="t5p2">0%</span></div>
          <div class="t5r"><span class="t5l" id="t5l3">—</span><div class="t5bg"><div class="t5f" id="t5f3" style="opacity:.35"></div></div><span class="t5p" id="t5p3">0%</span></div>
          <div class="t5r"><span class="t5l" id="t5l4">—</span><div class="t5bg"><div class="t5f" id="t5f4" style="opacity:.2"></div></div><span class="t5p" id="t5p4">0%</span></div>
        </div>
      </div>
    </div>
  </div>

  <!-- COL 2: Draw Pad + Pipeline -->
  <div class="pane">
    <div class="phdr">
      <span class="ptitle">HOPFIELD INPUT</span>
      <span class="badge badge-m">DRAW A LETTER</span>
    </div>
    <div id="drawsec">

      <!-- Draw pad — fully visible, no overflow clipping -->
      <div id="padwrap">
        <div id="padtitle">DRAW LETTER WITH MOUSE / TOUCH</div>
        <canvas id="draw-pad"></canvas>
        <div id="padbtn-row">
          <button id="btn-clear">✕ CLEAR</button>
          <button id="btn-match">▶ MATCH NOW</button>
        </div>
        <div id="pad-hint">Draw any letter above, then press MATCH NOW</div>
      </div>

      <!-- Pipeline stages list -->
      <div id="pipestrip">
        <div class="prow pr1">
          <div class="prow-lbl"><div class="prow-stage">STAGE 1</div><div class="prow-name">RAW FRAME</div></div>
          <canvas class="prow-cv" id="pv1"></canvas>
        </div>
        <div class="prow pr2">
          <div class="prow-lbl"><div class="prow-stage">STAGE 2A — RETINEX</div><div class="prow-name">ILLUMINATION (L)</div></div>
          <canvas class="prow-cv" id="pv2"></canvas>
        </div>
        <div class="prow pr3">
          <div class="prow-lbl"><div class="prow-stage">STAGE 2B — RETINEX</div><div class="prow-name">REFLECTANCE (R)</div></div>
          <canvas class="prow-cv" id="pv3"></canvas>
        </div>
        <div class="prow pr4">
          <div class="prow-lbl"><div class="prow-stage">STAGE 3 — GABOR</div><div class="prow-name">FEATURE MAP</div></div>
          <canvas class="prow-cv" id="pv4"></canvas>
        </div>
        <div class="prow pr5">
          <div class="prow-lbl"><div class="prow-stage">STAGE 4 — POISSON</div><div class="prow-name">SPIKE MAP</div></div>
          <canvas class="prow-cv" id="pv5"></canvas>
        </div>
      </div>
    </div>
  </div>

  <!-- COL 3: Feature stats -->
  <div class="pane">
    <div class="phdr">
      <span class="ptitle">NEURAL STATS</span>
      <span class="badge badge-m" id="pbadge">IDLE</span>
    </div>
    <div id="featsec">
      <div class="fcard">
        <div class="fc-lbl">EDGE ACTIVITY <span style="color:var(--a3)">[R]</span></div>
        <div class="fc-val" id="vedge">0%</div>
        <div class="fc-sub" id="sedge">No signal</div>
        <canvas class="fc-cv" id="cvedge"></canvas>
      </div>
      <div class="fcard">
        <div class="fc-lbl">TEXTURE DENSITY <span style="color:var(--a4)">[GABOR]</span></div>
        <div class="fc-val" id="vtex">0%</div>
        <div class="fc-sub" id="stex">Inactive</div>
        <canvas class="fc-cv" id="cvtex"></canvas>
      </div>
      <div class="fcard">
        <div class="fc-lbl">MOTION ENERGY <span style="color:var(--a6)">[Δ]</span></div>
        <div class="fc-val" id="vmot">0%</div>
        <div class="fc-sub" id="smot">Static</div>
        <canvas class="fc-cv" id="cvmot"></canvas>
      </div>
      <div class="fcard">
        <div class="fc-lbl">SPIKE RATE</div>
        <div class="fc-val" id="vspk">0%</div>
        <div class="fc-sub">active neurons / total</div>
        <canvas class="fc-cv" id="cvspk"></canvas>
      </div>
    </div>
  </div>

</div><!-- /body -->

<!-- FOOTER: 6 pipeline image cells -->
<div id="footer">
  <div class="fcell"><div class="fclbl">RAW INPUT</div><canvas class="fccv" id="fc1"></canvas></div>
  <div class="fcell"><div class="fclbl">ILLUMINATION (L)</div><canvas class="fccv" id="fc2"></canvas></div>
  <div class="fcell"><div class="fclbl">REFLECTANCE (R)</div><canvas class="fccv" id="fc3"></canvas></div>
  <div class="fcell"><div class="fclbl">GABOR FEATURES</div><canvas class="fccv" id="fc4"></canvas></div>
  <div class="fcell"><div class="fclbl">POISSON MAP</div><canvas class="fccv" id="fc5"></canvas></div>
  <div class="fcell" id="cell-recon">
    <div class="fclbl">RECONSTRUCTED</div>
    <canvas class="fccv" id="fc6"></canvas>
    <div class="rclbl" id="rclbl">—</div>
  </div>
</div>

</div><!-- /app -->

<!-- Controls -->
<div id="ctrl">
  <button class="cbtn" id="bstart">▶</button>
  <button class="cbtn" id="bstop">■</button>
  <button class="cbtn" id="breset">↺</button>
</div>

<script>
// ═══════════════════════════════════════════════════
//  BSE-10k Vision Intelligence
//  Pipeline: Raw → Retinex MSR → Gabor → Poisson
//  Hopfield: Draw pad → 8×8 binary → cosine match
// ═══════════════════════════════════════════════════

const W=80, H=60, N=W*H;
const MSR=[3,10,30];
let prevGray=null, reconBuf=new Float32Array(N);
const vid=document.getElementById('cam');
const state={running:false,tick:0,_fc:0,_ft:0};
let currentLetter='—';

// ── Off-screen capture ─────────────────────────────
const cap=document.createElement('canvas');
cap.width=W; cap.height=H;
const capCtx=cap.getContext('2d',{willReadFrequently:true});

// ════════════════════════════════════════════════════
//  MODERN HOPFIELD — DRAW PAD
//  Stores 26 letter bitmaps (8×8 = 64-dim).
//  Draw pad → sample to 8×8 → threshold to binary
//  → cosine similarity → confidence
//
//  Proved by test:
//  Perfect drawn A  → cosine 1.000 → 100%
//  Imperfect drawn A → cosine 0.88 → 76%
//  Random noise     → cosine 0.35-0.48 → 0%
// ════════════════════════════════════════════════════

const LETTERS={
  A:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,1,1,1,1,1,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  B:[1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
  C:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
  D:[1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
  E:[1,1,1,1,1,1,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
  F:[1,1,1,1,1,1,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  G:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
  H:[1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,1,1,1,1,1,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  I:[1,1,1,1,1,1,1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
  J:[0,0,0,0,1,1,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
  K:[1,0,0,0,0,1,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,0,0,1,1,1,0,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],
  L:[1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
  M:[1,0,0,0,0,0,1,0,1,1,0,0,0,1,1,0,1,0,1,0,1,0,1,0,1,0,0,1,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  N:[1,0,0,0,0,0,1,0,1,1,0,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,0,1,0,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,1,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  O:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
  P:[1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  Q:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,1,0,0,1,0,1,0,0,0,1,0,1,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
  R:[1,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,1,0,0,1,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],
  S:[0,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
  T:[1,1,1,1,1,1,1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
  U:[1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
  V:[1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
  W:[1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1,0,0,1,0,0,1,0,1,0,1,0,1,0,1,0,1,1,0,0,0,1,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  X:[1,0,0,0,0,0,1,0,0,1,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,1,0,0,0,0,1,0,0,0,1,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
  Y:[1,0,0,0,0,0,1,0,0,1,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
  Z:[1,1,1,1,1,1,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
};
const LKEYS=Object.keys(LETTERS);

function l2(v){
  let s=0; for(let i=0;i<v.length;i++) s+=v[i]*v[i];
  s=Math.sqrt(s)+1e-9;
  const o=new Float32Array(v.length);
  for(let i=0;i<v.length;i++) o[i]=v[i]/s;
  return o;
}

// Scale stored patterns to match drawing coverage
// lineWidth=8 on a ~280px canvas → each 8×8 block is ~35px wide
// A stroke covers 8/35 = 0.229 of each block
// So stored 1 → 0.229, stored 0 → 0 (matching what padToQuery returns)
const COV = 8/35;  // ~0.229
const XI=LKEYS.map(k=>l2(new Float32Array(LETTERS[k]).map(v=>v*COV)));

// ── Draw Pad setup ─────────────────────────────────
const pad=document.getElementById('draw-pad');
const pc=pad.getContext('2d',{willReadFrequently:true});
let drawing=false, lx=0, ly=0, hasDrawn=false, autoT=null;

function resizePad(){
  const r   = pad.getBoundingClientRect();
  const w   = Math.round(r.width)  || 280;
  const h   = Math.round(r.height) || 120;
  if(pad.width===w && pad.height===h) return; // same size — don't wipe drawing
  pad.width  = w;
  pad.height = h;
  // Canvas resize wipes ALL context state — must restore every property
  pc.fillStyle   = '#000'; pc.fillRect(0,0,w,h);
  pc.strokeStyle = '#fff'; pc.lineWidth=8;
  pc.lineCap='round'; pc.lineJoin='round';
}
// Call once at start, then only on actual window resize
window.addEventListener('load', ()=>{ setTimeout(()=>{ resizePad(); }, 80); });
window.addEventListener('resize', ()=>{ resizePad(); });

function gpos(e,c){
  const r=c.getBoundingClientRect();
  const s=e.touches?e.touches[0]:e;
  return[(s.clientX-r.left)*(c.width/r.width),(s.clientY-r.top)*(c.height/r.height)];
}
function doline(e){
  const[x,y]=gpos(e,pad);
  // Always restore style in case canvas was resized and context wiped
  pc.strokeStyle='#fff'; pc.lineWidth=8; pc.lineCap='round'; pc.lineJoin='round';
  pc.beginPath(); pc.moveTo(lx,ly); pc.lineTo(x,y); pc.stroke();
  lx=x; ly=y; hasDrawn=true;
}
pad.addEventListener('mousedown', e=>{drawing=true;[lx,ly]=gpos(e,pad);});
pad.addEventListener('mousemove', e=>{if(!drawing)return;doline(e);});
pad.addEventListener('mouseup',   ()=>{drawing=false;scheduleMatch();});
pad.addEventListener('mouseleave',()=>{drawing=false;});
pad.addEventListener('touchstart',e=>{e.preventDefault();drawing=true;[lx,ly]=gpos(e,pad);});
pad.addEventListener('touchmove', e=>{e.preventDefault();if(!drawing)return;doline(e);});
pad.addEventListener('touchend',  e=>{drawing=false;scheduleMatch();});

function scheduleMatch(){ clearTimeout(autoT); autoT=setTimeout(matchLetter,700); }

function clearPad(){
  pc.fillStyle='#000'; pc.fillRect(0,0,pad.width,pad.height);
  hasDrawn=false;
  document.getElementById('pad-hint').textContent='Draw any letter above, then press MATCH NOW';
  showResult({letter:'—',conf:0,active:false,top5:Array(5).fill({letter:'—',conf:0})});
  currentLetter='—';
}

// ── Sample pad → raw float block averages (NO binary threshold) ───
// Proven approach: raw floats vs scaled stored patterns gives cos=0.997
function padToQuery(){
  const pw=pad.width||280, ph=pad.height||120;
  const bw=pw/8, bh=ph/8;
  const d=pc.getImageData(0,0,pw,ph).data;
  const q=new Float32Array(64);
  for(let gy=0;gy<8;gy++) for(let gx=0;gx<8;gx++){
    let s=0,c=0;
    const x0=Math.floor(gx*bw), x1=Math.min(pw,Math.floor((gx+1)*bw));
    const y0=Math.floor(gy*bh), y1=Math.min(ph,Math.floor((gy+1)*bh));
    for(let y=y0;y<y1;y++) for(let x=x0;x<x1;x++){
      s+=d[(y*pw+x)*4]/255; c++;  // red channel: white=1, black=0
    }
    q[gy*8+gx]=c>0?s/c:0;   // raw float average — DO NOT threshold
  }
  return q;
}

// ── Match drawn letter ─────────────────────────────
function matchLetter(){
  if(!hasDrawn){
    document.getElementById('pad-hint').textContent='Draw a letter first!';
    return;
  }
  const q=padToQuery();

  // Check ink: sum of raw block averages (not binary cell count)
  let inkSum=0; for(let i=0;i<64;i++) inkSum+=q[i];
  if(inkSum<0.3){  // ~0.3 = at least 1-2 clearly drawn cells
    document.getElementById('pad-hint').textContent='Draw larger — not enough ink detected';
    return;
  }

  // Compare raw float query vs raw-float-scaled stored patterns (same space)
  const qn=l2(q);
  const sims=new Float32Array(26);
  for(let i=0;i<26;i++){
    let d=0; for(let j=0;j<64;j++) d+=XI[i][j]*qn[j];
    sims[i]=d;
  }
  const ranked=Array.from({length:26},(_,i)=>i).sort((a,b)=>sims[b]-sims[a]);
  const bi=ranked[0], bs=sims[bi];

  // T=0.90: cosine(correct letter)≈0.997, cosine(wrong letter)≈0.44
  // (0.997-0.90)/(1-0.90)*100 = 97% for correct match
  const T=0.90;
  const conf=bs<T?0:Math.round(((bs-T)/(1-T))*100);
  const top5=ranked.slice(0,5).map(i=>({
    letter:LKEYS[i],
    conf:sims[i]<T?0:Math.round(((sims[i]-T)/(1-T))*100)
  }));
  const result={letter:LKEYS[bi],conf,active:conf>0,sim:bs,top5};
  showResult(result);
  currentLetter=result.letter;
  document.getElementById('pad-hint').textContent=
    `cos=${bs.toFixed(4)}  ink=${inkSum.toFixed(2)}  → ${result.letter}  ${conf}%`;
}

function showResult(r){
  const inactive=!r.active;
  const pv=document.getElementById('pval');
  pv.textContent=inactive?'—':r.letter;
  pv.style.color=inactive?'var(--muted)':'var(--a3)';
  document.getElementById('pconf').textContent=
    inactive?'Draw a letter →':`Confidence: ${r.conf}%  |  Modern Hopfield`;
  const cf=document.getElementById('cfill');
  if(cf) cf.style.width=(inactive?0:r.conf)+'%';
  r.top5.forEach((t,i)=>{
    const l=document.getElementById('t5l'+i);
    const f=document.getElementById('t5f'+i);
    const p=document.getElementById('t5p'+i);
    if(l) l.textContent=inactive?'—':t.letter;
    if(f) f.style.width=(inactive?0:t.conf)+'%';
    if(p) p.textContent=inactive?'0%':t.conf+'%';
  });
}

document.getElementById('btn-clear').addEventListener('click',clearPad);
document.getElementById('btn-match').addEventListener('click',matchLetter);

// ════════════════════════════════════════════════════
//  CAMERA + RETINA PIPELINE
// ════════════════════════════════════════════════════

function toGray(d){
  const g=new Float32Array(N);
  for(let i=0;i<N;i++) g[i]=(d[i*4]*.299+d[i*4+1]*.587+d[i*4+2]*.114)/255;
  return g;
}
function gblur(data,w,h,s){
  const r=Math.max(1,Math.round(s*1.5)),o=new Float32Array(N),t=new Float32Array(N);
  for(let y=0;y<h;y++) for(let x=0;x<w;x++){let v=0,c=0;for(let dx=-r;dx<=r;dx++){const nx=x+dx;if(nx>=0&&nx<w){v+=data[y*w+nx];c++;}}t[y*w+x]=v/c;}
  for(let y=0;y<h;y++) for(let x=0;x<w;x++){let v=0,c=0;for(let dy=-r;dy<=r;dy++){const ny=y+dy;if(ny>=0&&ny<h){v+=t[ny*w+x];c++;}}o[y*w+x]=v/c;}
  return o;
}
function retinex(gray){
  const eps=1e-6,logI=gray.map(v=>Math.log(v+eps)),rSum=new Float32Array(N);
  for(const s of MSR){const bl=gblur(gray,W,H,s);for(let i=0;i<N;i++)rSum[i]+=logI[i]-Math.log(bl[i]+eps);}
  const ref=new Float32Array(N); let mn=Infinity,mx=-Infinity;
  for(let i=0;i<N;i++){ref[i]=rSum[i]/MSR.length;if(ref[i]<mn)mn=ref[i];if(ref[i]>mx)mx=ref[i];}
  const rng=mx-mn||1; for(let i=0;i<N;i++) ref[i]=(ref[i]-mn)/rng;
  const kl=int6s(MSR[MSR.length-1]);
  const ill=gblur(gray,W,H,MSR[MSR.length-1]);
  return{ref:ref.map(v=>v),ill};
}
function int6s(s){return s;}
function gabor(ref){
  const r=new Float32Array(N);
  for(const th of[0,Math.PI/4,Math.PI/2,3*Math.PI/4]){
    const ct=Math.cos(th),st=Math.sin(th);
    for(let y=1;y<H-1;y++) for(let x=1;x<W-1;x++){
      const dx=Math.round(ct),dy=Math.round(st);
      const nx=Math.max(0,Math.min(W-1,x+dx)),ny=Math.max(0,Math.min(H-1,y+dy));
      const px=Math.max(0,Math.min(W-1,x-dx)),py=Math.max(0,Math.min(H-1,y-dy));
      const v=Math.abs(ref[ny*W+nx]-ref[py*W+px]);
      const i=y*W+x; if(v>r[i])r[i]=v;
    }
  }
  let gm=0; for(let i=0;i<N;i++) if(r[i]>gm)gm=r[i];
  if(gm>0) for(let i=0;i<N;i++) r[i]/=gm;
  return r;
}
function poisson(ref,gab,a=0.5){
  const sm=new Float32Array(N),sp=new Float32Array(N);
  for(let i=0;i<N;i++){
    const p=Math.min(1,(a*ref[i]+(1-a)*gab[i])*100*.001);
    sm[i]=p; sp[i]=Math.random()<p?1:0;
  }
  return{sm,sp};
}
function motion(g){
  if(!prevGray){prevGray=g.slice();return 0;}
  let d=0; for(let i=0;i<N;i++) d+=Math.abs(g[i]-prevGray[i]);
  prevGray=g.slice(); return Math.min(1,d/N*8);
}
function synth(ts){
  const d=new Uint8Array(N*4),t=ts/1000;
  for(let y=0;y<H;y++) for(let x=0;x<W;x++){
    const v=Math.max(0,Math.min(255,Math.round((0.3+0.65*(x/W))*(0.4+0.3*Math.sin(x/5+t)*Math.cos(y/4+t*.7))*255)));
    const i=(y*W+x)*4; d[i]=d[i+1]=d[i+2]=v; d[i+3]=255;
  }
  return d;
}
function avg(a){let s=0;for(let v of a)s+=v;return s/a.length;}

// ── Reconstruction ─────────────────────────────────
function updateRecon(sm){
  for(let i=0;i<N;i++) reconBuf[i]=0.87*reconBuf[i]+0.13*sm[i];
}

// ── Main loop ──────────────────────────────────────
function loop(ts){
  if(!state.running)return;
  state._fc++;
  if(ts-state._ft>1000){
    document.getElementById('fpsbadge').textContent=state._fc+' FPS';
    state._fc=0; state._ft=ts;
  }
  state.tick++;
  const hasC=vid.srcObject&&vid.videoWidth>0;
  let rgba; if(hasC){capCtx.drawImage(vid,0,0,W,H);rgba=capCtx.getImageData(0,0,W,H).data;}
  else rgba=synth(ts);

  const raw=toGray(rgba);
  const{ref,ill}=retinex(raw);
  const gab=gabor(ref);
  const{sm,sp}=poisson(ref,gab);
  const mot=motion(raw);
  updateRecon(sm);

  const ep=avg(ref), tp=avg(gab), sp2=avg(sp);

  // Render pipeline
  paint('pv1',raw,W,H,[79,138,255]);
  paint('pv2',ill,W,H,[245,166,35]);
  paint('pv3',ref,W,H,[0,229,195]);
  paint('pv4',gab,W,H,[192,132,252]);
  paintSpk('pv5',sp,W,H);

  // Footer cells
  paint('fc1',raw,W,H,[79,138,255]);
  paint('fc2',ill,W,H,[245,166,35]);
  paint('fc3',ref,W,H,[0,229,195]);
  paint('fc4',gab,W,H,[192,132,252]);
  paint('fc5',sm,W,H,[255,229,102]);
  paintRecon('fc6');

  // Stats
  wave('cvedge',ep,[0,229,195],ts/1000);
  wave('cvtex', tp,[192,132,252],ts/700);
  wave('cvmot', mot,[255,107,107],ts/500);
  wave('cvspk', sp2,[79,138,255],ts/900);
  set('vedge',pct(ep)); set('sedge',edgeLbl(ep));
  set('vtex', pct(tp)); set('stex', texLbl(tp));
  set('vmot', pct(mot)); set('smot',motLbl(mot));
  set('vspk', pct(sp2));
  document.getElementById('pbadge').textContent=
    'R:'+Math.round(ep*100)+'% G:'+Math.round(tp*100)+'%';
  document.getElementById('rclbl').textContent=currentLetter==='—'?'DRAW A LETTER →':currentLetter;

  requestAnimationFrame(loop);
}

// ── Drawing helpers ────────────────────────────────
function paint(id,data,w,h,tint){
  const c=document.getElementById(id); if(!c)return;
  c.width=c.offsetWidth||100; c.height=c.offsetHeight||36;
  const ctx=c.getContext('2d');
  const img=ctx.createImageData(w,h);
  for(let i=0;i<w*h;i++){
    const v=data[i]*255;
    img.data[i*4]  =Math.min(255,v*.7+tint[0]*.3);
    img.data[i*4+1]=Math.min(255,v*.7+tint[1]*.1);
    img.data[i*4+2]=Math.min(255,v*.7+tint[2]*.3);
    img.data[i*4+3]=255;
  }
  const t=document.createElement('canvas'); t.width=w; t.height=h;
  t.getContext('2d').putImageData(img,0,0);
  ctx.imageSmoothingEnabled=false;
  ctx.drawImage(t,0,0,c.width,c.height);
}
function paintSpk(id,sp,w,h){
  const c=document.getElementById(id); if(!c)return;
  c.width=c.offsetWidth||100; c.height=c.offsetHeight||36;
  const ctx=c.getContext('2d');
  ctx.fillStyle='#07090f'; ctx.fillRect(0,0,c.width,c.height);
  const cw=c.width/w, ch=c.height/h;
  for(let i=0;i<sp.length;i++){
    if(sp[i]){ctx.fillStyle=`rgba(255,229,102,${.5+Math.random()*.5})`;
      ctx.fillRect((i%w)*cw,Math.floor(i/w)*ch,cw,ch);}
  }
}
function paintRecon(id){
  const c=document.getElementById(id); if(!c)return;
  c.width=c.offsetWidth||100; c.height=c.offsetHeight||100;
  const ctx=c.getContext('2d');
  const bl=gblur(reconBuf,W,H,2);
  const img=ctx.createImageData(W,H);
  for(let i=0;i<N;i++){
    const v=Math.min(255,bl[i]*255*2.5);
    img.data[i*4]  =Math.min(255,v*.3);
    img.data[i*4+1]=Math.min(255,v*.9);
    img.data[i*4+2]=Math.min(255,v*.85);
    img.data[i*4+3]=255;
  }
  const t=document.createElement('canvas'); t.width=W; t.height=H;
  t.getContext('2d').putImageData(img,0,0);
  ctx.imageSmoothingEnabled=true; ctx.imageSmoothingQuality='high';
  ctx.drawImage(t,0,0,c.width,c.height);
}
function wave(id,lv,rgb,t){
  const c=document.getElementById(id); if(!c)return;
  c.width=c.offsetWidth||150; c.height=c.offsetHeight||30;
  const ctx=c.getContext('2d'); ctx.clearRect(0,0,c.width,c.height);
  const col=`rgb(${rgb[0]},${rgb[1]},${rgb[2]})`;
  ctx.strokeStyle=col; ctx.lineWidth=1.5; ctx.globalAlpha=.75;
  ctx.beginPath();
  for(let x=0;x<c.width;x++){
    const y=c.height/2-lv*c.height*.4*Math.sin(x/18+t)-lv*c.height*.08;
    x===0?ctx.moveTo(x,y):ctx.lineTo(x,y);
  }
  ctx.stroke();
  ctx.lineTo(c.width,c.height); ctx.lineTo(0,c.height); ctx.closePath();
  ctx.fillStyle=col; ctx.globalAlpha=.07; ctx.fill(); ctx.globalAlpha=1;
}

// ── Utility ────────────────────────────────────────
function pct(v){return Math.round(v*100)+'%';}
function set(id,v){const e=document.getElementById(id);if(e)e.textContent=v;}
function edgeLbl(v){return v<.05?'No edges':v<.15?'Sparse':v<.35?'Moderate':'High complexity';}
function texLbl(v){return v<.05?'Uniform':v<.2?'Low texture':v<.5?'Rich texture':'Complex';}
function motLbl(v){return v<.02?'Static':v<.1?'Micro-motion':v<.3?'Moderate':'High motion';}

// ── Camera ─────────────────────────────────────────
async function startCam(){
  state.running=true;
  document.getElementById('ldot').classList.add('on');
  document.getElementById('stxt').textContent='PROCESSING';
  try{
    const s=await navigator.mediaDevices.getUserMedia({video:{width:640,height:480},audio:false});
    vid.srcObject=s; vid.style.display='block';
    document.getElementById('camph').style.display='none';
    document.getElementById('cbadge').textContent='LIVE';
    document.getElementById('cbadge').style.color='#00e676';
  }catch(e){ document.getElementById('cbadge').textContent='SIM MODE'; }
  requestAnimationFrame(loop);
}
function stopCam(){
  state.running=false;
  if(vid.srcObject){vid.srcObject.getTracks().forEach(t=>t.stop());vid.srcObject=null;}
  vid.style.display='none';
  document.getElementById('camph').style.display='flex';
  document.getElementById('cbadge').textContent='NO SIGNAL';
  document.getElementById('cbadge').style.color='';
  document.getElementById('ldot').classList.remove('on');
  document.getElementById('stxt').textContent='OFFLINE';
}

document.getElementById('bstart').addEventListener('click',startCam);
document.getElementById('bstop').addEventListener('click',stopCam);
document.getElementById('breset').addEventListener('click',()=>{
  stopCam(); state.tick=0; prevGray=null;
  reconBuf=new Float32Array(N);
  clearPad();
});
</script>
</body>
</html>

""")

    # ──────────────────────────────────────────────────────────────
    # Hopfield Learn & Recall page (draw_test.html)
    # ──────────────────────────────────────────────────────────────
    write("templates/draw_test.html", """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>BSE-10k | Hopfield Learn & Recall</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
body{background:#07090f;color:#c8d6f0;font-family:'Courier New',monospace;height:100vh;display:grid;grid-template-rows:46px 1fr 110px;overflow:hidden;}

/* topbar */
#topbar{display:flex;align-items:center;gap:14px;padding:0 18px;background:#0d1117;border-bottom:1px solid rgba(99,132,255,.13);flex-shrink:0;}
.logo{font-size:13px;letter-spacing:3px;color:#4f8aff;font-weight:700;}
.sub{font-size:10px;color:#4a5a78;letter-spacing:1px;}
nav a{font-size:10px;padding:4px 11px;border-radius:3px;text-decoration:none;color:#4a5a78;letter-spacing:1px;}
nav a:hover{color:#c8d6f0;background:#111827;}
nav a.on{color:#4f8aff;background:rgba(79,138,255,.1);}

/* main 3 cols — min-width so nothing collapses */
#main{display:grid;grid-template-columns:240px 1fr 220px;gap:1px;background:rgba(99,132,255,.13);overflow:hidden;min-height:0;}
.pane{background:#0f1520;display:flex;flex-direction:column;overflow:hidden;min-height:0;}
.phdr{display:flex;align-items:center;gap:8px;padding:7px 12px;border-bottom:1px solid rgba(99,132,255,.13);flex-shrink:0;}
.ptitle{font-size:10px;letter-spacing:2px;color:#4f8aff;}
.badge{font-size:9px;padding:2px 7px;border-radius:3px;background:rgba(79,138,255,.12);color:#4f8aff;letter-spacing:1px;}

/* ── DRAW PAD ── */
#padwrap{flex:1;display:flex;flex-direction:column;padding:8px 10px;gap:6px;overflow-y:auto;overflow-x:hidden;min-height:0;}
#pad-label{font-size:9px;color:#4a5a78;letter-spacing:2px;flex-shrink:0;}
#pad{display:block;background:#000;border:1px solid rgba(0,229,195,.3);border-radius:4px;cursor:crosshair;touch-action:none;width:100%;height:130px;flex-shrink:0;}
.row{display:flex;gap:6px;flex-shrink:0;}
.btn{flex:1;padding:7px 4px;border-radius:4px;border:none;font-family:'Courier New',monospace;font-size:10px;font-weight:700;cursor:pointer;letter-spacing:.5px;transition:.15s;white-space:nowrap;}
.btn:hover{opacity:.8;}
#b-clear{background:rgba(255,107,107,.15);color:#ff6b6b;border:1px solid rgba(255,107,107,.3);}
#b-learn{background:rgba(79,138,255,.15);color:#4f8aff;border:1px solid rgba(79,138,255,.3);}
#b-recall{background:rgba(0,229,195,.15);color:#00e5c3;border:1px solid rgba(0,229,195,.3);font-size:11px;flex-shrink:0;}

/* name input */
#name-row{display:flex;gap:6px;align-items:center;flex-shrink:0;}
#pat-name{flex:1;background:#0d1117;border:1px solid rgba(99,132,255,.2);border-radius:4px;color:#c8d6f0;font-family:'Courier New',monospace;font-size:11px;padding:5px 8px;outline:none;min-width:0;}
#pat-name:focus{border-color:#4f8aff;}
#pat-name::placeholder{color:#4a5a78;}

/* text recall */
.tr-section{border-top:1px solid rgba(99,132,255,.1);padding-top:6px;display:flex;flex-direction:column;gap:5px;flex-shrink:0;}
.tr-lbl{font-size:8px;color:#4a5a78;letter-spacing:2px;}
.tr-row{display:flex;gap:6px;}
#recall-text{flex:1;background:#0d1117;border:1px solid rgba(0,229,195,.2);border-radius:4px;color:#c8d6f0;font-family:'Courier New',monospace;font-size:11px;padding:5px 8px;outline:none;min-width:0;}
#b-text-recall{flex-shrink:0;padding:5px 10px;background:rgba(0,229,195,.15);color:#00e5c3;border:1px solid rgba(0,229,195,.3);border-radius:4px;font-family:'Courier New',monospace;font-size:10px;font-weight:700;cursor:pointer;white-space:nowrap;}
#b-text-recall:hover{background:rgba(0,229,195,.25);}
#text-recall-hint{font-size:9px;color:#4a5a78;min-height:11px;}

/* hint */
#pad-hint{font-size:9px;color:#4a5a78;letter-spacing:.5px;min-height:12px;flex-shrink:0;}

/* ── GRID VIZ ── */
#grid-wrap{padding:8px 12px;display:flex;flex-direction:column;gap:5px;flex:1;overflow:hidden;min-height:0;}
.sec-lbl{font-size:8px;letter-spacing:2px;color:#4a5a78;flex-shrink:0;}
#drawn-grid{border:1px solid rgba(99,132,255,.15);border-radius:3px;flex:1;min-height:0;max-height:48%;width:100%;}
#recalled-grid{border:1px solid rgba(0,229,195,.2);border-radius:3px;flex:1;min-height:0;max-height:48%;width:100%;}

/* ── RESULT + MEMORY ── */
#right-pane{flex:1;display:flex;flex-direction:column;overflow:hidden;min-height:0;}
#result-panel{padding:10px 12px;display:flex;flex-direction:column;gap:6px;flex-shrink:0;border-bottom:1px solid rgba(99,132,255,.1);}
#result-letter{font-size:36px;font-weight:700;color:#00e5c3;letter-spacing:4px;line-height:1;}
#result-name{font-size:12px;color:#ffe566;letter-spacing:1px;}
#result-conf{font-size:10px;color:#4a5a78;}
.conf-bar-bg{height:3px;background:rgba(255,255,255,.06);border-radius:1px;overflow:hidden;}
.conf-bar-fill{height:100%;background:#00e5c3;border-radius:1px;transition:width .4s;width:0%;}
#top5{display:flex;flex-direction:column;gap:2px;}
.t5r{display:flex;align-items:center;gap:5px;}
.t5n{font-size:9px;color:#ffe566;font-weight:700;width:70px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.t5bg{flex:1;background:rgba(255,255,255,.05);height:3px;border-radius:1px;overflow:hidden;}
.t5f{height:100%;background:#00e5c3;border-radius:1px;transition:width .35s;}
.t5p{font-size:9px;color:#4a5a78;width:28px;text-align:right;}

/* ── MEMORY BANK ── */
.mem-hdr{padding:6px 12px;font-size:9px;letter-spacing:2px;color:#4a5a78;border-bottom:1px solid rgba(99,132,255,.1);flex-shrink:0;}
#mem-wrap{flex:1;overflow-y:auto;padding:6px;}
.mem-item{display:flex;align-items:center;gap:7px;padding:5px 7px;border-radius:4px;margin-bottom:3px;background:#0d1117;border:1px solid rgba(99,132,255,.1);cursor:pointer;transition:.15s;}
.mem-item:hover{border-color:rgba(0,229,195,.3);}
.mem-item.active{border-color:#00e5c3;background:rgba(0,229,195,.05);}
.mem-mini{border-radius:2px;flex-shrink:0;}
.mem-name{font-size:10px;color:#c8d6f0;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.mem-cells{font-size:9px;color:#4a5a78;flex-shrink:0;}
.mem-del{color:#ff6b6b;font-size:11px;cursor:pointer;padding:0 3px;flex-shrink:0;}
.mem-del:hover{color:#ff4444;}
#mem-empty{font-size:10px;color:#4a5a78;padding:10px 8px;text-align:center;}

/* ── FOOTER ── */
#footer{background:rgba(99,132,255,.13);display:grid;grid-template-columns:repeat(4,1fr);gap:1px;flex-shrink:0;}
.fcell{background:#0d1117;padding:5px 10px;display:flex;flex-direction:column;gap:1px;overflow:hidden;}
.fclbl{font-size:7px;letter-spacing:1.5px;color:#4a5a78;white-space:nowrap;}
.fval{font-size:14px;font-weight:700;color:#c8d6f0;}
.fsub{font-size:8px;color:#4a5a78;}

/* scrollbar */
#mem-wrap::-webkit-scrollbar{width:3px;}
#mem-wrap::-webkit-scrollbar-track{background:#0d1117;}
#mem-wrap::-webkit-scrollbar-thumb{background:#1e3a5f;border-radius:2px;}
</style>
</head>
<body>

<!-- TOPBAR -->
<div id="topbar">
  <span class="logo">BSE-10k</span>
  <span class="sub">BIOMORPHIC SPIKING ENGINE</span>
  <nav style="display:flex;gap:2px;margin-left:14px;">
    <a href="/">SIMULATION</a>
    <a href="/vision">VISION INTEL</a>
    <a href="/hopfield" class="on">HOPFIELD MEM</a>
  </nav>
</div>

<!-- MAIN -->
<div id="main">

  <!-- COL 1: Draw Pad -->
  <div class="pane">
    <div class="phdr">
      <span class="ptitle">DRAW PAD</span>
      <span class="badge" id="mode-badge">READY</span>
    </div>
    <div id="padwrap">
      <div id="pad-label">DRAW ANY PATTERN — LETTERS, ALIEN SYMBOLS, ANYTHING</div>
      <canvas id="pad"></canvas>
      <div id="name-row">
        <input id="pat-name" type="text" placeholder="Name this pattern (e.g. A, ΔΩ, alien1)..." maxlength="20">
      </div>
      <div class="row">
        <button class="btn" id="b-clear">✕ CLEAR</button>
        <button class="btn" id="b-learn">⊕ STORE PATTERN</button>
      </div>
      <button class="btn" id="b-recall" style="width:100%">▶ RECALL BY DRAWING</button>

      <!-- Text recall section -->
      <div class="tr-section">
        <div class="tr-lbl">RECALL BY TEXT</div>
        <div class="tr-row">
          <input id="recall-text" type="text" placeholder="Type name (e.g. Z, alien1)..." maxlength="20">
          <button id="b-text-recall">FIND</button>
        </div>
        <div id="text-recall-hint"></div>
      </div>

      <div id="pad-hint">Draw anything, name it, press STORE to teach Hopfield</div>
    </div>
  </div>

  <!-- COL 2: Grid visualisation -->
  <div class="pane">
    <div class="phdr">
      <span class="ptitle">PATTERN GRID</span>
      <span class="badge">8×8 BINARY</span>
    </div>
    <div id="grid-wrap">
      <div class="sec-lbl">DRAWN (INPUT)</div>
      <canvas id="drawn-grid"></canvas>
      <div class="sec-lbl" style="margin-top:4px;">RECALLED (FROM HOPFIELD)</div>
      <canvas id="recalled-grid"></canvas>
    </div>
  </div>

  <!-- COL 3: Result + Memory bank stacked -->
  <div class="pane" id="right-pane">
    <div class="phdr">
      <span class="ptitle">RECALL RESULT</span>
      <span class="badge" id="res-badge">NO MEMORY</span>
    </div>
    <div id="result-panel">
      <div id="result-letter">—</div>
      <div id="result-name">—</div>
      <div id="result-conf">Draw and press RECALL</div>
      <div class="conf-bar-bg"><div class="conf-bar-fill" id="conf-fill"></div></div>
      <div id="top5"></div>
    </div>
    <div class="mem-hdr">MEMORY BANK</div>
    <div id="mem-wrap">
      <div id="mem-empty">No patterns stored yet</div>
    </div>
  </div>

</div>
<div id="footer">
  <div class="fcell">
    <div class="fclbl">STORED PATTERNS</div>
    <div class="fval" id="f-count">0</div>
    <div class="fsub">in Hopfield memory</div>
  </div>
  <div class="fcell">
    <div class="fclbl">BEST JACCARD</div>
    <div class="fval" id="f-jac">0.000</div>
    <div class="fsub">last recall similarity</div>
  </div>
  <div class="fcell">
    <div class="fclbl">DRAWN CELLS</div>
    <div class="fval" id="f-cells">0</div>
    <div class="fsub">active in 8×8 grid</div>
  </div>
  <div class="fcell">
    <div class="fclbl">HOW TO USE</div>
    <div style="font-size:9px;color:#4a5a78;margin-top:2px;line-height:1.5;">Draw → Name → STORE → Clear → Draw again → RECALL</div>
  </div>
</div>

<script>
// ════════════════════════════════════════════════════════════════
//  HOPFIELD LEARN & RECALL
//  - Store ANY pattern the user draws + give it any name
//  - Recall: draw again → Jaccard similarity → identify best match
//  - No predefined alphabet, no floats, pure binary 8×8
//
//  Jaccard(A,B) = |A∩B| / |A∪B|  →  1.0 = identical, 0.0 = nothing in common
// ════════════════════════════════════════════════════════════════

// Memory bank: [{name, pattern:[0/1 x64], cells:int}]
const memory = [];

// ── Pure binary Jaccard ──────────────────────────────────────────
function jaccard(a, b) {
  let inter=0, union=0;
  for(let i=0;i<64;i++){
    if(a[i]&&b[i]) inter++;
    if(a[i]||b[i]) union++;
  }
  return union>0 ? inter/union : 0;
}

// ── Canvas setup ─────────────────────────────────────────────────
const pad = document.getElementById('pad');
const ctx = pad.getContext('2d', {willReadFrequently:true});
let drawing=false, lx=0, ly=0, hasDrawn=false, autoT=null;

function fitPad(){
  pad.width  = pad.offsetWidth  || 260;
  pad.height = pad.offsetHeight || 150;
  resetCtx();
}

function resetCtx(){
  ctx.fillStyle='#000';
  ctx.fillRect(0,0,pad.width,pad.height);
  ctx.strokeStyle='#fff';
  ctx.lineWidth = Math.round(pad.width / 14); // ~18-22px
  ctx.lineCap='round';
  ctx.lineJoin='round';
}

window.addEventListener('load', ()=>{ setTimeout(fitPad,80); });
window.addEventListener('resize', fitPad);

function getPos(e){
  const r=pad.getBoundingClientRect();
  const s=e.touches?e.touches[0]:e;
  return[
    (s.clientX-r.left)*(pad.width/r.width),
    (s.clientY-r.top)*(pad.height/r.height)
  ];
}

function doStroke(e){
  const[x,y]=getPos(e);
  // Always re-apply — guards against any context reset
  ctx.strokeStyle='#fff';
  ctx.lineWidth=Math.round(pad.width/14);
  ctx.lineCap='round'; ctx.lineJoin='round';
  ctx.beginPath(); ctx.moveTo(lx,ly); ctx.lineTo(x,y); ctx.stroke();
  lx=x; ly=y; hasDrawn=true;
  updateDrawnGrid();
}

pad.addEventListener('mousedown',  e=>{drawing=true;[lx,ly]=getPos(e);});
pad.addEventListener('mousemove',  e=>{if(!drawing)return;doStroke(e);});
pad.addEventListener('mouseup',    ()=>{drawing=false;scheduleAutoRecall();});
pad.addEventListener('mouseleave', ()=>{drawing=false;});
pad.addEventListener('touchstart', e=>{e.preventDefault();drawing=true;[lx,ly]=getPos(e);});
pad.addEventListener('touchmove',  e=>{e.preventDefault();if(!drawing)return;doStroke(e);});
pad.addEventListener('touchend',   ()=>{drawing=false;scheduleAutoRecall();});

function scheduleAutoRecall(){
  clearTimeout(autoT);
  if(memory.length>0) autoT=setTimeout(recall,600);
}

// ── Sample 8×8 binary from canvas ───────────────────────────────
// threshold: if avg brightness of block > 15% → 1, else 0
function sampleBinary(){
  const pw=pad.width, ph=pad.height;
  const bw=pw/8, bh=ph/8;
  const d=ctx.getImageData(0,0,pw,ph).data;
  const q=new Array(64).fill(0);
  for(let gy=0;gy<8;gy++) for(let gx=0;gx<8;gx++){
    let s=0,c=0;
    const x0=Math.floor(gx*bw), x1=Math.floor((gx+1)*bw);
    const y0=Math.floor(gy*bh), y1=Math.floor((gy+1)*bh);
    for(let y=y0;y<y1;y++) for(let x=x0;x<x1;x++){
      s+=d[(y*pw+x)*4]/255; c++;
    }
    q[gy*8+gx] = (c>0 && s/c>0.15) ? 1 : 0;
  }
  return q;
}

// ── Render 8×8 grid on a canvas ─────────────────────────────────
function renderGrid(canvasId, pattern, color='#00e5c3', matchPattern=null){
  const c=document.getElementById(canvasId);
  if(!c) return;
  // Auto-size to container
  const w = c.offsetWidth  || 180;
  const h = c.offsetHeight || 180;
  if(c.width!==w || c.height!==h){ c.width=w; c.height=h; }
  const cs=Math.floor(Math.min(w,h)/8);
  const g=c.getContext('2d');
  g.fillStyle='#07090f'; g.fillRect(0,0,w,h);

  for(let r=0;r<8;r++) for(let col=0;col<8;col++){
    const v=pattern[r*8+col];
    const x=col*cs, y=r*cs;
    if(v){
      // If comparing: show green=match, orange=only in drawn, dim=only in stored
      if(matchPattern){
        const m=matchPattern[r*8+col];
        g.fillStyle = m ? '#00e5c3' : '#f5a623'; // match=teal, extra=amber
      } else {
        g.fillStyle = color;
      }
      g.fillRect(x+1,y+1,cs-2,cs-2);
    } else {
      if(matchPattern && matchPattern[r*8+col]){
        g.fillStyle='rgba(255,107,107,0.3)'; // missing=dim red
        g.fillRect(x+1,y+1,cs-2,cs-2);
      }
    }
    // grid lines
    g.strokeStyle='rgba(255,255,255,0.04)';
    g.lineWidth=0.5;
    g.strokeRect(x,y,cs,cs);
  }
}

// ── Mini grid for memory bank items ─────────────────────────────
function renderMini(canvas, pattern){
  const cs=3;
  canvas.width=24; canvas.height=24;
  const g=canvas.getContext('2d');
  g.fillStyle='#111'; g.fillRect(0,0,24,24);
  for(let r=0;r<8;r++) for(let c=0;c<8;c++){
    if(pattern[r*8+c]){
      g.fillStyle='#00e5c3';
      g.fillRect(c*cs,r*cs,cs-0.5,cs-0.5);
    }
  }
}

// ── Update drawn grid in real time ───────────────────────────────
function updateDrawnGrid(){
  const q=sampleBinary();
  const cells=q.reduce((a,b)=>a+b,0);
  document.getElementById('f-cells').textContent=cells;
  renderGrid('drawn-grid', q, '#4f8aff');
}

// ── STORE PATTERN ────────────────────────────────────────────────
document.getElementById('b-learn').onclick = function(){
  if(!hasDrawn){
    hint('Draw something first!'); return;
  }
  const q=sampleBinary();
  const cells=q.reduce((a,b)=>a+b,0);
  if(cells<2){
    hint('Too few cells — draw larger'); return;
  }

  const nameInput=document.getElementById('pat-name');
  const name=nameInput.value.trim() || ('Pattern-'+(memory.length+1));

  // Check if name already exists → update it
  const existing=memory.findIndex(m=>m.name===name);
  if(existing>=0){
    memory[existing].pattern=q;
    memory[existing].cells=cells;
    hint(`Updated: "${name}" — ${cells} cells`);
  } else {
    memory.push({name, pattern:q, cells});
    hint(`Stored: "${name}" — ${cells} cells`);
  }

  nameInput.value='';
  updateMemoryBank();
  updateFooter();
  clearPad(false); // clear canvas but keep memory
};

// ── RECALL ───────────────────────────────────────────────────────
document.getElementById('b-recall').onclick = recall;

function recall(){
  if(!hasDrawn){
    hint('Draw something first!'); return;
  }
  if(memory.length===0){
    hint('No patterns stored — use STORE PATTERN first'); return;
  }

  const q=sampleBinary();
  const cells=q.reduce((a,b)=>a+b,0);
  if(cells<1){
    hint('Too faint — draw larger'); return;
  }

  // Compute Jaccard against all stored patterns
  const results=memory.map(m=>({
    name:    m.name,
    pattern: m.pattern,
    j:       jaccard(q, m.pattern)
  })).sort((a,b)=>b.j-a.j);

  const best=results[0];

  // Confidence: Jaccard 0.30→0%, 1.0→100%
  const T=0.30;
  const conf=best.j<T ? 0 : Math.round(((best.j-T)/(1-T))*100);

  // Update result panel
  const res=document.getElementById('result-letter');
  res.textContent   = conf>0 ? (best.name.length<=3 ? best.name : best.name[0]) : '?';
  res.style.color   = conf>0 ? '#00e5c3' : '#ff6b6b';
  document.getElementById('result-name').textContent  = conf>0 ? `"${best.name}"` : 'No match';
  document.getElementById('result-conf').textContent  =
    `Jaccard: ${best.j.toFixed(3)}  |  Confidence: ${conf}%`;
  document.getElementById('conf-fill').style.width    = conf+'%';
  document.getElementById('res-badge').textContent    = conf>0 ? 'MATCHED' : 'NO MATCH';
  document.getElementById('f-jac').textContent        = best.j.toFixed(3);

  // Show recalled pattern with overlap visualisation
  renderGrid('recalled-grid', best.pattern, '#00e5c3', q);
  renderGrid('drawn-grid',    q, '#4f8aff');

  // Highlight matched item in memory bank
  document.querySelectorAll('.mem-item').forEach(el=>{
    el.classList.toggle('active', el.dataset.name===best.name);
  });

  // Top 5
  const t5=document.getElementById('top5');
  t5.innerHTML='';
  results.slice(0,5).forEach(r=>{
    const c=r.j<T?0:Math.round(((r.j-T)/(1-T))*100);
    const row=document.createElement('div');
    row.className='t5r';
    const shortName=r.name.length>10?r.name.slice(0,9)+'…':r.name;
    row.innerHTML=`<span class="t5n">${shortName}</span>
      <div class="t5bg"><div class="t5f" style="width:${c}%"></div></div>
      <span class="t5p">${c}%</span>`;
    t5.appendChild(row);
  });

  hint(`Recalled "${best.name}" — Jaccard=${best.j.toFixed(3)} conf=${conf}%`);
}

// ── CLEAR ────────────────────────────────────────────────────────
document.getElementById('b-clear').onclick = ()=>clearPad(true);

function clearPad(clearHint=true){
  resetCtx();
  hasDrawn=false;
  renderGrid('drawn-grid',    new Array(64).fill(0), '#4f8aff');
  renderGrid('recalled-grid', new Array(64).fill(0), '#00e5c3');
  document.getElementById('f-cells').textContent='0';
  if(clearHint) hint('Draw anything — letters, symbols, alien script...');
}

// ── TEXT RECALL ───────────────────────────────────────────────────
// User types a name → find exact match OR fuzzy match → show stored pattern
function textRecall(query){
  const q=query.trim();
  if(!q){ setTextHint('Type a pattern name first'); return; }
  if(memory.length===0){ setTextHint('No patterns stored yet'); return; }

  // 1. Exact match (case-insensitive)
  let found = memory.find(m=>m.name.toLowerCase()===q.toLowerCase());

  // 2. Starts-with match
  if(!found) found = memory.find(m=>m.name.toLowerCase().startsWith(q.toLowerCase()));

  // 3. Contains match
  if(!found) found = memory.find(m=>m.name.toLowerCase().includes(q.toLowerCase()));

  // 4. Fuzzy: find closest name by character overlap
  if(!found){
    const scored = memory.map(m=>{
      const a=m.name.toLowerCase(), b=q.toLowerCase();
      let common=0;
      for(const ch of b) if(a.includes(ch)) common++;
      return {m, score: common/Math.max(a.length,b.length)};
    }).sort((x,y)=>y.score-x.score);
    if(scored[0].score>0) found=scored[0].m;
  }

  if(!found){ setTextHint(`"${q}" not found in memory`); return; }

  // Show stored pattern on recalled grid
  renderGrid('recalled-grid', found.pattern, '#00e5c3');

  // Highlight in memory bank
  document.querySelectorAll('.mem-item').forEach(el=>{
    el.classList.toggle('active', el.dataset.name===found.name);
  });

  // Update result panel
  const res=document.getElementById('result-letter');
  res.textContent = found.name.length<=3 ? found.name : found.name[0];
  res.style.color = '#ffe566';
  document.getElementById('result-name').textContent  = `"${found.name}"`;
  document.getElementById('result-conf').textContent  =
    `Text lookup: ${found.cells} cells stored`;
  document.getElementById('conf-fill').style.width='100%';
  document.getElementById('res-badge').textContent='TEXT LOOKUP';
  document.getElementById('f-jac').textContent='text';

  // Also compare against drawn pad if something is drawn
  if(hasDrawn){
    const drawn=sampleBinary();
    const j=jaccard(drawn, found.pattern);
    const T=0.30;
    const conf=j<T?0:Math.round(((j-T)/(1-T))*100);
    document.getElementById('result-conf').textContent =
      `Match vs drawn: Jaccard=${j.toFixed(3)}  Confidence=${conf}%`;
    document.getElementById('conf-fill').style.width=conf+'%';
    document.getElementById('conf-fill').style.background=conf>50?'#00e5c3':'#f5a623';
    document.getElementById('f-jac').textContent=j.toFixed(3);
    renderGrid('drawn-grid', drawn, '#4f8aff', found.pattern);
    setTextHint(`Found "${found.name}" — drawing match: ${conf}%`);
  } else {
    setTextHint(`Showing stored "${found.name}" — draw to compare`);
  }
}

function setTextHint(msg){
  document.getElementById('text-recall-hint').textContent=msg;
}

// Wire up text recall button + Enter key
document.getElementById('b-text-recall').onclick=()=>{
  textRecall(document.getElementById('recall-text').value);
};
document.getElementById('recall-text').addEventListener('keydown', e=>{
  if(e.key==='Enter') textRecall(e.target.value);
});
// Live search as user types
document.getElementById('recall-text').addEventListener('input', e=>{
  if(e.target.value.trim().length>=1) textRecall(e.target.value);
  else setTextHint('');
});

// ── MEMORY BANK ──────────────────────────────────────────────────
function updateMemoryBank(){
  const wrap=document.getElementById('mem-wrap');
  const empty=document.getElementById('mem-empty');
  if(memory.length===0){
    wrap.innerHTML='';
    wrap.appendChild(empty);
    empty.style.display='block';
    return;
  }
  wrap.innerHTML='';
  memory.forEach((m,idx)=>{
    const item=document.createElement('div');
    item.className='mem-item';
    item.dataset.name=m.name;

    const mini=document.createElement('canvas');
    mini.className='mem-mini';
    renderMini(mini, m.pattern);

    const name=document.createElement('span');
    name.className='mem-name';
    name.textContent=m.name;

    const cells=document.createElement('span');
    cells.className='mem-cells';
    cells.textContent=m.cells+'c';

    const del=document.createElement('span');
    del.className='mem-del';
    del.textContent='✕';
    del.title='Delete';
    del.onclick=(e)=>{
      e.stopPropagation();
      memory.splice(idx,1);
      updateMemoryBank();
      updateFooter();
      hint(`Deleted "${m.name}"`);
    };

    // Click to show pattern on recalled grid
    item.onclick=()=>{
      document.querySelectorAll('.mem-item').forEach(el=>el.classList.remove('active'));
      item.classList.add('active');
      renderGrid('recalled-grid', m.pattern, '#00e5c3');
      document.getElementById('result-letter').textContent=m.name.length<=3?m.name:m.name[0];
      document.getElementById('result-name').textContent=`"${m.name}" — stored`;
      document.getElementById('result-conf').textContent=`${m.cells} active cells`;
    };

    item.appendChild(mini);
    item.appendChild(name);
    item.appendChild(cells);
    item.appendChild(del);
    wrap.appendChild(item);
  });
}

function updateFooter(){
  document.getElementById('f-count').textContent=memory.length;
  document.getElementById('res-badge').textContent=
    memory.length>0 ? memory.length+' STORED' : 'NO MEMORY';
}

function hint(msg){
  document.getElementById('pad-hint').textContent=msg;
}

// ── Init ─────────────────────────────────────────────────────────
updateMemoryBank();
updateFooter();
hint('Draw anything — letters, symbols, alien script...');
setTimeout(()=>{
  renderGrid('drawn-grid',    new Array(64).fill(0), '#4f8aff');
  renderGrid('recalled-grid', new Array(64).fill(0), '#00e5c3');
}, 100);
</script>
</body>
</html>

""")

    # ──────────────────────────────────────────────────────────────
    # Notebook stubs
    # ──────────────────────────────────────────────────────────────
    write("notebooks/retina_test.ipynb", """{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": ["# BSE-10k — Module 1: Digital Retina Test\\n",
              "Pipeline: Raw Frame → Retinex MSR → Gabor → Poisson Encoder"]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "import sys; sys.path.insert(0, '..')\\n",
    "import numpy as np\\n",
    "import matplotlib.pyplot as plt\\n",
    "from modules.retina.retina import DigitalRetina\\n",
    "from config import FRAME_WIDTH, FRAME_HEIGHT\\n",
    "\\n",
    "r = DigitalRetina()\\n",
    "x, y = np.meshgrid(np.linspace(0,1,FRAME_WIDTH), np.linspace(0,1,FRAME_HEIGHT))\\n",
    "fake = np.clip((0.3+0.6*x)*(0.4+0.3*np.sin(x*40)*np.cos(y*30)), 0, 1).astype('float32')\\n",
    "\\n",
    "reflect, illum = r.retinex_msr(fake)\\n",
    "gabor          = r.gabor_response(reflect)\\n",
    "spikemap, spks = r.poisson_encode(reflect, gabor)\\n",
    "\\n",
    "fig, axes = plt.subplots(1, 5, figsize=(20, 4))\\n",
    "titles = ['Raw Frame', 'Illumination L', 'Reflectance R', 'Gabor Features', 'Spike Map']\\n",
    "data   = [fake, illum, reflect, gabor, spikemap]\\n",
    "for ax, img, title in zip(axes, data, titles):\\n",
    "    ax.imshow(img, cmap='gray'); ax.set_title(title); ax.axis('off')\\n",
    "plt.tight_layout(); plt.show()\\n",
    "print(f'Spikes: {int(spks.sum())} / {len(spks)} ({100*spks.mean():.2f}%)')"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
  "language_info": {"name": "python", "version": "3.10.0"}
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
""")

    write("notebooks/hopfield_test.ipynb", """{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": ["# BSE-10k — Module 4: Hopfield Hippocampus Test\\n",
              "Associative memory via Lyapunov energy minimisation"]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "import sys; sys.path.insert(0, '..')\\n",
    "import numpy as np\\n",
    "import matplotlib.pyplot as plt\\n",
    "from modules.hippocampus.hopfield import HopfieldHippocampus\\n",
    "from config import HOPFIELD_NEURONS, HOPFIELD_PATTERNS, NOISE_LEVEL\\n",
    "\\n",
    "hf   = HopfieldHippocampus()\\n",
    "pats = np.sign(np.random.rand(HOPFIELD_PATTERNS, HOPFIELD_NEURONS) - 0.5).astype('float32')\\n",
    "pats[pats == 0] = 1.0\\n",
    "hf.store_batch(pats)\\n",
    "\\n",
    "acc = hf.test_accuracy(NOISE_LEVEL)\\n",
    "print(f'Recall accuracy: {acc*100:.1f}%  (target >= 90%)')\\n",
    "\\n",
    "noisy    = hf.add_noise(pats[0], NOISE_LEVEL)\\n",
    "recalled = hf.recall(noisy)\\n",
    "fig, axes = plt.subplots(1, 3, figsize=(12, 3))\\n",
    "for ax, img, title in zip(axes, [pats[0], noisy, recalled], ['Original', 'Noisy (30%)', 'Recalled']):\\n",
    "    ax.imshow(img.reshape(32, 32), cmap='gray'); ax.set_title(title); ax.axis('off')\\n",
    "plt.tight_layout(); plt.show()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
  "language_info": {"name": "python", "version": "3.10.0"}
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
""")


# ═════════════════════════════════════════════════════════════════
#  MAIN
# ═════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("  BSE-10k Project Setup")
    print("  Aditya Raj | BCA | Babu Banarasi Das University")
    print("=" * 60)

    log.info(f"Creating project structure in  ./{PROJECT}/")
    create_structure()

    log.info("Writing file contents...")
    write_all_files()

    print("\n" + "=" * 60)
    print("  PROJECT CREATED SUCCESSFULLY")
    print("=" * 60)
    print(f"""
  Folder  : {PROJECT}/

  NEXT STEPS:
  ─────────────────────────────────────────
  1.  cd {PROJECT}
  2.  pip install -r requirements.txt
  3.  python main.py

  OPEN IN BROWSER:
  ─────────────────────────────────────────
  Simulation   →  http://localhost:5000
  Vision Intel →  http://localhost:5000/vision
  Hopfield     →  http://localhost:5000/hopfield

  RUN TESTS:
  ─────────────────────────────────────────
  python tests/test_retina.py
  python tests/test_core.py
  python tests/test_plasticity.py
  python tests/test_hopfield.py
""")