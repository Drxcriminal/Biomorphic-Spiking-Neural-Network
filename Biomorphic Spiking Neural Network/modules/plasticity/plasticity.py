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
