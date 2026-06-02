from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.signal import welch


BANDS: dict[str, tuple[float, float]] = {
    "delta": (1.0, 4.0),
    "theta": (4.0, 8.0),
    "alpha": (8.0, 13.0),
    "beta": (13.0, 30.0),
    "gamma": (30.0, 45.0),
}


def extract_bandpower_features(
    epochs: np.ndarray,
    channel_names: list[str],
    sampling_rate: int,
) -> pd.DataFrame:
    rows: list[dict[str, float]] = []
    nperseg = min(sampling_rate * 2, epochs.shape[-1])

    for epoch in epochs:
        freqs, psd = welch(epoch, fs=sampling_rate, nperseg=nperseg, axis=-1)
        row: dict[str, float] = {}

        for ch_idx, channel in enumerate(channel_names):
            total_mask = (freqs >= 1.0) & (freqs <= 45.0)
            total_power = np.trapezoid(psd[ch_idx, total_mask], freqs[total_mask]) + 1e-12
            for band_name, (low, high) in BANDS.items():
                mask = (freqs >= low) & (freqs < high)
                power = np.trapezoid(psd[ch_idx, mask], freqs[mask])
                row[f"{channel}_{band_name}_relpower"] = float(power / total_power)

        row.update(_hemisphere_asymmetry(row, channel_names))
        row["global_theta_alpha"] = _band_average(row, channel_names, "theta") + _band_average(row, channel_names, "alpha")
        row["global_beta"] = _band_average(row, channel_names, "beta")
        row["fatigue_ratio"] = row["global_theta_alpha"] / (row["global_beta"] + 1e-12)
        rows.append(row)

    return pd.DataFrame(rows)


def _band_average(row: dict[str, float], channels: list[str], band: str) -> float:
    return float(np.mean([row[f"{channel}_{band}_relpower"] for channel in channels]))


def _hemisphere_asymmetry(row: dict[str, float], channels: list[str]) -> dict[str, float]:
    pairs = [("Fp1", "Fp2"), ("F3", "F4"), ("C3", "C4"), ("P3", "P4"), ("O1", "O2")]
    available = [(left, right) for left, right in pairs if left in channels and right in channels]
    features: dict[str, float] = {}

    for band in ("theta", "alpha", "beta"):
        values = []
        for left, right in available:
            left_value = row[f"{left}_{band}_relpower"]
            right_value = row[f"{right}_{band}_relpower"]
            values.append((right_value - left_value) / (right_value + left_value + 1e-12))
        features[f"lr_{band}_asymmetry"] = float(np.mean(values)) if values else 0.0

    return features
