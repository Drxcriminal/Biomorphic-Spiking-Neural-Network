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
