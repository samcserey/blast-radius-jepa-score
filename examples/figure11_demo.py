"""Reproduces the Figure 11 shear-flow logic and the SD-adjusted J curve.

Run: python examples/figure11_demo.py
"""

from dual_residual import (
    blast_radius_penalty,
    combined_modulated_score,
    j_from_quality_values,
    sd_adjusted_jepa_score,
)


def main() -> None:
    print("--- Figure 11: Location vs Trend ---")
    location = blast_radius_penalty(1.0, "location")
    trend = blast_radius_penalty(1.0, "trend", n=4)
    print(f"Location (H=1): {location}")
    print(f"Trend    (H=4): {trend}  -> Trend costs {trend / location:.0f}x Location")

    print("\n--- J curve ---")
    for sd in (0.0, 0.10, 0.25, 0.50, 1.00, 2.00):
        print(f"SD {sd:.2f} -> J {sd_adjusted_jepa_score(sd):.2f}")

    print("\n--- Combined ---")
    views = [0.80, 0.85, 0.75, 0.90, 0.82]
    sd = j_from_quality_values(views)["sd"]
    result = combined_modulated_score(10.0, [0.8, 6.0], sd)
    print(f"SD={sd:.3f}  final={result['final_score']:.3f}")


if __name__ == "__main__":
    main()
