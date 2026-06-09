"""
Publication figures for the RPV repo.

matplotlib is an OPTIONAL dependency: the core engine, scorer, and reports run on
the standard library alone. This module is the only one that needs matplotlib, and
it degrades gracefully if it is not installed.

Figures:
  fig1_boundary.png    net resilience value by good (PV bands), the boundary
  fig2_crosscheck.png  unhedged exposure vs priority (the Section 4.6 cross-check)
  fig3_deployment.png  Section 5 deployment ranking by tier
"""
import os

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    AVAILABLE = True
except Exception:
    AVAILABLE = False

NAVY = "#1F3864"
STEEL = "#4472C4"
AMBER = "#C8902A"
GRAY = "#8C8C8C"
LIGHT = "#A6A6A6"

DECISION_COLOR = {"HEDGE (robust)": NAVY, "COLLECT DATA": AMBER, "TRADE": GRAY}
TIER_COLOR = {1: NAVY, 2: STEEL, 3: LIGHT}


def _style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color="#E6E6E6", linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)


def fig_boundary(data, path):
    rows = sorted(data["results"], key=lambda r: r["nrv"]["median"])
    names = [r["good"]["name"] for r in rows]
    med = [r["nrv"]["median"] / 1000.0 for r in rows]          # $B
    lo = [max(0.0, (r["nrv"]["median"] - r["nrv"]["p10"]) / 1000.0) for r in rows]
    hi = [max(0.0, (r["nrv"]["p90"] - r["nrv"]["median"]) / 1000.0) for r in rows]
    colors = [DECISION_COLOR.get(r["decision"], GRAY) for r in rows]

    fig, ax = plt.subplots(figsize=(9, 7))
    y = range(len(rows))
    ax.barh(list(y), med, xerr=[lo, hi], color=colors, zorder=3,
            error_kw={"ecolor": "#404040", "elinewidth": 0.8, "capsize": 2})
    ax.set_yticks(list(y))
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xscale("symlog", linthresh=1.0)
    ax.set_xlabel("Net resilience value, PV over 20 years ($B, symlog)", fontsize=9)
    ax.set_title("The resilience boundary: net value of the best hedge, by good",
                 fontsize=11, color=NAVY, weight="bold")
    ax.axvline(0, color="#404040", linewidth=1.0, zorder=2)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (NAVY, AMBER, GRAY)]
    ax.legend(handles, ["Hedge (robust)", "Collect data", "Trade"],
              fontsize=8, loc="lower right", frameon=False)
    _style(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_crosscheck(data, path):
    pts = [r for r in data["results"] if r["priority_score"] > 0]
    fig, ax = plt.subplots(figsize=(8, 6.5))
    for r in pts:
        x = r["exposure"]["median"] / 1000.0       # $B
        yv = r["priority_score"] / 1000.0          # $B
        c = DECISION_COLOR.get(r["decision"], GRAY)
        ax.scatter(x, yv, s=42, color=c, zorder=3, edgecolor="white", linewidth=0.5)
        ax.annotate(r["good"]["id"], (x, yv), fontsize=7, color="#333333",
                    xytext=(4, 3), textcoords="offset points")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Unhedged tail exposure, PV ($B, log)", fontsize=9)
    ax.set_ylabel("Priority score, confidence-weighted ($B, log)", fontsize=9)
    ax.set_title("Cross-check: exposure vs priority", fontsize=11, color=NAVY, weight="bold")
    handles = [plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=c, markersize=8)
               for c in (NAVY, AMBER)]
    ax.legend(handles, ["Hedge (robust)", "Collect data"], fontsize=8, loc="upper left", frameon=False)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(color="#E6E6E6", linewidth=0.8, zorder=0); ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_deployment(dres, dcfg, path):
    rows = sorted(dres, key=lambda r: r["median"])
    names = [r["domain"]["name"] for r in rows]
    med = [r["median"] for r in rows]
    lo = [max(0.0, r["median"] - r["p10"]) for r in rows]
    hi = [max(0.0, r["p90"] - r["median"]) for r in rows]
    colors = [TIER_COLOR.get(r["tier"], LIGHT) for r in rows]

    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    y = range(len(rows))
    ax.barh(list(y), med, xerr=[lo, hi], color=colors, zorder=3,
            error_kw={"ecolor": "#404040", "elinewidth": 0.8, "capsize": 2})
    ax.set_yticks(list(y)); ax.set_yticklabels(names, fontsize=8)
    for cut in (dcfg["tier1_cut"], dcfg["tier2_cut"]):
        ax.axvline(cut, color="#808080", linestyle="--", linewidth=0.8, zorder=2)
    ax.set_xlabel("Relative deployment score (top domain = 1.0)", fontsize=9)
    ax.set_title("Section 5 deployment ranking, by tier", fontsize=11, color=NAVY, weight="bold")
    handles = [plt.Rectangle((0, 0), 1, 1, color=TIER_COLOR[t]) for t in (1, 2, 3)]
    ax.legend(handles, ["Tier 1", "Tier 2", "Tier 3"], fontsize=8, loc="lower right", frameon=False)
    _style(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def generate_all(data, dres, dcfg, figdir):
    if not AVAILABLE:
        print("  matplotlib not installed; skipping figures (core outputs unaffected).")
        return []
    os.makedirs(figdir, exist_ok=True)
    made = []
    f1 = os.path.join(figdir, "fig1_boundary.png"); fig_boundary(data, f1); made.append(f1)
    f2 = os.path.join(figdir, "fig2_crosscheck.png"); fig_crosscheck(data, f2); made.append(f2)
    f3 = os.path.join(figdir, "fig3_deployment.png"); fig_deployment(dres, dcfg, f3); made.append(f3)
    print(f"  wrote {len(made)} figures to {figdir}")
    return made
