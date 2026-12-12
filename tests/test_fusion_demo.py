import unittest
from src.fusion_demo import compute_fusion_index, generate_gamma_spectrum, generate_gpr_ascan
from src.sfcw_emulator_demo import simulate_sfcw_sweep


class TestFusionAndEmulator(unittest.TestCase):
    def test_fusion_index_range(self) -> None:
        spectrum = generate_gamma_spectrum()
        ascan = generate_gpr_ascan()
        summary = compute_fusion_index(spectrum, ascan)
        for key in ("gamma_anomaly_score", "gpr_reflection_score", "fused_confidence"):
            self.assertGreaterEqual(summary[key], 0.0)
            self.assertLessEqual(summary[key], 1.0)

    def test_emulator_peak_near_target(self) -> None:
        depths, mag = simulate_sfcw_sweep(target_depth_m=0.25)
        mask = (depths >= 0.08) & (depths <= 0.60)
        est = depths[mask][int(mag[mask].argmax())]
        self.assertAlmostEqual(est, 0.25, delta=0.03)


if __name__ == "__main__":
    unittest.main()
