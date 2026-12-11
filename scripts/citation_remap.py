#!/usr/bin/env python3
"""Remap scenario-suite citations after synthesis files were edited.

citation_drift_detector.py --fix only relocates quotes that still exist verbatim, and
--batch-requote re-quotes whatever now sits at the OLD line numbers. When the cited text
itself was edited and lines also moved, that points citations at the wrong passage.

This script maps each cited range from a base git revision to the working tree with a
line diff, so a citation keeps pointing at the same passage, then re-quotes it.

usage: python scripts/citation_remap.py [BASE_REV]     (default HEAD; add --check to only report)
Each citation's range and quote are taken from the base revision's suite (matched by scenario
id and position), so the script can be re-run after further edits. A citation that is new since
the base revision is left as written. A citation stops the run if any line in its range was deleted,
or was rewritten together with its neighbours into fewer lines.
Lines that were edited in place are re-quoted; the script cannot tell whether the edited passage
still supports the scenario, so re-read those.
It also rewrites the "Evidence:" line references in evaluation/scenario-suite-results.md from the suite.
"""
from __future__ import annotations

import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "evaluation" / "scenario-suite.json"
RESULTS = ROOT / "evaluation" / "scenario-suite-results.md"


def old_lines(rev: str, source: str) -> list[str]:
    out = subprocess.run(["git", "show", f"{rev}:{source}"], cwd=ROOT, capture_output=True, check=True)
    return out.stdout.decode("utf-8").splitlines()


def mapper(old: list[str], new: list[str]):
    ops = difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()

    def to_new(index: int, is_end: bool) -> int:
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= index < i2:
                if tag == "equal":
                    return j1 + (index - i1)
                if j1 == j2:
                    raise ValueError(f"cited line {index + 1} was deleted; re-cite this passage by hand")
                if j2 - j1 < i2 - i1:  # a rewrite into fewer lines: an edit cannot be told from a deletion
                    raise ValueError(f"cited lines {i1 + 1}-{i2} were rewritten into fewer lines; re-cite this passage by hand")
                return max(j1, j2 - 1) if is_end else j1
        raise IndexError(index)

    return to_new


def map_range(to_new, start: int, end: int) -> tuple[int, int]:
    """Map a 1-based inclusive range. Every line is mapped, so a deleted interior line also stops the run."""
    mapped = [to_new(k, k == end - 1) for k in range(start - 1, end)]
    return mapped[0] + 1, mapped[-1] + 1


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rev = args[0] if args else "HEAD"
    check = "--check" in sys.argv
    raw = SUITE.read_text(encoding="utf-8")
    suite = json.loads(raw)
    base_suite = json.loads("\n".join(old_lines(rev, "evaluation/scenario-suite.json")))
    base_ev = {(s["id"], i): ev for s in base_suite["scenarios"] for i, ev in enumerate(s["evidence"])}
    maps: dict[str, tuple] = {}
    changed = 0
    for scenario in suite["scenarios"]:
        for i, ev in enumerate(scenario["evidence"]):
            src = ev["source"]
            base = base_ev.get((scenario["id"], i))
            if base is None or base["source"] != src:
                continue  # citation added or re-sourced since the base revision: left as written
            if src not in maps:
                old, new = old_lines(rev, src), (ROOT / src).read_text(encoding="utf-8").splitlines()
                maps[src] = (old, new, mapper(old, new))
            old, new, to_new = maps[src]
            start, end = map(int, base["lines"].split("-"))
            old_text = "\n".join(old[start - 1:end])
            assert base["quote"] in old_text, f"{scenario['id']}/{ev['id']}: base citation does not match {rev}"
            n_start, n_end = map_range(to_new, start, end)
            new_text = "\n".join(new[n_start - 1:n_end])
            quote = new_text if (base["quote"] == old_text or base["quote"] not in new_text) else base["quote"]
            if (f"{n_start}-{n_end}", quote) != (ev["lines"], ev["quote"]):
                changed += 1
                ev["lines"], ev["quote"] = f"{n_start}-{n_end}", quote
    print(f"{changed} citation(s) remapped from {rev}")
    if not check and changed:
        SUITE.write_text(json.dumps(suite, indent=2, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    print(f"{sync_results(suite, write=not check)} evidence line(s) in the results document differ from the suite")
    return 0


def sync_results(suite: dict, write: bool) -> int:
    """Rewrite each recorded risk's Evidence line in the results document from the suite's citations."""
    text = RESULTS.read_bytes().decode("utf-8")
    changed = 0
    for scenario in suite["scenarios"]:
        start = text.index(f"## {scenario['id']} — ")
        end = text.find("\n## ", start + 1)
        end = len(text) if end == -1 else end
        ev = {e["id"]: e for e in scenario["evidence"]}
        wanted = ["**Evidence:** " + "; ".join(f"`{ev[r]['source']}:{ev[r]['lines']}`" for r in risk["evidence_refs"]) + "."
                  for risk in scenario["assessment"]["risks"]]
        found = re.findall(r"^\*\*Evidence:\*\* [^\r\n]*", text[start:end], flags=re.M)
        assert len(found) == len(wanted), f"{scenario['id']}: {len(found)} Evidence lines for {len(wanted)} recorded risks"
        changed += sum(a != b for a, b in zip(found, wanted))
        lines = iter(wanted)
        text = text[:start] + re.sub(r"^\*\*Evidence:\*\* [^\r\n]*", lambda _: next(lines), text[start:end], flags=re.M) + text[end:]
    if write and changed:
        RESULTS.write_bytes(text.encode("utf-8"))
    return changed


if __name__ == "__main__":
    raise SystemExit(main())
