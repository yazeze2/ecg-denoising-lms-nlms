"""Check the preserved Git history and original files in an ordinary full clone."""

import hashlib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TIP = "e722167ca534ddf87c29bb8cf9b22b151c21630f"
TREE = "3dfbb846ab12f98ddee8486ae47c50cc4fe52b5f"
DIGESTS = {
    "LMS Alg": "9e784c863e72210de57af3e38454b2842eb3a2eb8911cc64ad2facf1cade8ce1",
    "NLMS": "340a19112499e3267e69f5989182fbc7b49e95fa3595379026147afd8a31469b",
    "README.md": "39e8aa7408b696f0212e4e58a7aa64be45e1bee8f5169027e1296813143d960a",
}


def git(*args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args], cwd=ROOT
    ).decode("ascii").strip()


def verify():
    # The tip identifies the entire parent chain, including the signed commits.
    if git("rev-parse", "refs/tags/original-2019^{commit}") != TIP:
        raise ValueError("original-2019 does not identify the original commit")
    if git("rev-list", "--count", TIP) != "8":
        raise ValueError("expected eight original commits; use a full clone")
    if git("merge-base", TIP, "HEAD") != TIP:
        raise ValueError("current branch does not descend from original-2019")
    if git("rev-parse", TIP + "^{tree}") != TREE or git("rev-parse", "HEAD:original") != TREE:
        raise ValueError("original/ must have the same Git tree as the 2019 snapshot")
    for name, expected in DIGESTS.items():
        contents = (ROOT / "original" / name).read_bytes()
        if hashlib.sha256(contents).hexdigest() != expected:
            raise ValueError(f"working copy differs from the original: {name}")
    print("OK: 8 original commits, matching tag, Git tree and 3 file checksums.")


if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"History check failed: {exc}")
