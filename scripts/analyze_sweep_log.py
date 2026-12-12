"""Summarize JSON step logs from an SFCW hardware sweep."""

import argparse
import json
from pathlib import Path
import statistics


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze SFCW sweep step log JSON.")
    parser.add_argument("log_path", type=Path, help="Path to JSON list of step dicts.")
    args = parser.parse_args()

    rows = json.loads(args.log_path.read_text(encoding="utf-8"))
    valid = [r for r in rows if r.get("valid", True)]
    failed_freqs = [r.get("freq_mhz") for r in rows if not r.get("valid", True)]
    snrs = [r["snr_db"] for r in valid if "snr_db" in r]
    refs = [r["ref_dbfs"] for r in valid if "ref_dbfs" in r]

    print(f"Valid steps: {len(valid)}/{len(rows)}")
    if failed_freqs:
        print(f"Failed frequencies (MHz): {failed_freqs}")
    if snrs:
        print(f"Median SNR: {statistics.median(snrs):.2f} dB")
    if refs:
        print(f"Median ref level: {statistics.median(refs):.2f} dBFS")


if __name__ == "__main__":
    main()
