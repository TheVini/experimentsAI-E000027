"""Nine noise-free closed-form regression tasks grouped by formula structure (additive / multiplicative / mixed).
Inputs are drawn uniformly in the ranges below, passed to the network scaled to [-1, 1]; the target is standardized with train statistics."""
import math

import torch

SIZES = {"train": 5000, "val": 1000, "test": 5000}
R = (0.5, 2.0)

# name: (structure, input ranges, formula)
TASKS_DEF = {
    # additive: a sum of univariate functions of different shapes
    "add1": ("additive", [R, R, R], lambda a, b, c: torch.sin(3 * a) + b ** 2 + torch.exp(c)),
    "add2": ("additive", [R, R, R], lambda a, b, c: torch.tanh(3 * (a - 1.2)) + torch.log(b) + c ** 3),
    "add3": ("additive", [R, R, R, R], lambda a, b, c, d: torch.sin(4 * a) + torch.cos(3 * b) + c ** 2 + torch.sqrt(d)),
    # multiplicative: a product of powers of the inputs
    "mul1": ("multiplicative", [R, R, R], lambda a, b, c: a * b / c ** 2),
    "mul2": ("multiplicative", [R, R, R], lambda a, b, c: a ** 1.5 * b ** -0.5 * c),
    "mul3": ("multiplicative", [R, R, R, R], lambda a, b, c, d: a * b * c / d),
    # mixed: neither purely additive nor purely a product
    "mix1": ("mixed", [R, R, R], lambda a, b, c: (a + b) * c),
    "mix2": ("mixed", [R, R, R, R], lambda a, b, c, d: a * b + c * d),
    "mix3": ("mixed", [R, R, R, R], lambda a, b, c, d: (a + b) / (c + d)),
}
TASKS = list(TASKS_DEF)
STRUCTURE = {k: v[0] for k, v in TASKS_DEF.items()}


def load(task, dev="cuda", data_seed=777):
    _, ranges, f = TASKS_DEF[task]
    g = torch.Generator().manual_seed(data_seed)
    n = sum(SIZES.values())
    u = torch.rand(n, len(ranges), generator=g)
    raw = [lo + (hi - lo) * u[:, j] for j, (lo, hi) in enumerate(ranges)]
    x, y = u * 2 - 1, f(*raw)
    p = torch.randperm(n, generator=g)
    i = {"train": p[:SIZES["train"]], "val": p[SIZES["train"]:SIZES["train"] + SIZES["val"]], "test": p[SIZES["train"] + SIZES["val"]:]}
    d = {k: (x[v], y[v]) for k, v in i.items()}
    mu, sd = d["train"][1].mean(), d["train"][1].std()
    return {k: (a.to(dev), ((b - mu) / sd).to(dev)) for k, (a, b) in d.items()}
