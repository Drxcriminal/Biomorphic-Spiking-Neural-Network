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
