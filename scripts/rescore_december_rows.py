#!/usr/bin/env python3
"""Stress re-score of the scenario suite against the worksheet's December deployment checks.

Read-only. Assumes every December row applies and no test has been run, so every YES on a control that a
December row names becomes PARTIAL, then recomputes each residual with the Appendix E formula.
Not a strict upper bound: the AGENCY-DEF-1 row can take a rating that rests wholly on an untested
enforcement point to NO. Run from the repo root: python scripts/rescore_december_rows.py
"""
import json
import math
import pathlib

# Controls named in the "December deployment checks" table of synthesis/assessment-template.md.
DECEMBER_CONTROLS = {
    "SC-DEF-1", "SC-DEF-2", "SC-DEF-3", "RELAY-DEF-1", "DOS-DEF-1", "SKILL-DEF-1", "MA-DEF-1", "MA-DEF-3",
    "DET-DEF-1", "DET-DEF-2", "DET-DEF-3", "MEM-DEF-1", "PI-DEF-1", "PI-DEF-2", "PI-DEF-3", "PI-DEF-4",
    "CUA-DEF-1", "AGENCY-DEF-1", "AGENCY-DEF-2", "DATA-DEF-1",
}


def tier(score):
    return "LOW" if score <= 6 else "MEDIUM" if score <= 12 else "HIGH" if score <= 18 else "CRITICAL"


def residual(base, mitigation, agency):
    # round() first: 20 * 0.7 * 1.5 is 21 in the worksheet, not 21.000000000000004
    return max(1, math.ceil(round(min(25, base * mitigation * agency), 6)))


def main():
    suite = json.loads(pathlib.Path("evaluation/scenario-suite.json").read_text(encoding="utf-8"))
    records = mismatches = all_primary_yes = 0
    moved = []
    for scenario in suite["scenarios"]:
        carried = int(scenario["id"].split("-")[1]) <= 39
        for risk in scenario["assessment"]["risks"]:
            records += 1
            m, a = float(risk["mitigation"]), float(risk["agency"])
            if residual(risk["base"], m, a) != risk["residual"] or tier(risk["residual"]) != risk["tier"]:
                mismatches += 1
            all_primary_yes += m == 0.3
            capped = {c for c, v in risk["controls"].items() if v["rating"] == "YES" and c in DECEMBER_CONTROLS}
            m2 = 0.7 if m == 0.3 and capped & set(risk["primary_controls"]) else m
            a2 = 1.5 if risk["agency_applies"] and a == 1.0 and "AGENCY-DEF-1" in capped else a
            new = residual(risk["base"], m2, a2)
            if new != risk["residual"]:
                moved.append((scenario["id"], carried, risk["residual"], risk["tier"], new, tier(new), sorted(capped)))
    assert mismatches == 0, f"{mismatches} stored residuals do not match the formula"
    print(f"risk records: {records}; stored residuals matching the formula: {records - mismatches}")
    print(f"records with every primary control at YES (mitigation 0.3): {all_primary_yes}")
    for sid, carried, old, old_tier, new, new_tier, capped in moved:
        print(f"  {sid}{'' if carried else ' (new in v1.13)'}: {old} {old_tier} -> {new} {new_tier}; controls capped: {', '.join(capped)}")
    for label, rows in (("all scenarios", moved), ("carried-over scenarios (SCN-01 to SCN-39)", [r for r in moved if r[1]])):
        print(f"{label}: {len(rows)} residuals move, {sum(r[3] != r[5] for r in rows)} tiers move")
    print("formula sweep, all primary controls YES -> one test pending -> AGENCY-DEF-1 also PARTIAL:")
    for base in (20, 15, 12, 8):
        steps = [residual(base, 0.3, 1.0), residual(base, 0.7, 1.0), residual(base, 0.7, 1.5)]
        print(f"  base {base}: " + " -> ".join(f"{s} {tier(s)}" for s in steps))


if __name__ == "__main__":
    main()
