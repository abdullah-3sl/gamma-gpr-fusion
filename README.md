# Gamma-Ray & GPR Multi-Sensor Fusion (`gamma-gpr-fusion`)

Open-source engineering workspace for **Integrated Ground-Penetrating Radar (GPR) and Gamma Spectrometry for Underground Mapping** (Senior Design Project — SDP1 Interim baseline & SDP2 roadmap).

## Overview
Radiometric gamma-ray surveys over sand-covered granite suffer from strong overburden attenuation (e.g., ~5.4 cm half-value thickness for 609 keV in dry quartz sand at ρ = 1.6 g/cm³), which can mask uranium-bearing anomalies or distort element ratios. This project pairs a low-cost **Stepped-Frequency Continuous-Wave (SFCW) GPR** on a **USRP B210** (B210-compatible Kintex-7 board) with a planned gamma-ray spectrometer to estimate dry-sand thickness and support overburden correction.

## Current Status (SDP1 Baseline)
- **Waveform & Band:** 500–3000 MHz, 126 steps × 20 MHz, 200 kHz IF tone, lock-in detection, second RX channel as phase reference (`H = E / R`).
- **Simulation & Emulator:** Phase repeatability improved from `133.3°` (raw echo) to `0.15°` (normalized); three targets localized within `1 cm` after F-K migration.
- **3D Mapping Validation:** Processed 24 crossing profiles (5,432 traces) from public dataset `GPRbase DS038`, identifying a poorly filled zone (`0.25–0.83 m`).
- **First Hardware Sweep (26 Oct 2026):** 112/126 valid steps (89%); identified low reference median (`-54 dBFS`) and 26 s cumulative tag-timeout overhead.
- **Automated Checks:** 39 project unit/integration tests passing in the SDP1 codebase.

## Repository Layout
- `docs/hardware-notes.md` — First USRP B210 sweep diagnostics and root causes.
- `docs/sdp2-plan.md` — 14-week execution roadmap, hardware/sandbox targets, and cost estimates.
- `flowgraphs/` — GNU Radio 3.10 flowgraph documentation and notes.
- `src/fusion_demo.py` — Lightweight synthetic Gamma + GPR anomaly scoring prototype.
- `src/sfcw_emulator_demo.py` — Standalone SFCW sweep + IFFT A-scan demo (no USRP hardware required).
- `scripts/analyze_sweep_log.py` — CLI helper to summarize step-level SNR, reference levels, and failed bands.
- `tests/test_fusion_demo.py` — Basic verification tests.

## Quick Start
```bash
python -m src.fusion_demo
python -m src.sfcw_emulator_demo
python -m unittest discover -s tests
