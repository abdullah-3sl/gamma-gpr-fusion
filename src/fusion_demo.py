"""
Lightweight prototype demonstrating synthetic Gamma-Ray spectral peak detection
fused with Ground Penetrating Radar (GPR) reflection anomaly scoring.
"""

import numpy as np


def generate_gamma_spectrum(channels: int = 256, seed: int = 42) -> np.ndarray:
    rng = np.random.default_rng(seed)
    energy = np.linspace(0, 3000, channels)  # keV range
    background = 120 * np.exp(-energy / 900.0) + rng.normal(0, 2.5, channels)
    # Simulated K-40 (~1460 keV) and U-series (~1764 keV) peaks
    k40_peak = 85 * np.exp(-0.5 * ((energy - 1460) / 35.0) ** 2)
    u_peak = 60 * np.exp(-0.5 * ((energy - 1764) / 40.0) ** 2)
    return np.clip(background + k40_peak + u_peak, 0, None)


def generate_gpr_ascan(samples: int = 256, seed: int = 42) -> np.ndarray:
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 50, samples)  # ns two-way travel time
    clutter = rng.normal(0, 0.08, samples)
    # Simulated subsurface layer reflection around 22 ns
    reflection = 0.95 * np.exp(-0.5 * ((t - 22.0) / 1.4) ** 2) * np.cos(2 * np.pi * 0.8 * t)
    return clutter + reflection


def compute_fusion_index(gamma_counts: np.ndarray, gpr_trace: np.ndarray) -> dict:
    gamma_score = float(np.clip((np.max(gamma_counts) - np.median(gamma_counts)) / 100.0, 0.0, 1.0))
    gpr_envelope = np.abs(gpr_trace)
    gpr_score = float(np.clip(np.max(gpr_envelope), 0.0, 1.0))
    fused_confidence = round(0.5 * gamma_score + 0.5 * gpr_score, 4)
    return {
        "gamma_anomaly_score": round(gamma_score, 4),
        "gpr_reflection_score": round(gpr_score, 4),
        "fused_confidence": fused_confidence,
    }


if __name__ == "__main__":
    spectrum = generate_gamma_spectrum()
    ascan = generate_gpr_ascan()
    result = compute_fusion_index(spectrum, ascan)
    print("Gamma + GPR Fusion Summary:", result)
