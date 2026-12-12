"""Gamma-Ray and GPR fusion prototypes and SFCW emulation utilities."""

from .fusion_demo import (
    compute_fusion_index,
    generate_gamma_spectrum,
    generate_gpr_ascan,
)
from .sfcw_emulator_demo import simulate_sfcw_sweep

__all__ = [
    "compute_fusion_index",
    "generate_gamma_spectrum",
    "generate_gpr_ascan",
    "simulate_sfcw_sweep",
]
