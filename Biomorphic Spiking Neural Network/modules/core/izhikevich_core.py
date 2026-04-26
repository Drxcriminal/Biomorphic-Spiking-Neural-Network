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
