"""
Input validation for the RPV repo (hardening).

Each validator returns a list of human-readable issue strings. An empty list
means the input passed. Callers abort on a non-empty list so that a malformed
CSV fails loudly with a specific message rather than producing quiet nonsense.
"""

GOOD_BANDS = ["import_value_usd_m", "premium_pct", "entry_relief", "p_annual",
              "cascade_usd_m_yr", "ttr_years", "tts_years"]
UNIT_INTERVAL = {"entry_relief", "p_annual"}
CONFIDENCE = {"hard", "medium", "soft"}


def _num(row, col, issues, tag):
    try:
        return float(row[col])
    except (KeyError, ValueError, TypeError):
        issues.append(f"{tag}: column '{col}' missing or non-numeric (got {row.get(col)!r})")
        return None


def _band(row, base, issues, tag, lo=None, hi=None):
    vals = [_num(row, f"{base}_{lvl}", issues, tag) for lvl in ("low", "mode", "high")]
    if None in vals:
        return
    low, mode, high = vals
    if not (low <= mode <= high):
        issues.append(f"{tag}: band '{base}' not ordered low<=mode<=high ({low}, {mode}, {high})")
    if lo is not None and low < lo:
        issues.append(f"{tag}: band '{base}' low {low} below {lo}")
    if hi is not None and high > hi:
        issues.append(f"{tag}: band '{base}' high {high} above {hi}")


def validate_goods(rows):
    issues = []
    if not rows:
        return ["goods: no rows"]
    seen = set()
    for r in rows:
        gid = r.get("id", "?")
        tag = f"good {gid}"
        if gid in seen:
            issues.append(f"{tag}: duplicate id")
        seen.add(gid)
        if r.get("confidence", "").strip().lower() not in CONFIDENCE:
            issues.append(f"{tag}: confidence must be one of {sorted(CONFIDENCE)}")
        for b in GOOD_BANDS:
            _band(r, b, issues, tag,
                  lo=0.0, hi=1.0 if b in UNIT_INTERVAL else None)
    return issues


def validate_instruments(rows):
    issues = []
    names = {r.get("name", "").strip() for r in rows}
    for req in ("open_trade", "full_reshore"):
        if req not in names:
            issues.append(f"instruments: required instrument '{req}' missing")
    for r in rows:
        tag = f"instrument {r.get('name','?')}"
        for col, lo, hi in [("p_mult", 0, None), ("s_mult", 0, None), ("ttr_mult", 0, None),
                            ("tts_add_years", 0, None), ("premium_mult", 0, None),
                            ("exercise_cost_mult", 0, None)]:
            v = _num(r, col, issues, tag)
            if v is not None and v < lo:
                issues.append(f"{tag}: '{col}' = {v} below {lo}")
            if v is not None and hi is not None and v > hi:
                issues.append(f"{tag}: '{col}' = {v} above {hi}")
        if str(r.get("flexible", "")).strip().lower() not in ("true", "false", "1", "0", "yes", "no"):
            issues.append(f"{tag}: 'flexible' must be boolean-like")
    return issues


def validate_domains(rows):
    issues = []
    if not rows:
        return ["domains: no rows"]
    for r in rows:
        tag = f"domain {r.get('id','?')}"
        for b in ("budget_share", "supply_responsiveness", "incidence", "dependency_risk"):
            _band(r, b, issues, tag, lo=0.0, hi=1.0)
    return issues


def check(label, issues):
    """Print and raise on any issues."""
    if issues:
        print(f"  INPUT VALIDATION FAILED ({label}):")
        for i in issues:
            print(f"    - {i}")
        raise SystemExit(1)
    print(f"  input validation passed: {label}")
