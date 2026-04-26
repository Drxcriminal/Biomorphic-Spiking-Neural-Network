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
