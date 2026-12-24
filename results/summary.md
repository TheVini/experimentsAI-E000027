# E000027 results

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
