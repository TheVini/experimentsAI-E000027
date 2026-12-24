# E000027-r2 — Wavelet-KAN vs log-domain layer vs MLP, by the structure of the formula, revised version

<!-- BEGIN:index-row (copied from the index of the experimentsAI project) -->
This repository is one experiment of the [experimentsAI](https://github.com/TheVini/experimentsAI-core-public) project; its entry in the project index:

| Field | Value |
|---|---|
| Experiment | E000027 |
| Techniques | Wav-KAN, log-domain multiplicative layer, product units, formula structure |
| References | [1], [2], [3], [4], [5], [6] |
| Pros / cons | + Formula structure predicts the winner among Wav-KAN and the log-domain network in both protocols (multiplicative 3 of 3 for the log-domain network, additive 2-3 of 3 for the Wav-KAN); The log-domain network is the best arm on all six multiplicative and mixed formulas and cheaper than the Wav-KAN (25 s against 64 s per run); Wav-KAN keeps a clear advantage on additive formulas (0.23x the log-domain error on add3) / − The additive advantage is weaker than in version 1: add2 is inconclusive and add1 is 0.70x instead of 0.52x; The MLP beats the Wav-KAN on four of nine formulas (the three multiplicative ones are two of them) and the log-domain network loses to the MLP on add3; All nine formulas are noise-free, closed form and chosen by the author, with a positive domain that favors the log layer; nothing here transfers to noisy or real data (E000012, E000019) |
| Potential benefits | A rule of thumb for choosing between a wavelet-KAN and a log-domain layer from the structure of a known formula; a test bed for equation-structure-aware layers |
| Processing time | 11:24:23 |
| Conclusion | Version 1 is replicated under the stricter protocol (independent tuning draws, 3 tuning seeds, a new data sample for every final seed): the structure of the formula still predicts the winner. On multiplicative formulas the log-domain network beats the Wav-KAN on 3 of 3 (ratio 1.9-2.6x in the Wav-KAN's error), on additive formulas the Wav-KAN wins on 2 of 3 (0.23x, 0.70x) and is inconclusive on the third (0.85x, CI [0.69, 1.04]); 8 of the 9 per-formula verdicts agree with version 1. The log-domain network also wins on all three mixed formulas; the plain MLP is best on none but beats the Wav-KAN on four of nine formulas |
| Concluded on | 2026-12-24 |
| Fields that may benefit | scientific machine learning, symbolic regression |
| Relevance at conclusion | 2.85 † |
| Relevance at last commit | 2.85 |
| DOI (Zenodo) | [10.5281/zenodo.25605861](https://doi.org/10.5281/zenodo.25605861) (all versions); v1.0.0: [10.5281/zenodo.25605862](https://doi.org/10.5281/zenodo.25605862) |
| Hugging Face dataset | [Vigomba/experimentsAI-E000027](https://huggingface.co/datasets/Vigomba/experimentsAI-E000027) |
<!-- END:index-row -->

Author: Vinicius Gomes de Barros ([ORCID 0009-0008-5124-9603](https://orcid.org/0009-0008-5124-9603), [LinkedIn](https://www.linkedin.com/in/vinicius-g-9364885a/)).

> This is revision 2 of the experiment (`E000027-r2`): it was rerun with a revised protocol (independent tuning draws per arm, tuning as long as the final stage, a replication criterion fixed before the first run). The first version was never published in a public repository.

Browse all published experiments on the Hugging Face Space: [Vigomba/experimentsAI](https://huggingface.co/spaces/Vigomba/experimentsAI).

Status: **concluded** · Concluded on: 2026-12-24 · ERS at conclusion: 2.85 · ERS at last commit: 2.85 · Total processing time: 11:24:22 (sum of all run durations in `logs/runs.jsonl`, smoke tests included) · Revised version (r2) of E000027, whose results stay unchanged as version 1 · Plan pre-registered by commit `14187aa` (pushed to `origin/exp/E000027-r2` before the first tuning or final run).

## Why this revision exists

Version 1 (E000027) stays unchanged. The critical review of 2026-12-22 (`docs/rigor-checklist.md`) found that the nine formulas were designed by the author who wrote the hypothesis, that the targets are noise-free with a positive domain that favors the log layer, and that there is one sample per formula with the 10 seeds varying only the initialization. This revision keeps the nine formulas, the three arms and the hypotheses, and changes what can be changed: **independent** draws per (task, arm), **3 tuning seeds** per trial (score = mean validation nRMSE) and **new data for every final seed** (a new sample of every formula, data seed = 100 + seed), so the intervals include sampling of the data. The formulas stay author-designed and noise-free, and this limit remains in the scope of the conclusion.

**Replication criterion (decided now):** version 1 is *replicated* if the structure verdicts of the primary family (additive: Wav-KAN better; multiplicative: log-domain better) are both "supported" (3 of 3 formulas each) or at least "mostly supported" (2 of 3) and in the same direction as v1, and at least 7 of the 9 per-formula verdicts agree with v1; otherwise *not replicated*. v1: additive 3 of 3 supported, multiplicative 3 of 3 supported.

## 1. Intention and hypothesis

E000012 found that a Wav-KAN beats a parameter-matched MLP on three closed-form physics formulas and loses on Coulomb's law (a product of inputs); E000019 found that a log-domain multiplicative first layer helps on closed-form multiplicative formulas. Both used four hand-picked formulas, so "structure" was confounded with the particular formula. The additive KAN is known to represent products poorly [1, 3], and product units are built for them [2, 4]. We test the structural claim directly on a designed set: nine noise-free formulas, three that are sums of univariate functions, three that are products of powers, and three that are neither.

- **H1 (primary family P: `wav` vs `logmul` on each of the 9 formulas, one Holm over 9; two-sided, margin 10% on log test nRMSE):** on additive formulas the Wav-KAN has lower error than the log-domain network, on multiplicative formulas the log-domain network has lower error than the Wav-KAN, and mixed formulas carry no prediction.
- **Structure verdict, rule fixed in advance:** a structure is "supported" if the predicted arm is better by at least 10% with Holm p < 0.05 on all 3 of its formulas, "mostly supported" on 2 of 3, otherwise "not supported".
- **H0 (equivalence version):** a difference beyond ±10% is rejected only if TOST at α = 0.05 shows equivalence; otherwise "inconclusive".
- **Secondary family S (18 comparisons, one Holm):** `wav` vs `mlp` and `logmul` vs `mlp` on each formula.
- **Exploratory (no correction):** structure-level geometric-mean ratios with a seed bootstrap, the best arm per formula, seconds per run.
- **Pre-registered on 2026-12-23** by the commit named in `experiment.yaml` (`hypothesis.preregistered_commit`), pushed to `origin/exp/E000027-r2` before any tuning or final run (a smoke test may precede it; logged and counted; results unused).

## 2. Methodology

### 2.1 Tasks (nine formulas, noise free; 5 000 / 1 000 / 5 000 train / validation / test points; data seed 777 for tuning; 100 + final seed for each final run, so every final seed has its own sample)
Inputs are drawn uniformly in [0.5, 2] and fed to the network scaled to [-1, 1]; the target is standardized with train statistics (`src/data.py`).
- **Additive:** `add1` = sin(3a) + b² + exp(c); `add2` = tanh(3(a − 1.2)) + ln b + c³; `add3` = sin(4a) + cos(3b) + c² + √d.
- **Multiplicative:** `mul1` = a·b/c²; `mul2` = a^1.5 · b^−0.5 · c; `mul3` = a·b·c/d.
- **Mixed:** `mix1` = (a + b)·c; `mix2` = a·b + c·d; `mix3` = (a + b)/(c + d).

### 2.2 Arms (parameter-matched, about 4.5k parameters)
`mlp`: Dense(d,64)+SiLU → Dense(64,64)+SiLU → Linear(64,1). `wav`: two Wav-KAN layers (Mexican-hat wavelet per edge, as E000012), width chosen to match the MLP's parameter count. `logmul`: 64 log-domain multiplicative units (as E000019: exp of a linear map of the log of a softplus-positive input, clamped exponent, non-affine BatchNorm) → Dense(64,64)+SiLU → Linear(64,1).

### 2.3 Training and tuning
Full-batch AdamW, cosine schedule to zero, 1 500 steps, fp32. **Equal budget:** 12 random-search trials per (task, arm) with **independent** draws (own random stream per task and arm) (lr log-U[1e-3, 3e-2], weight decay log-U[1e-6, 1e-2], init multiplier log-U[0.1, 3]); each trial trained with 3 tuning seeds (1000, 1001, 1002) on the tuning data and scored by the mean validation nRMSE; selection by that score. Final: 10 seeds (0-9) per (task, arm) with the best config, each seed on its own newly drawn sample of the formula. Diverged runs are scored at nRMSE 10 and counted; nothing is discarded.

### 2.4 Metrics
**Primary (one):** test nRMSE (RMSE of the standardized target), analysed as log nRMSE. **Secondary:** seconds per run (eager PyTorch; not interpreted), divergences.

### 2.5 Statistics
Welch two-sample t-test on log nRMSE, 95% CI on the geometric ratio, Cohen's d (pooled SD on the log scale), Holm within each family, TOST margin ±ln 1.10. Verdict rule: Holm p < 0.05 and |ln ratio| ≥ ln 1.10 → "X better"; TOST p < 0.05 → "equivalent"; otherwise "inconclusive". The structure verdict is defined in section 1.

### 2.6 Reproduce
```bash
cd experiments/E000027-r2-additive-vs-multiplicative
uv sync --frozen && bash scripts/reproduce.sh
```

### 2.7 Environment
Windows 11 26H2 (build 26300.10253); WSL2 2.4.11.0, kernel 5.15.167.4-microsoft-standard-WSL2; Ubuntu 24.04.1 LTS; NVIDIA driver 621.01; RTX 3060 12 GB; uv; Python 3.12 (managed); torch as in `uv.lock`. Not bit-deterministic.

## 3. Results

Test nRMSE, 10 seeds per arm, each final seed on its own data sample, 12 independent tuning trials per arm with 3 tuning seeds, no diverged runs (mlp 0, wav 0, logmul 0). Ratios below 1 mean the first arm is better. Seconds per run: mlp 11.4, wav 63.7, logmul 24.6.

### 3.1 Main result (primary family and pre-registered structure verdicts)

## Family P (primary): `wav` vs `logmul` (test nRMSE ratio, Holm over 9)

| Formula | Structure | median nRMSE (wav / logmul) | ratio wav/logmul (95% CI) | Cohen's d (log) | p (Holm) | p (TOST) | Verdict |
|---|---|---|---|---|---|---|---|
| add1 | additive | 0.0023 / 0.0033 | 0.70 [0.64, 0.78] | -3.27 | 0.0000 | 1.0000 | wav better |
| add2 | additive | 0.0041 / 0.0043 | 0.85 [0.69, 1.04] | -0.80 | 0.0972 | 0.7732 | inconclusive |
| add3 | additive | 0.0021 / 0.0099 | 0.23 [0.20, 0.27] | -9.73 | 0.0000 | 1.0000 | wav better |
| mul1 | multiplicative | 0.0134 / 0.0049 | 2.60 [2.20, 3.06] | +5.53 | 0.0000 | 1.0000 | logmul better |
| mul2 | multiplicative | 0.0066 / 0.0036 | 1.88 [1.68, 2.10] | +5.43 | 0.0000 | 1.0000 | logmul better |
| mul3 | multiplicative | 0.0182 / 0.0067 | 2.62 [2.37, 2.90] | +9.01 | 0.0000 | 1.0000 | logmul better |
| mix1 | mixed | 0.0044 / 0.0028 | 1.55 [1.36, 1.76] | +3.24 | 0.0000 | 1.0000 | logmul better |
| mix2 | mixed | 0.0052 / 0.0037 | 1.37 [1.21, 1.55] | +2.52 | 0.0002 | 0.9990 | logmul better |
| mix3 | mixed | 0.0097 / 0.0039 | 2.43 [2.15, 2.74] | +6.88 | 0.0000 | 1.0000 | logmul better |

## Structure verdicts (pre-registered rule)

| Structure | predicted better arm | formulas where it is better by >= 10% (Holm p < 0.05) | Verdict |
|---|---|---|---|
| additive | wav | 2 of 3 | mostly supported |
| multiplicative | logmul | 3 of 3 | supported |
| mixed | — | wav 0, logmul 3, other 0 | no prediction (reported only) |

Replication check (pre-registered): additive structure "mostly supported" (2 of 3), multiplicative "supported" (3 of 3), both in the direction of version 1, and 8 of the 9 per-formula verdicts agree with version 1 (add2 differs: inconclusive here, "wav better" in v1) so the criterion "at least 2 of 3 on both structures and at least 7 of 9 verdicts agree" is met: **replicated**.

Wav-KAN / log-domain ratio of the median test nRMSE, version 1 against this revision:

| Formula | v1 ratio | r2 ratio | verdict agrees |
|---|---|---|---|
| add1 | 0.52 | 0.70 | yes |
| add2 | 0.53 | 0.85 | no (r2 inconclusive) |
| add3 | 0.24 | 0.23 | yes |
| mul1 | 1.75 | 2.60 | yes |
| mul2 | 1.39 | 1.88 | yes |
| mul3 | 2.80 | 2.62 | yes |
| mix1 | 1.68 | 1.55 | yes |
| mix2 | 1.21 | 1.37 | yes |
| mix3 | 2.30 | 2.43 | yes |

### 3.2 Exploratory and secondary families (labelled as such)

## Family S (secondary): `wav` vs `mlp` (Holm over 18 comparisons of both arms)

| Formula | Structure | median nRMSE (wav / mlp) | ratio wav/mlp (95% CI) | Cohen's d (log) | p (Holm) | p (TOST) | Verdict |
|---|---|---|---|---|---|---|---|
| add1 | additive | 0.0023 / 0.0045 | 0.51 [0.43, 0.59] | -4.24 | 0.0000 | 1.0000 | wav better |
| add2 | additive | 0.0041 / 0.0062 | 0.63 [0.55, 0.71] | -3.43 | 0.0000 | 1.0000 | wav better |
| add3 | additive | 0.0021 / 0.0079 | 0.28 [0.25, 0.32] | -9.56 | 0.0000 | 1.0000 | wav better |
| mul1 | multiplicative | 0.0134 / 0.0067 | 1.94 [1.70, 2.23] | +4.64 | 0.0000 | 1.0000 | mlp better |
| mul2 | multiplicative | 0.0066 / 0.0092 | 0.74 [0.63, 0.88] | -1.75 | 0.0166 | 0.9888 | wav better |
| mul3 | multiplicative | 0.0182 / 0.0091 | 1.95 [1.63, 2.35] | +3.54 | 0.0000 | 1.0000 | mlp better |
| mix1 | mixed | 0.0044 / 0.0035 | 1.24 [1.12, 1.36] | +2.05 | 0.0028 | 0.9893 | mlp better |
| mix2 | mixed | 0.0052 / 0.0043 | 1.25 [1.13, 1.37] | +2.18 | 0.0032 | 0.9920 | mlp better |
| mix3 | mixed | 0.0097 / 0.0068 | 1.40 [1.03, 1.91] | +1.07 | 0.0731 | 0.9419 | inconclusive |

## Family S (secondary): `logmul` vs `mlp` (Holm over 18 comparisons of both arms)

| Formula | Structure | median nRMSE (logmul / mlp) | ratio logmul/mlp (95% CI) | Cohen's d (log) | p (Holm) | p (TOST) | Verdict |
|---|---|---|---|---|---|---|---|
| add1 | additive | 0.0033 / 0.0045 | 0.72 [0.62, 0.84] | -2.12 | 0.0035 | 0.9976 | logmul better |
| add2 | additive | 0.0043 / 0.0062 | 0.74 [0.60, 0.91] | -1.42 | 0.0212 | 0.9757 | logmul better |
| add3 | additive | 0.0099 / 0.0079 | 1.20 [1.11, 1.30] | +2.16 | 0.0035 | 0.9800 | mlp better |
| mul1 | multiplicative | 0.0049 / 0.0067 | 0.75 [0.63, 0.89] | -1.57 | 0.0166 | 0.9843 | logmul better |
| mul2 | multiplicative | 0.0036 / 0.0092 | 0.40 [0.33, 0.47] | -4.89 | 0.0000 | 1.0000 | logmul better |
| mul3 | multiplicative | 0.0067 / 0.0091 | 0.75 [0.62, 0.89] | -1.59 | 0.0166 | 0.9832 | logmul better |
| mix1 | mixed | 0.0028 / 0.0035 | 0.80 [0.70, 0.91] | -1.69 | 0.0140 | 0.9781 | logmul better |
| mix2 | mixed | 0.0037 / 0.0043 | 0.91 [0.79, 1.04] | -0.65 | 0.1668 | 0.4984 | inconclusive |
| mix3 | mixed | 0.0039 / 0.0068 | 0.58 [0.42, 0.79] | -1.76 | 0.0166 | 0.9960 | logmul better |

## Exploratory: structure-level geometric mean of the per-formula ratios (95% bootstrap CI over seeds, 4000 resamples)

| Structure | wav/logmul | wav/mlp | logmul/mlp |
|---|---|---|---|
| additive | 0.52 [0.48, 0.56] | 0.45 [0.42, 0.48] | 0.86 [0.80, 0.93] |
| multiplicative | 2.34 [2.19, 2.50] | 1.41 [1.30, 1.53] | 0.61 [0.55, 0.66] |
| mixed | 1.73 [1.62, 1.84] | 1.29 [1.17, 1.42] | 0.75 [0.67, 0.83] |

## Best arm per formula (lowest median test nRMSE)

| Formula | structure | mlp | wav | logmul | best |
|---|---|---|---|---|---|
| add1 | additive | 0.0045 | 0.0023 | 0.0033 | wav |
| add2 | additive | 0.0062 | 0.0041 | 0.0043 | wav |
| add3 | additive | 0.0079 | 0.0021 | 0.0099 | wav |
| mul1 | multiplicative | 0.0067 | 0.0134 | 0.0049 | logmul |
| mul2 | multiplicative | 0.0092 | 0.0066 | 0.0036 | logmul |
| mul3 | multiplicative | 0.0091 | 0.0182 | 0.0067 | logmul |
| mix1 | mixed | 0.0035 | 0.0044 | 0.0028 | logmul |
| mix2 | mixed | 0.0043 | 0.0052 | 0.0037 | logmul |
| mix3 | mixed | 0.0068 | 0.0097 | 0.0039 | logmul |

Diverged runs: {'mlp': 0, 'wav': 0, 'logmul': 0}. Seconds per run (mean): mlp 11.4, wav 63.7, logmul 24.6

### 3.3 Negative and unexpected findings
- The additive advantage of the Wav-KAN is weaker than in version 1: add2 is now inconclusive (0.85, CI [0.69, 1.04]) and add1 is 0.70 instead of 0.52; only add3 keeps a large gap (0.23).
- The MLP is better than the Wav-KAN on four of nine formulas (mul1, mul3, mix1, mix2) and beats the log-domain network on add3, so neither structured layer dominates the MLP everywhere.
- The log-domain network is the best arm on all six multiplicative and mixed formulas, including the mixed ones that carried no prediction.

### 3.4 Threats to validity (design, written before the runs)
- **What the seeds vary.** Each final seed varies the initialization and the data (a new sample of the formulas, with its own train/validation/test split), so the intervals reflect both; the formulas are noise-free, closed-form and chosen by the author, so the result does not generalize to noisy or other real tasks. The tuning seeds vary the initialization only, on one tuning dataset (seed 777).
- **Tuning.** 12 independent draws per (task, arm) with 3 tuning seeds each: independent draws mean arms can land at different tuning quality by chance, which adds variance to between-arm ratios; hyperparameters are tuned on the tuning data, not on each final dataset.
- **Scope.** Networks of about 4.5k parameters, full-batch AdamW with a cosine schedule and 1 500 steps; conclusions apply to this setting only, not to larger networks, other optimizers or other tasks.
- **Pre-registration.** Plan committed and pushed before the first run; hash in `experiment.yaml`.
- **Replication.** A result that differs from v1 is reported as such, with both versions kept.

### 3.5 Findings registered
- **F-093 (positive):** Wav-KAN better than the log-domain network on 2 of 3 additive formulas, third inconclusive; supersedes F-068.
- **F-094 (positive):** log-domain network better than the Wav-KAN (1.9-2.6x) and the MLP on the three multiplicative formulas; supersedes F-069.
- **F-095 (positive):** log-domain network also best on the mixed formulas (exploratory); supersedes F-070.

## 4. Paper draft

**Abstract.** Version 1 found that formula structure predicts the better of a Wavelet-KAN and a log-domain network on closed-form regression. With independent tuning draws per arm, three tuning seeds and a new data sample for each of ten seeds, the log-domain network still wins on all multiplicative formulas (1.9-2.6x lower error ratio against the Wav-KAN) and on the mixed ones, and the Wav-KAN wins on two of three additive formulas (0.23x, 0.70x) with the third inconclusive; eight of nine verdicts agree with version 1, which is replicated with a weaker additive effect.

**Discussion.** The structure rule holds in direction under the stricter protocol, but the strength of the additive advantage was partly an artefact of one data sample and one tuning draw per arm. The log-domain layer's win on multiplicative and mixed formulas is robust and comes with a lower cost per run than the Wav-KAN. The comparison remains limited to noise-free, positive-domain formulas chosen by the author, and the MLP stays competitive on several of them.

**Conclusion.** For noise-free closed-form targets, choose the layer by structure: a log-domain layer for products of powers and mixed formulas, a wavelet-KAN for sums of univariate functions, with the caveat that the additive gain is smaller than first reported.

## 5. Relevance score

Both dates: 2026-12-24. ERS = **2.85** (N 2.5, E 4.0, R 3.0, TRL 3 -> T 1.25, A 2.0, C 3.5).

| Criterion | Score | Justification |
|---|---|---|
| N novelty | 2.5 | KAN comparisons, multiplicative KAN nodes and product/power units (Neural Power Units, NMU) exist; the 2026-12-24 searches (snippet-level) found no controlled comparison that fixes parameters and tuning while varying formula structure, and mixed evidence on KAN extrapolation and noise. This is also a revision of our own E000027. |
| E evidence | 4.0 | 10 seeds, each on its own data sample, nine formulas in three structures, 12 independent tuning trials per arm with 3 tuning seeds, Holm within each family; effects are large (d up to 9); the pre-registered structure prediction is confirmed for multiplicative formulas (3 of 3) and mostly confirmed for additive ones (2 of 3), and 8 of 9 verdicts match version 1. The formulas were chosen by the author who wrote the hypothesis, are noise free and positive-domain, so 4.0 not higher. |
| R reproducibility | 3.0 | Pinned uv.lock, committed code, plan pushed before the first run (commit 14187aa), data generated from the formulas by seed; about 11.5 h of summed run time on one consumer GPU shared with other jobs; not run from a clean clone, not bit-deterministic. |
| T readiness | TRL 3 (T = 1.25) | Experimental proof of concept on synthetic formulas. |
| A applicability | 2.0 | Directly usable as a rule of thumb for choosing a layer when the formula structure is known and the data are noise free; practical limit: no evidence for noisy or real data (E000012, E000019 showed no gain) or for larger networks. |
| C timeliness | 3.5 | KANs and product-unit layers remain active topics in 2025-2026. |

Search queries: "product units neural network integer exponents interpretable formula learning NALU NMU extrapolation"; "Kolmogorov-Arnold network extrapolation outside training range compared to MLP closed-form regression".

<!-- BEGIN:ers-validation (generated by tools/validate_ers.py) -->

### 5.1 ERS validation: WARN

`tools/validate_ers.py` run on 2026-12-24: recomputes the ERS, checks that each justification cites this experiment's own evidence, and compares the six sub-scores with the previous 5 experiments to detect carried-over scores.

| Experiment | N | E | R | TRL | T | A | C | ERS (conclusion) |
|---|---|---|---|---|---|---|---|---|
| E000024 | 1.5 | 3.0 | 3.5 | 3 | 1.25 | 3.5 | 3.5 | 2.65 |
| E000025 | 2.0 | 2.5 | 3.5 | 3 | 1.25 | 3.5 | 3.5 | 2.65 |
| E000026 | 2.5 | 3.5 | 2.5 | 3 | 1.25 | 2.5 | 3.5 | 2.73 |
| E000026-r2 | 1.5 | 4.0 | 2.5 | 3 | 1.25 | 2.5 | 4.0 | 2.65 |
| E000027 | 2.5 | 4.0 | 2.5 | 3 | 1.25 | 2.0 | 3.5 | 2.78 |
| **E000027-r2 (this)** | 2.5 | 4.0 | 3.0 | 3 | 1.25 | 2.0 | 3.5 | 2.85 |

- WARN: T: justification is a near duplicate of E000024 (Jaccard 0.80)  [+1 more previous experiments]
- WARN: R: sentence identical to E000026-r2: "not run from a clean clone, not bit-deterministic...."
- WARN: T: justification text identical to E000027

<!-- END:ers-validation -->

## 6. References
See `experiment.yaml`; same references as E000027.
