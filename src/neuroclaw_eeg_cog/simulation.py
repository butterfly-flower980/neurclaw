from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class EEGSimulationConfig:
    sampling_rate: int = 128
    epoch_seconds: int = 4
    n_epochs_per_class: int = 90
    random_state: int = 42
    label_noise: float = 0.06
    channels: tuple[str, ...] = (
        "Fp1",
        "Fp2",
        "F3",
        "F4",
        "C3",
        "C4",
        "P3",
        "P4",
        "O1",
        "O2",
    )


def simulate_cognitive_state_eeg(
    config: EEGSimulationConfig,
) -> tuple[np.ndarray, np.ndarray, list[str], int]:
    """Generate a compact EEG-like dataset for alert/fatigued state decoding.

    The synthetic signal is intentionally simple but neurophysiology-inspired:
    fatigued epochs have stronger theta/alpha activity and weaker beta activity,
    especially over frontal and posterior channels.
    """

    rng = np.random.default_rng(config.random_state)
    n_channels = len(config.channels)
    n_samples = config.sampling_rate * config.epoch_seconds
    time = np.arange(n_samples) / config.sampling_rate

    data: list[np.ndarray] = []
    labels: list[int] = []

    channel_weights = np.linspace(0.85, 1.15, n_channels)
    frontal_boost = np.array([1.3 if name.startswith(("Fp", "F")) else 1.0 for name in config.channels])
    posterior_boost = np.array([1.25 if name.startswith(("P", "O")) else 1.0 for name in config.channels])

    for label in (0, 1):
        for _ in range(config.n_epochs_per_class):
            epoch = np.zeros((n_channels, n_samples), dtype=float)
            subject_shift = rng.normal(1.0, 0.16)
            fatigue_strength = rng.normal(1.0, 0.24)
            alertness_leak = rng.uniform(0.0, 0.32)
            for ch in range(n_channels):
                phase = rng.uniform(0, 2 * np.pi, size=4)
                noise = rng.normal(0, 0.9, size=n_samples)

                if label == 0:
                    theta_amp = (0.68 + 0.25 * alertness_leak) * channel_weights[ch] * subject_shift
                    alpha_amp = (0.82 + 0.22 * alertness_leak) * channel_weights[ch] * subject_shift
                    beta_amp = (1.02 - 0.16 * alertness_leak) * channel_weights[ch] * subject_shift
                    gamma_amp = 0.30
                else:
                    theta_amp = (0.88 + 0.12 * fatigue_strength) * frontal_boost[ch] * channel_weights[ch]
                    alpha_amp = (0.94 + 0.12 * fatigue_strength) * posterior_boost[ch] * channel_weights[ch]
                    beta_amp = (0.84 + 0.10 * (1.0 - fatigue_strength)) * channel_weights[ch] * subject_shift
                    gamma_amp = 0.22

                signal = (
                    theta_amp * np.sin(2 * np.pi * rng.uniform(4.5, 7.0) * time + phase[0])
                    + alpha_amp * np.sin(2 * np.pi * rng.uniform(8.0, 11.5) * time + phase[1])
                    + beta_amp * np.sin(2 * np.pi * rng.uniform(15.0, 25.0) * time + phase[2])
                    + gamma_amp * np.sin(2 * np.pi * rng.uniform(32.0, 42.0) * time + phase[3])
                    + noise
                )
                drift = rng.normal(0, 0.05) * np.sin(2 * np.pi * 0.3 * time)
                epoch[ch] = signal + drift

            data.append(epoch)
            labels.append(label)

    x = np.stack(data)
    y = np.array(labels)
    noisy_count = int(round(len(y) * config.label_noise))
    if noisy_count:
        noisy_indices = rng.choice(len(y), size=noisy_count, replace=False)
        y[noisy_indices] = 1 - y[noisy_indices]
    order = rng.permutation(len(y))
    return x[order], y[order], list(config.channels), config.sampling_rate
