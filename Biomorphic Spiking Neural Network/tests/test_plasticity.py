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
