# Reading the original MATLAB experiment

The [2019 snapshot](https://github.com/yazeze2/ecg-denoising-lms-nlms/tree/original-2019) contains two MATLAB scripts without file extensions and a [report](original/README.md). The files under `original/` preserve their names and bytes. The data exports and MATLAB environment were not part of the snapshot.

## What each script does

| | [LMS Alg](original/LMS%20Alg) | [NLMS](original/NLMS) |
| --- | --- | --- |
| Input | Noisy ECG | Same noisy ECG |
| Reference | First baseline wander, then the sum of muscle and electrode motion artifacts | Clean ECG |
| Filter length | 3 taps per stage | 4 taps |
| Passes over the same window | 100, then 500 | 1,000 |
| Output | Residual after the second stage | Prediction obtained as input minus residual |
| Logged curves | Log power of the component removed at each stage | Log power of the residual |

The report also discusses a noise-reference NLMS experiment and a clean-reference LMS comparison. Those configurations are absent from the surviving scripts. Their curves measure different quantities, and neither script calculates the SNR quoted in the report. The new Python example uses a single noise-reference design for both algorithms.

## Inputs

Both scripts load the first row of a numeric array from each of five MAT files. The expected window is MATLAB indices 111000 through 112799 inclusive. That is 1,800 samples, or five seconds at 360 samples per second. The report discusses a longer noisy interval. The scripts process only this excerpt.

| Expected export | Source record | Role |
| --- | --- | --- |
| `118m.mat` | [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/), 118 | Clean reference |
| `118e06m.mat` | [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/1.0.0/), 118e06 | Noisy input |
| `bwm.mat` | Noise Stress Test Database, bw | Baseline wander |
| `mam.mat` | Noise Stress Test Database, ma | Muscle artifact |
| `emm.mat` | Noise Stress Test Database, em | Electrode motion artifact |

PhysioNet documents that record 118e06 was generated with electrode motion noise from `em`. Its nominal 6 dB describes the database generation procedure. The scripts also load `bw` and `ma` as candidate references. That does not imply that all three were mixed into 118e06 or that the references are aligned with the injected noise.

## Running the archived code

1. Prepare a separate working directory in MATLAB with the five compatible MAT exports. Use one numeric signal matrix per file, with channels in rows, matching sample rates, a common time origin and adequate length. The three noise matrices must have compatible dimensions for addition. The exact scale and export settings of the original files are unknown.
2. Copy `original/LMS Alg` to `lms_original.m` and `original/NLMS` to `nlms_original.m` in that directory. Keep the archived files untouched.
3. Save any open work and start a fresh MATLAB session. Both scripts call `clear all`. From the working directory, run `lms_original` and `nlms_original` separately, saving any plots you need between runs.

The original scripts have been preserved without modification. The Python tests cover the synthetic demonstration only. Exact numerical replication would require the original data preparation and SNR calculation.
