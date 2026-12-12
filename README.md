# Gamma-Ray & GPR Multi-Sensor Fusion Pipeline

An engineering simulation and signal-processing repository exploring the fusion of **Gamma-Ray spectroscopy** (radiometric anomalies such as Potassium/Uranium signatures) and **Ground Penetrating Radar (GPR)** subsurface reflections.

## Overview
Single-sensor subsurface surveys often suffer from ambiguity: GPR detects structural/dielectric boundaries (e.g., granite layers or voids) without radiometric context, while Gamma-Ray detectors identify spectral energy peaks without precise depth localization. This project provides lightweight simulation and feature-level fusion utilities to combine both modalities.

## Repository Structure
- `src/fusion_demo.py` — Synthetic signal generation, noise filtering, and basic confidence-weighted fusion example.
- `docs/` — Signal modeling notes, SDR/GNU Radio workflow references, and experimental methodology.

## Tools & Stack
- **Languages:** Python (NumPy, SciPy, Matplotlib), MATLAB
- **RF & Hardware Prototyping:** GNU Radio, USRP B210, HackRF One

## Roadmap
- [x] Initial synthetic Gamma-Ray spectrum & GPR A-scan generator
- [x] Basic normalized feature fusion prototype
- [ ] Add SNR sensitivity benchmarks and visualization plots
- [ ] Export GNU Radio companion flowgraph templates

## License
Released under the MIT License.
