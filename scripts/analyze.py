"""Pre-registered analysis: results/final/*.json -> results/summary.{json,md}, results/ratio.png.
Family P (primary, 9 formula-level comparisons, one Holm): wav vs logmul on log test nRMSE, TOST margin ln 1.10.
Prediction: additive formulas -> wav lower; multiplicative -> logmul lower; mixed -> no prediction.
Structure verdict (rule fixed in advance): 'supported' if the predicted arm is better by >= 10% with Holm p < 0.05 on all 3 formulas of the structure,
'mostly' on 2 of 3, otherwise 'not supported'.
Family S (secondary, 18 comparisons, one Holm): wav vs mlp and logmul vs mlp on every formula. Exploratory: structure-level geometric mean ratios with a seed bootstrap."""
import json, math
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
ALPHA = 0.05
MARGIN = math.log(1.10)
STRUCT = {"add1": "additive", "add2": "additive", "add3": "additive", "mul1": "multiplicative", "mul2": "multiplicative", "mul3": "multiplicative",
          "mix1": "mixed", "mix2": "mixed", "mix3": "mixed"}
TASKS = list(STRUCT)
PREDICT = {"additive": "wav", "multiplicative": "logmul", "mixed": None}


def load(task, arm, key="test_nrmse"):
    return np.array([json.loads(p.read_text(encoding="utf-8"))[key] for p in sorted((RES / "final").glob(f"{task}_{arm}_seed*.json"))])


