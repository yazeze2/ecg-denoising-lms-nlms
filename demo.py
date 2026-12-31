"""Synthetic adaptive noise cancellation for teaching. No clinical data or use."""

from math import exp, log10, pi, sin
from random import Random

FS = 360  # samples per second
SECONDS = 12
WARMUP = 2 * FS
TAPS = 4
LMS_STEP = 0.025
NLMS_STEP = 0.02
EPSILON = 0.01


def synthetic_signals():
    """Return a clean template, a noisy measurement and an artifact reference."""
    rng = Random(2019)
    # Time from R peak (s), width (s), relative amplitude for P, Q, R, S and T.
    pulses = [
        (-0.18, 0.026, 0.12),
        (-0.04, 0.010, -0.15),
        (0.00, 0.013, 1.0),
        (0.04, 0.012, -0.25),
        (0.26, 0.045, 0.30),
    ]
    clean, mixture, reference = [], [], []
    drift_noise = prev = older = 0.0
    for i in range(SECONDS * FS):
        t = i / FS
        phase = (t % 0.83) - 0.30
        beat = sum(
            a * exp(-0.5 * ((phase - center) / width) ** 2)
            for center, width, a in pulses
        )
        # A slow oscillation and correlated fluctuations grow halfway through.
        drift_noise = 0.75 * drift_noise + 0.09 * (2 * rng.random() - 1)
        gain = 1.0 if t < SECONDS / 2 else 1.8
        ref = gain * (0.16 * sin(2 * pi * 0.31 * t) + drift_noise)
        # The reference reaches the measurement through a short unknown path.
        artifact = 0.9 * ref + 0.35 * prev - 0.2 * older
        clean.append(beat)
        reference.append(ref)
        mixture.append(beat + artifact + 0.02 * (2 * rng.random() - 1))
        older, prev = prev, ref
    return clean, mixture, reference


def cancel(mixture, reference, *, normalized):
    """Remove the estimated artifact in one causal pass with zero initial state."""
    if len(mixture) != len(reference):
        raise ValueError("measurement and reference lengths must match")
    weights = [0.0] * TAPS
    history = [0.0] * TAPS
    output = []
    for sample, ref in zip(mixture, reference):
        history = [ref] + history[:-1]
        predicted = sum(w * x for w, x in zip(weights, history))
        residual = sample - predicted
        output.append(residual)
        step = LMS_STEP
        if normalized:
            step = NLMS_STEP / (EPSILON + sum(x * x for x in history))
        for j, x in enumerate(history):
            weights[j] += step * residual * x
    return output


def snr_db(clean, estimate, start=WARMUP):
    """Score signal energy against squared error, excluding initial adaptation."""
    if len(clean) != len(estimate) or not 0 <= start < len(clean):
        raise ValueError("need matching signals and a nonempty scoring interval")
    energy = sum(x * x for x in clean[start:])
    error = sum((x - y) ** 2 for x, y in zip(clean[start:], estimate[start:]))
    if energy == 0.0:
        raise ValueError("SNR requires a nonzero clean signal")
    return 10 * log10(energy / error) if error else float("inf")


def run():
    """Return four aligned lists. The clean waveform is only used for scoring."""
    clean, mixture, reference = synthetic_signals()
    lms = cancel(mixture, reference, normalized=False)
    nlms = cancel(mixture, reference, normalized=True)
    return clean, mixture, lms, nlms


if __name__ == "__main__":
    clean, mixture, lms, nlms = run()
    print(f"Synthetic example | {FS} Hz | {TAPS} taps | scoring {WARMUP / FS:g}-{SECONDS} s")
    for name, signal in (("Input", mixture), ("LMS", lms), ("NLMS", nlms)):
        print(f"{name:5} SNR: {snr_db(clean, signal):6.2f} dB")
