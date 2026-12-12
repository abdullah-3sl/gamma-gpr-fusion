"""Standalone SFCW sweep and Hann-windowed IFFT A-scan demo."""

import numpy as np


def simulate_sfcw_sweep(
    f_start_hz: float = 500e6,
    f_step_hz: float = 20e6,
    n_steps: int = 126,
    eps_r: float = 4.0,
    target_depth_m: float = 0.25,
    noise_std: float = 0.02,
    seed: int = 7,
) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    c = 3e8
    v = c / np.sqrt(eps_r)
    freqs = f_start_hz + np.arange(n_steps) * f_step_hz

    tau_surface = 2 * 0.05 / c
    tau_target = 2 * target_depth_m / v

    # Shared random LO phase cancels in H = E / R
    lo_phase = rng.uniform(-np.pi, np.pi, size=n_steps)
    ref = np.exp(1j * lo_phase)
    echo = (
        0.8 * np.exp(-1j * 2 * np.pi * freqs * tau_surface)
        + 0.45 * np.exp(-1j * 2 * np.pi * freqs * tau_target)
    ) * np.exp(1j * lo_phase)
    echo += (rng.normal(0, noise_std, n_steps) + 1j * rng.normal(0, noise_std, n_steps))

    h_norm = echo / ref
    window = np.hanning(n_steps)
    n_fft = 2048
    profile = np.abs(np.fft.ifft(h_norm * window, n=n_fft))

    dt = 1.0 / (n_fft * f_step_hz)
    depths_m = (np.arange(n_fft) * dt) * v / 2.0
    return depths_m, profile


if __name__ == "__main__":
    depths, mag = simulate_sfcw_sweep()
    mask = (depths >= 0.08) & (depths <= 0.60)
    peak_depth = depths[mask][int(np.argmax(mag[mask]))]
    print(f"Peak target depth estimate: {peak_depth:.3f} m (expected ~0.250 m)")
