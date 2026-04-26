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
