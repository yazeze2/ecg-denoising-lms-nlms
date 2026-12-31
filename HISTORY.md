# Authorship and project history

[**Yohannes Azeze**](https://github.com/yazeze2) wrote the original MATLAB scripts and project report. The public history provides three ways to check that attribution.

## The original work

Both [LMS Alg](original/LMS%20Alg) and [NLMS](original/NLMS) begin with `%Yohannes Azeze` and `%12/05/18`. The date is reproduced exactly as written.

GitHub attributes [all eight commits](https://github.com/yazeze2/ecg-denoising-lms-nlms/commits/original-2019/) to [@yazeze2](https://github.com/yazeze2). They span 02:04 to 02:31 UTC on **13 January 2019** (the evening of 12 January in the recorded UTC−06:00 offset).

| Original commit | What changed |
| --- | --- |
| [c7a4c07](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/c7a4c0789b09eba6a7047a83d927472994bf1911) | Started the report |
| [7ba2cb3](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/7ba2cb39bdf934a54b8ca214fdaa858ff35591e7) | Added the methods, observations and conclusion |
| [5391459](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/53914592b53b8e6f315b818bd72fa7ec62804185) | Added the first eight figures and equations |
| [45f1fd9](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/45f1fd92371fefeef7b18ff8c9fa85aa7f1b09c5) | Edited the introduction and equation formatting |
| [b24433c](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/b24433c5603ee3592896dd74da521c8d001c88ee) | Added experimental plots and reformatted the references |
| [e256c90](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/e256c90eb80c96064c44ac787d2bb8b701f230e4) | Adjusted three figure links |
| [9b96048](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/9b96048d96e93721f96fbb7c3d179e5eb4fe8108) | Added LMS Alg |
| [e722167](https://github.com/yazeze2/ecg-denoising-lms-nlms/commit/e722167ca534ddf87c29bb8cf9b22b151c21630f) | Added NLMS and completed the snapshot |

## Two links to the 2023 archive

On 26 July 2023, the [first archive entry](https://github.com/yazeze2/old_projects/commit/f2691d65a21446da237343dd470b66527726c248) stored the ECG folder as a Git link. Its target is exactly the last commit above, `e722167ca534ddf87c29bb8cf9b22b151c21630f`.

The [next archive snapshot](https://github.com/yazeze2/old_projects/tree/26683a93044f977768bb17fd0232e3b1d3191f59/School_Projects/ECG_SIGNAL_Pre_Processing_Using_NLMS_LMS_Adaptive_Filters) stores the three files directly. The folder has the same Git tree ID as the 2019 project and today's `original/` directory, `3dfbb846ab12f98ddee8486ae47c50cc4fe52b5f`. That checks the file names, modes and contents together.

To inspect these two records in a clone of [old_projects](https://github.com/yazeze2/old_projects), run the following commands.

```sh
git ls-tree f2691d65a21446da237343dd470b66527726c248 -- School_Projects/ECG_SIGNAL_Pre_Processing_Using_NLMS_LMS_Adaptive_Filters
git ls-tree 26683a93044f977768bb17fd0232e3b1d3191f59 -- School_Projects/ECG_SIGNAL_Pre_Processing_Using_NLMS_LMS_Adaptive_Filters
```

## Restoration in 2026

The commit objects were recovered from a [surviving public snapshot](https://github.com/Tongsheng1999/ECG-SIGNAL-Pre-Processing-Using-NLMS-LMS-Adaptive-Filters/tree/e722167ca534ddf87c29bb8cf9b22b151c21630f) and checked against the two archive records. The original commit IDs, parents, timestamps and GitHub signatures are intact. The history establishes attribution and file continuity. It does not establish how a particular copy was created.

The tag [original-2019](https://github.com/yazeze2/ecg-denoising-lms-nlms/tree/original-2019) marks the last original commit. Later commits move the files into `original/` and add documentation, a synthetic example and tests. Images linked from the old report are external to the Git tree.

### Why the signature status differs

On 30 December 2026, GitHub credited all eight commits to [@yazeze2](https://github.com/yazeze2) in both repositories. GitHub was the committer. For each commit, the ID, signed content and signature matched exactly across the two copies.

GitHub's API reported `valid` for all eight signatures in the surviving copy and `expired_key` for all eight here. The latter means the signing key has expired. [GitHub stores verification records within each repository network](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification#the-verification-record-is-scoped-to-its-repository-network), so an earlier verification can persist in one network. Re-signing would change the original commit IDs.

For an example, compare the `author.login` and `commit.verification` fields for [the last commit here](https://api.github.com/repos/yazeze2/ecg-denoising-lms-nlms/commits/e722167ca534ddf87c29bb8cf9b22b151c21630f) and [the same commit in the surviving copy](https://api.github.com/repos/Tongsheng1999/ECG-SIGNAL-Pre-Processing-Using-NLMS-LMS-Adaptive-Filters/commits/e722167ca534ddf87c29bb8cf9b22b151c21630f).

### Check a full clone offline

```sh
git clone https://github.com/yazeze2/ecg-denoising-lms-nlms.git
cd ecg-denoising-lms-nlms
python verify_history.py
```

The script checks the tag, ancestry, Git tree and SHA-256 checksums of the three working files. It requires the Git history and tags. A source ZIP lacks that history. GitHub's commit pages above show account attribution and signature status separately.
