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
