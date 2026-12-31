# ECG signal denoising with LMS and NLMS adaptive filters

**[Yohannes Azeze (@yazeze2)](https://github.com/yazeze2)** · [Original MATLAB report](original/README.md) · [Project history](HISTORY.md) · [Cite this project](CITATION.cff)

Which adaptive filter better preserves the shape of an electrocardiogram (ECG) when the signal is noisy? In my original MATLAB report, normalized least mean squares (NLMS) scored higher. In the synthetic example below, least mean squares (LMS) scored higher. The two experiments differ in their input data, references and tuning.

This repository preserves [my eight original commits from January 2019](https://github.com/yazeze2/ecg-denoising-lms-nlms/commits/original-2019/). You can [run the new Python comparison](#try-both-filters-on-the-same-signal) without downloading recordings or [check the original files against my academic archive](HISTORY.md).

## What the filters can learn

A filter can estimate interference if it has a second signal that tracks the noise. It subtracts that estimate from the recording and updates its weights after each sample. LMS uses a fixed step size. NLMS adjusts the step using the energy in the most recent reference samples.

The choice of reference matters. In the [original LMS script](original/LMS%20Alg), the reference represents noise, so the **residual** is the filtered signal. In the [original NLMS script](original/NLMS), the reference is a clean ECG, so the **prediction** is the filtered signal. Those setups ask the algorithms to solve different problems.

## Try both filters on the same signal

Run these commands from the repository root with Python 3.9 or later. The example uses only the standard library.

```sh
python demo.py
python -m unittest -v
```

![Synthetic ECG at 6 to 9 seconds. The orange input drifts away from the dashed clean template. The green LMS and blue NLMS outputs follow it more closely.](comparison.svg)

The [example](demo.py) generates 12 seconds of ECG-like pulses, adds drift and random fluctuations, and increases the interference at six seconds. Both filters get the same noisy signal and artifact reference. Neither filter sees the clean template. The template lets us measure the error afterwards.

| Signal | Signal-to-noise ratio | Gain over input |
| --- | ---: | ---: |
| Noisy input | −1.00 dB | — |
| LMS output | 9.66 dB | 10.66 dB |
| NLMS output | 7.67 dB | 8.68 dB |

Gains use unrounded scores. Both filters improved the signal in this simulation. LMS scored higher for these settings. Change the step sizes or noise pattern and the ordering can change.

<details>
<summary>How to reproduce the numbers and figure</summary>

The generator uses seed 2019 and samples at 360 Hz. Each filter starts from zero, uses four coefficients and makes one pass. The LMS step is 0.025. The NLMS step is 0.02 divided by the sum of 0.01 and the reference window’s squared values.

The first two seconds allow the filters to adapt. For the remaining ten seconds, SNR is `10 log10(sum(clean²) / sum((estimate − clean)²))`. The figure zooms in on three seconds of that interval. Run `python plot_demo.py` to regenerate it.

</details>

## Original MATLAB study

The [2019 report](original/README.md) recorded 3.90 dB for LMS and 4.23 dB for NLMS. These are historical figures. The saved scripts use different references and do not calculate those SNRs. The [MATLAB notes](MATLAB.md) explain the input files, sample window and limits of what can be reproduced.

The [original snapshot](https://github.com/yazeze2/ecg-denoising-lms-nlms/tree/original-2019) matches the three files in [my academic archive](https://github.com/yazeze2/old_projects/tree/26683a93044f977768bb17fd0232e3b1d3191f59/School_Projects/ECG_SIGNAL_Pre_Processing_Using_NLMS_LMS_Adaptive_Filters) byte for byte. Run `python verify_history.py` in a full clone to check the preserved history and files.

This is a signal processing study. The example uses synthetic data and has no clinical validation.
