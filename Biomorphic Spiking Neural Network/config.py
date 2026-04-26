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