def holm(ps):
    order = np.argsort(ps)
    adj = np.empty(len(ps))
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (len(ps) - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj


def compare(a, b):
    la, lb = np.log(a), np.log(b)
    na, nb = len(la), len(lb)
    va, vb = la.var(ddof=1), lb.var(ddof=1)
    diff = la.mean() - lb.mean()
    se = math.sqrt(va / na + vb / nb)
    df = se**4 / ((va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1))
    tc = stats.t.ppf(1 - ALPHA / 2, df)
    sp = math.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    p = 2 * stats.t.sf(abs(diff / se), df)
    p_tost = max(stats.t.sf((diff + MARGIN) / se, df), stats.t.cdf((diff - MARGIN) / se, df))
    return {"ratio": math.exp(diff), "ratio_ci95": [math.exp(diff - tc * se), math.exp(diff + tc * se)], "cohens_d": diff / sp,
            "p_raw": p, "p_tost": p_tost, "equivalent": bool(p_tost < ALPHA), "beyond_margin": bool(abs(diff) >= MARGIN)}


def verdict(r, tr, ba):
    if r["p_holm"] < ALPHA and r["beyond_margin"]:
        return f"{tr} better" if r["ratio"] < 1 else f"{ba} better"
    return "equivalent" if r["equivalent"] else "inconclusive"


def pair_rows(tr, ba):
    rows = []
    for t in TASKS:
        a, b = load(t, tr), load(t, ba)
        r = compare(a, b)
        r.update({"task": t, "structure": STRUCT[t], "arm_a": tr, "arm_b": ba, "median_a": float(np.median(a)), "median_b": float(np.median(b))})
        rows.append(r)
    return rows


def table(rows, tr, ba):
    lines = [f"| Formula | Structure | median nRMSE ({tr} / {ba}) | ratio {tr}/{ba} (95% CI) | Cohen's d (log) | p (Holm) | p (TOST) | Verdict |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        r["verdict"] = verdict(r, tr, ba)
        lines.append(f"| {r['task']} | {r['structure']} | {r['median_a']:.4f} / {r['median_b']:.4f} | {r['ratio']:.2f} [{r['ratio_ci95'][0]:.2f}, {r['ratio_ci95'][1]:.2f}] | "
                     f"{r['cohens_d']:+.2f} | {r['p_holm']:.4f} | {r['p_tost']:.4f} | {r['verdict']} |")
    return lines


def main():
    out = {}
    lines = ["# E000027 results"]
    P = pair_rows("wav", "logmul")
    for r, ph in zip(P, holm(np.array([r["p_raw"] for r in P]))):
        r["p_holm"] = float(ph)
    lines += ["", "## Family P (primary): `wav` vs `logmul` (test nRMSE ratio, Holm over 9)", ""] + table(P, "wav", "logmul")
    sv = {}
    lines += ["", "## Structure verdicts (pre-registered rule)", "", "| Structure | predicted better arm | formulas where it is better by >= 10% (Holm p < 0.05) | Verdict |", "|---|---|---|---|"]
    for s, pred in PREDICT.items():
        rs = [r for r in P if r["structure"] == s]
        if pred is None:
            n = None
            v = "no prediction (reported only)"
            wins = {"wav": sum(r["verdict"] == "wav better" for r in rs), "logmul": sum(r["verdict"] == "logmul better" for r in rs)}
            cell = f"wav {wins['wav']}, logmul {wins['logmul']}, other {3 - wins['wav'] - wins['logmul']}"
        else:
            n = sum(r["verdict"] == f"{pred} better" for r in rs)
            v = "supported" if n == 3 else ("mostly supported" if n == 2 else "not supported")
            cell = f"{n} of 3"
        sv[s] = {"predicted": pred, "n_formulas": n, "verdict": v}
        lines.append(f"| {s} | {pred or '—'} | {cell} | {v} |")
    out["family_P"] = P; out["structure_verdicts"] = sv
    S = pair_rows("wav", "mlp") + pair_rows("logmul", "mlp")
    for r, ph in zip(S, holm(np.array([r["p_raw"] for r in S]))):
        r["p_holm"] = float(ph)
    out["family_S"] = S
    for arm in ("wav", "logmul"):
        rows = [r for r in S if r["arm_a"] == arm]
        lines += ["", f"## Family S (secondary): `{arm}` vs `mlp` (Holm over 18 comparisons of both arms)", ""] + table(rows, arm, "mlp")
    # exploratory: structure-level geometric mean of ratios with a seed bootstrap
    rng = np.random.default_rng(20261222)
    lines += ["", "## Exploratory: structure-level geometric mean of the per-formula ratios (95% bootstrap CI over seeds, 4000 resamples)", "", "| Structure | wav/logmul | wav/mlp | logmul/mlp |", "|---|---|---|---|"]
    expl = {}
    for s in PREDICT:
        ts = [t for t in TASKS if STRUCT[t] == s]
        cells = []
        for a, b in (("wav", "logmul"), ("wav", "mlp"), ("logmul", "mlp")):
            la = {t: np.log(load(t, a)) for t in ts}; lb = {t: np.log(load(t, b)) for t in ts}
            est = float(np.mean([la[t].mean() - lb[t].mean() for t in ts]))
            boots = []
            for _ in range(4000):
                boots.append(np.mean([rng.choice(la[t], len(la[t])).mean() - rng.choice(lb[t], len(lb[t])).mean() for t in ts]))
            lo, hi = np.percentile(boots, [2.5, 97.5])
            cells.append(f"{math.exp(est):.2f} [{math.exp(lo):.2f}, {math.exp(hi):.2f}]")
            expl[f"{s}:{a}/{b}"] = {"ratio": math.exp(est), "ci95": [math.exp(lo), math.exp(hi)]}
        lines.append(f"| {s} | " + " | ".join(cells) + " |")
    out["exploratory_structure"] = expl
    lines += ["", "## Best arm per formula (lowest median test nRMSE)", "", "| Formula | structure | mlp | wav | logmul | best |", "|---|---|---|---|---|---|"]
    for t in TASKS:
        m = {a: float(np.median(load(t, a))) for a in ("mlp", "wav", "logmul")}
        lines.append(f"| {t} | {STRUCT[t]} | {m['mlp']:.4f} | {m['wav']:.4f} | {m['logmul']:.4f} | {min(m, key=m.get)} |")
    out["diverged"] = {a: int(sum(load(t, a, "diverged").sum() for t in TASKS)) for a in ("mlp", "wav", "logmul")}
    out["params"] = {t: {a: int(load(t, a, "params")[0]) for a in ("mlp", "wav", "logmul")} for t in TASKS}
    lines += ["", f"Diverged runs: {out['diverged']}. Seconds per run (mean): " + ", ".join(f"{a} {np.mean([load(t, a, 'train_seconds').mean() for t in TASKS]):.1f}" for a in ("mlp", "wav", "logmul"))]
    (RES / "summary.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    (RES / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.bar(range(len(P)), [r["ratio"] for r in P], color=["C0"] * 3 + ["C1"] * 3 + ["C2"] * 3)
    ax.set_xticks(range(len(P))); ax.set_xticklabels([r["task"] for r in P], fontsize=8)
    ax.axhline(1, color="k", lw=0.8); ax.set_yscale("log"); ax.set_ylabel("test nRMSE ratio, wav / logmul")
    fig.tight_layout(); fig.savefig(RES / "ratio.png", dpi=150)


if __name__ == "__main__":
    main()
