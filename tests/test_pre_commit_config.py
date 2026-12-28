"""Hook revisions must be commit SHAs, not mutable tags.

pre-commit clones each hook repository at `rev` and executes its entry points.
A tag can be moved upstream, so a tag-pinned hook silently runs new code on a
developer machine; a 40-hex commit SHA cannot move. GitHub Actions in this
repository are pinned the same way.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".pre-commit-config.yaml"

_REV = re.compile(r"^\s*rev:\s*(\S+)", re.M)
_SHA = re.compile(r"[0-9a-f]{40}")


def test_hook_revs_are_commit_shas():
    revs = _REV.findall(CONFIG.read_text())
    assert revs, "no rev entries found in .pre-commit-config.yaml"
    floating = [rev for rev in revs if not _SHA.fullmatch(rev)]
    assert not floating, (
        f"pre-commit hook revs are not commit SHAs: {floating} — "
        "pin them (pre-commit autoupdate --freeze)"
    )
