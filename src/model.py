import math
import torch
import torch.nn as nn


class DenseSiLU(nn.Module):
    def __init__(self, d_in, d_out, init_mult=1.0):
        super().__init__()
        self.lin = nn.Linear(d_in, d_out)
        nn.init.normal_(self.lin.weight, std=init_mult / math.sqrt(d_in)); nn.init.zeros_(self.lin.bias)

    def forward(self, x):
        return nn.functional.silu(self.lin(x))


class WavKANLayer(nn.Module):
    """y_j = sum_i w_ij * psi((z_i - t_ij) / s_ij), psi = Mexican hat; w, s, t learnable per edge (as in E000012)."""

    def __init__(self, d_in, d_out, init_mult=1.0):
        super().__init__()
        self.norm = nn.BatchNorm1d(d_in, affine=False)
        self.w = nn.Parameter(torch.randn(d_out, d_in) * (init_mult / math.sqrt(d_in)))
        self.t = nn.Parameter(torch.empty(d_out, d_in).uniform_(-1.5, 1.5))
        self.log_s = nn.Parameter(torch.zeros(d_out, d_in))

    def forward(self, x):
        z = (self.norm(x).unsqueeze(1) - self.t) / self.log_s.exp()
        psi = (1 - z * z) * torch.exp(-0.5 * z * z)
        return (psi * self.w).sum(-1)


class LogMul(nn.Module):
    """Log-domain multiplicative (product-unit) layer as in E000019: h_j = exp(sum_i w_ij * log p_i + b_j), p_i = softplus(a_i x_i + c_i) + eps,
    exponent clamped to [-6, 6], output standardized by a non-affine BatchNorm."""

    def __init__(self, d_in, d_out, init_mult=1.0):
        super().__init__()
        self.a = nn.Parameter(torch.ones(d_in))
        self.c = nn.Parameter(torch.zeros(d_in))
        self.lin = nn.Linear(d_in, d_out)
        nn.init.normal_(self.lin.weight, std=init_mult / math.sqrt(d_in)); nn.init.zeros_(self.lin.bias)
        self.bn = nn.BatchNorm1d(d_out, affine=False)

    def forward(self, x):
        p = nn.functional.softplus(self.a * x + self.c) + 1e-3
        return self.bn(torch.exp(self.lin(torch.log(p)).clamp(-6.0, 6.0)))


H = 64      # MLP hidden width


def mlp_params(d_in, h=H):
    return (d_in * h + h) + (h * h + h) + (h + 1)


def wav_params(d_in, h):
    return 3 * d_in * h + d_in + 3 * h * h + h + (h + 1)


def wav_width(d_in, target):
    return min(range(2, 400), key=lambda h: abs(wav_params(d_in, h) - target))


class FitNet(nn.Module):
    """d_in -> hidden -> hidden -> 1.
    mlp: Dense+SiLU twice. wav: two Wav-KAN layers, width chosen to match the MLP parameter count (E000012 rule).
    logmul: first hidden layer = 64 log-domain multiplicative units, then Dense(64,64)+SiLU (E000019 `logmul`)."""

    def __init__(self, arm, d_in, init_mult=1.0):
        super().__init__()
        if arm == "mlp":
            self.net = nn.Sequential(DenseSiLU(d_in, H, init_mult), DenseSiLU(H, H, init_mult), nn.Linear(H, 1))
        elif arm == "logmul":
            self.net = nn.Sequential(LogMul(d_in, H, init_mult), DenseSiLU(H, H, init_mult), nn.Linear(H, 1))
        else:
            h = wav_width(d_in, mlp_params(d_in))
            self.net = nn.Sequential(WavKANLayer(d_in, h, init_mult), WavKANLayer(h, h, init_mult), nn.Linear(h, 1))

    def forward(self, x):
        return self.net(x).squeeze(-1)
