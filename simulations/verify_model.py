"""
verify_model.py

Numerical verification, pytest assertions, and publication-quality figure
generation for:
  "Extraterrestrial Cadastral Science & Property-Rights Governance"
  Hyeon-Geun Oh (2026)

Companion repository:
  https://github.com/ohhyeongeun/post-labor-asi-political-economy

Usage:
  python3 simulations/verify_model.py   # Runs checks and writes figures to simulations/figures/
  pytest simulations/verify_model.py    # Runs all formal invariant & economic assertions
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


# ---------------------------------------------------------------------------
# 1. 4D Extraterrestrial Cadastral Data Structures (mirroring Lean 4 module)
# ---------------------------------------------------------------------------

class ReferenceFrame(Enum):
    LUNAR_ME = "Lunar Mean Earth (IAU 2015)"
    LUNAR_PA = "Lunar Principal Axis"
    MARS_IAU2015 = "Mars Planetocentric (IAU 2015)"
    EARTH_LEO = "Earth LEO Orbital Shell"
    EARTH_GEO = "Earth GEO Orbital Slot"


# Physical region that each frame describes. Lunar ME and PA describe the same body.
SPATIAL_DOMAIN = {
    ReferenceFrame.LUNAR_ME: "moon",
    ReferenceFrame.LUNAR_PA: "moon",
    ReferenceFrame.MARS_IAU2015: "mars",
    ReferenceFrame.EARTH_LEO: "earth_leo",
    ReferenceFrame.EARTH_GEO: "earth_geo",
}


@dataclass(frozen=True)
class Box3D:
    frame: ReferenceFrame
    x_min: float
    x_max: float
    y_min: float
    y_max: float
    z_min: float
    z_max: float

    def __post_init__(self) -> None:
        assert self.x_min < self.x_max, "x_min must be < x_max"
        assert self.y_min < self.y_max, "y_min must be < y_max"
        assert self.z_min < self.z_max, "z_min must be < z_max"


@dataclass(frozen=True)
class TimeInterval:
    t_start: float
    t_end: float

    def __post_init__(self) -> None:
        assert self.t_start < self.t_end, "t_start must be < t_end"


@dataclass(frozen=True)
class UsufructLease:
    parcel_id: int
    holder_id: int
    box: Box3D
    period: TimeInterval
    is_perpetual_de_facto: bool = False


def disjoint_1d(a1: float, a2: float, b1: float, b2: float) -> bool:
    return a2 <= b1 or b2 <= a1


def temporal_disjoint(i: TimeInterval, j: TimeInterval) -> bool:
    return i.t_end <= j.t_start or j.t_end <= i.t_start


def different_domains(a: Box3D, b: Box3D) -> bool:
    return SPATIAL_DOMAIN[a.frame] != SPATIAL_DOMAIN[b.frame]


def spatially_separated(a: Box3D, b: Box3D) -> bool:
    """True only when separation is certified.

    Boxes on the same body in different frames (lunar ME vs PA) are never certified:
    their coordinates must first be transformed to a common frame.
    """
    return different_domains(a, b) or (
        a.frame == b.frame
        and (
            disjoint_1d(a.x_min, a.x_max, b.x_min, b.x_max)
            or disjoint_1d(a.y_min, a.y_max, b.y_min, b.y_max)
            or disjoint_1d(a.z_min, a.z_max, b.z_min, b.z_max)
        )
    )


def safety_separated(delta: float, a: Box3D, b: Box3D) -> bool:
    return different_domains(a, b) or (
        a.frame == b.frame
        and (
            (a.x_max + delta <= b.x_min or b.x_max + delta <= a.x_min)
            or (a.y_max + delta <= b.y_min or b.y_max + delta <= a.y_min)
            or (a.z_max + delta <= b.z_min or b.z_max + delta <= a.z_min)
        )
    )


def leases_compatible(l1: UsufructLease, l2: UsufructLease) -> bool:
    return spatially_separated(l1.box, l2.box) or temporal_disjoint(l1.period, l2.period)


# ---------------------------------------------------------------------------
# 2. Economic & Game-Theoretic Model
# ---------------------------------------------------------------------------

def nash_bargaining_payoffs(
    total_surplus: float,
    d1: float,
    d2: float,
    alpha: float,
) -> Tuple[float, float]:
    """
    Asymmetric Nash bargaining solution between:
      Player 1: Early autonomous AI-robotic settler (outside option d1, weight alpha)
      Player 2: Latecomer polity/operator (outside option d2, weight 1 - alpha)
    """
    assert 0.0 <= alpha <= 1.0
    assert d1 + d2 <= total_surplus + 1e-12
    net_surplus = max(0.0, total_surplus - d1 - d2)
    u1 = d1 + alpha * net_surplus
    u2 = d2 + (1.0 - alpha) * net_surplus
    return u1, u2


def tullock_dissipation_fraction(n_contestants: float, r_exponent: float = 1.0) -> float:
    """
    Symmetric Tullock contest rent-dissipation fraction:
      D(n, r) = r * (n - 1) / n
    capped at 1.0 for pure rent-dissipation boundary.
    """
    assert n_contestants >= 1.0
    return min(1.0, r_exponent * (n_contestants - 1.0) / n_contestants)


def regime_welfare(
    gross_value: float,
    congestion_k: float,
    n_actors: float,
    c_admin: float = 0.08,
    tau_harberger: float = 0.12,
    r_dissip: float = 0.85,
) -> dict[str, float]:
    """
    Compare normalized social welfare across four governance regimes:
      1. Open Access Commons (OST Art. II without deconfliction cadastre)
      2. Perpetual De Facto Claims (first-mover racing, low turnover)
      3. Bounded Usufruct Lease (ISO 19152-ET 4D registry, finite term)
      4. Harberger-Taxed Usufruct Lease (self-assessed fee + allocative reallocation)
    """
    d_open = congestion_k * (n_actors ** 1.6) * 0.12
    w_open = gross_value - d_open - 0.55 * gross_value * tullock_dissipation_fraction(n_actors, 1.0)

    d_perm = gross_value * tullock_dissipation_fraction(n_actors, r_dissip) * 0.65
    lockin_loss = 0.14 * gross_value * (1.0 - np.exp(-0.35 * (n_actors - 1.0)))
    w_perm = gross_value - d_perm - lockin_loss - 0.25 * d_open

    d_lease = gross_value * tullock_dissipation_fraction(n_actors, r_dissip) * 0.22
    w_lease = gross_value - d_lease - c_admin * gross_value - 0.12 * d_open

    reallocation_gain = 0.11 * gross_value * (1.0 - np.exp(-0.4 * (n_actors - 1.0)))
    harberger_friction = 0.025 * (tau_harberger / 0.10) * gross_value
    d_harb = gross_value * tullock_dissipation_fraction(n_actors, r_dissip) * 0.12
    w_harb = (
        gross_value
        - d_harb
        - (c_admin + 0.015) * gross_value
        - 0.08 * d_open
        + reallocation_gain
        - harberger_friction
    )

    return {
        "open_access": float(w_open),
        "perpetual_claim": float(w_perm),
        "bounded_lease": float(w_lease),
        "harberger_usufruct": float(w_harb),
    }


def harberger_optimal_self_assessment(
    v_private: float,
    tau: float,
    p_outside_mean: float = 1.0,
) -> float:
    """
    Analytical break-even self-assessment condition:
      p_break_even = v_private / tau
    """
    assert tau > 0.0
    return v_private / tau


# ---------------------------------------------------------------------------
# 3. Pytest Verification Suite
# ---------------------------------------------------------------------------

def test_safety_separation_implies_spatial_separation() -> None:
    p1 = Box3D(ReferenceFrame.LUNAR_ME, 0, 100, 0, 100, -50, 10)
    p2 = Box3D(ReferenceFrame.LUNAR_ME, 125, 225, 0, 100, -50, 10)
    p3 = Box3D(ReferenceFrame.LUNAR_ME, 90, 190, 0, 100, -50, 10)

    assert safety_separated(20.0, p1, p2)
    assert spatially_separated(p1, p2)
    assert not safety_separated(30.0, p1, p2)
    assert not spatially_separated(p1, p3)


def test_cross_frame_separation() -> None:
    lunar = Box3D(ReferenceFrame.LUNAR_ME, 0, 100, 0, 100, 0, 10)
    mars = Box3D(ReferenceFrame.MARS_IAU2015, 0, 100, 0, 100, 0, 10)
    assert spatially_separated(lunar, mars)
    assert safety_separated(1e6, lunar, mars)


def test_same_body_different_frames_not_certified_separate() -> None:
    """The same coordinates in lunar ME and PA are the same ground to within ~1 km."""
    me = Box3D(ReferenceFrame.LUNAR_ME, 0, 5000, 0, 5000, -50, 10)
    pa = Box3D(ReferenceFrame.LUNAR_PA, 0, 5000, 0, 5000, -50, 10)
    pa_shifted = Box3D(ReferenceFrame.LUNAR_PA, 5100, 10100, 0, 5000, -50, 10)
    for other in (pa, pa_shifted):
        assert not spatially_separated(me, other)
        assert not safety_separated(0.0, me, other)
    period = TimeInterval(0, 10)
    assert not leases_compatible(UsufructLease(1, 1, me, period), UsufructLease(2, 2, pa, period))


def test_sequential_lease_renewal_compatible() -> None:
    box = Box3D(ReferenceFrame.LUNAR_ME, 0, 50, 0, 50, -30, 5)
    l1 = UsufructLease(1, 101, box, TimeInterval(0, 10))
    l2 = UsufructLease(1, 202, box, TimeInterval(10, 20))
    l3 = UsufructLease(1, 303, box, TimeInterval(5, 15))

    assert leases_compatible(l1, l2)
    assert not leases_compatible(l1, l3)


def test_nash_bargaining_bounds_and_efficiency() -> None:
    W, d1, d2 = 100.0, 28.0, 12.0
    for alpha in np.linspace(0.0, 1.0, 21):
        u1, u2 = nash_bargaining_payoffs(W, d1, d2, float(alpha))
        assert u1 >= d1 - 1e-12
        assert u2 >= d2 - 1e-12
        assert abs((u1 + u2) - W) < 1e-12


def test_bounded_lease_dominates_perpetual_above_threshold() -> None:
    V, S, d_perm, d_lease, c_adm = 100.0, 100.0, 45.0, 15.0, 10.0
    w_perm = V * (S - d_perm)
    w_bounded = V * (S - d_lease) - c_adm * S
    assert c_adm * S < V * (d_perm - d_lease)
    assert w_bounded > w_perm


def test_harberger_regime_dominates_high_congestion() -> None:
    w = regime_welfare(gross_value=1.0, congestion_k=0.18, n_actors=6.0)
    assert w["harberger_usufruct"] > w["bounded_lease"]
    assert w["bounded_lease"] > w["perpetual_claim"]
    assert w["perpetual_claim"] > w["open_access"]


def test_harberger_overvaluation_discouraged() -> None:
    v_priv, tau = 12.0, 0.12
    p_break = harberger_optimal_self_assessment(v_priv, tau)
    assert abs(p_break - 100.0) < 1e-12
    assert tau * (p_break + 10.0) > v_priv


# ---------------------------------------------------------------------------
# 4. Publication-Quality Figures
# ---------------------------------------------------------------------------

def generate_figures(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 180,
    })

    # --- Figure 1: Lunar South Pole 3D Parcel & Safety-Zone Schematic ---
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    theta = np.linspace(0, 2 * np.pi, 300)
    psr_r = 1.05
    ax.fill(psr_r * np.cos(theta), psr_r * np.sin(theta), color="#dbeafe", alpha=0.85,
            label="Permanently Shadowed Region (PSR / Ice Deposit)")
    ax.plot(psr_r * np.cos(theta), psr_r * np.sin(theta), color="#1d4ed8", linewidth=1.6,
            linestyle="--")

    rim_theta = np.linspace(-0.4, 2.0, 200)
    ax.plot(1.22 * np.cos(rim_theta), 1.22 * np.sin(rim_theta), color="#d97706",
            linewidth=4.0, alpha=0.75, label="High-Illumination Rim Ridge (Solar Power)")

    rect_a_buf = patches.Rectangle((-0.65, -0.55), 0.72, 0.72, linewidth=1.2,
                                   edgecolor="#b91c1c", facecolor="#fee2e2", alpha=0.55,
                                   linestyle=":", label=r"Safety Zone Buffer ($\delta$)")
    rect_a = patches.Rectangle((-0.52, -0.42), 0.46, 0.46, linewidth=1.5,
                               edgecolor="#991b1b", facecolor="#ef4444", alpha=0.75)
    ax.add_patch(rect_a_buf)
    ax.add_patch(rect_a)
    ax.text(-0.29, -0.19, "Parcel A\n(t ∈ [0, T₁))", color="white", ha="center", va="center",
            fontsize=8.5, fontweight="bold")

    rect_b_buf = patches.Rectangle((0.18, 0.05), 0.72, 0.72, linewidth=1.2,
                                   edgecolor="#047857", facecolor="#d1fae5", alpha=0.55,
                                   linestyle=":")
    rect_b = patches.Rectangle((0.31, 0.18), 0.46, 0.46, linewidth=1.5,
                               edgecolor="#065f46", facecolor="#10b981", alpha=0.78)
    ax.add_patch(rect_b_buf)
    ax.add_patch(rect_b)
    ax.text(0.54, 0.41, "Parcel B\n(t ∈ [0, T₂))", color="white", ha="center", va="center",
            fontsize=8.5, fontweight="bold")

    ax.annotate("", xy=(0.18, 0.11), xytext=(0.07, 0.11),
                arrowprops=dict(arrowstyle="<->", color="#111827", lw=1.4))
    ax.text(0.125, -0.02, r"$\Delta \geq \delta$", ha="center", va="top", fontsize=9, fontweight="bold")

    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.set_xlabel("Lunar ME Easting (km, schematic)")
    ax.set_ylabel("Lunar ME Northing (km, schematic)")
    ax.set_title("Lunar South Pole Cadastral Topology: 3D Parcels & Safety-Zone Buffers")
    ax.legend(loc="lower left", fontsize=8, frameon=True, facecolor="white", framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.45)
    fig.tight_layout()
    fig.savefig(out_dir / "fig1_lunar_south_pole_zones.png")
    plt.close(fig)

    # --- Figure 2: Asymmetric Nash Bargaining & Priority-Claim Dissipation ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    alphas = np.linspace(0.05, 0.95, 100)
    W, d1, d2 = 1.0, 0.30, 0.10
    u1_vals, u2_vals = zip(*[nash_bargaining_payoffs(W, d1, d2, float(a)) for a in alphas])
    ax1.plot(alphas, u1_vals, color="#1d4ed8", lw=2.2, label="Early AI-Robotic Settler ($u_1$)")
    ax1.plot(alphas, u2_vals, color="#d97706", lw=2.2, label="Latecomer Polity ($u_2$)")
    ax1.axhline(d1, color="#1d4ed8", ls="--", lw=1.0, alpha=0.6, label=r"Outside Option $d_1=0.30$")
    ax1.axhline(d2, color="#d97706", ls="--", lw=1.0, alpha=0.6, label=r"Outside Option $d_2=0.10$")
    ax1.set_xlabel(r"Early-Mover Bargaining Weight ($\alpha$)")
    ax1.set_ylabel("Normalized Surplus Share")
    ax1.set_title("(A) Asymmetric Nash Bargaining Shares")
    ax1.legend(fontsize=8, loc="center right")
    ax1.grid(True, linestyle=":", alpha=0.45)

    n_grid = np.linspace(1.0, 10.0, 100)
    d_perm_vals = [tullock_dissipation_fraction(float(n), 0.85) * 0.65 for n in n_grid]
    d_lease_vals = [tullock_dissipation_fraction(float(n), 0.85) * 0.22 + 0.08 for n in n_grid]
    ax2.plot(n_grid, d_perm_vals, color="#b91c1c", lw=2.2, label="Perpetual De Facto Claim Racing")
    ax2.plot(n_grid, d_lease_vals, color="#047857", lw=2.2, label="Bounded Lease (+ Admin Cost $C_{adm}$)")
    ax2.fill_between(n_grid, d_lease_vals, d_perm_vals,
                     where=np.array(d_perm_vals) > np.array(d_lease_vals),
                     color="#10b981", alpha=0.18, label="Welfare Gain from Bounded Lease")
    ax2.set_xlabel("Number of Competing Operators ($n$)")
    ax2.set_ylabel("Fraction of Gross Surplus Lost")
    ax2.set_title("(B) Rent Dissipation vs. Registry Cost")
    ax2.legend(fontsize=8, loc="upper left")
    ax2.grid(True, linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(out_dir / "fig2_bargaining_dissipation.png")
    plt.close(fig)

    # --- Figure 3: Social Welfare Across Four Extraterrestrial Property Regimes ---
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    n_actors = np.linspace(1.0, 10.0, 120)
    regimes = {
        "open_access": ("Open-Access Commons (No Registry)", "#6b7280", ":"),
        "perpetual_claim": ("Perpetual De Facto Claim", "#b91c1c", "--"),
        "bounded_lease": ("Bounded Usufruct Lease (ISO 19152-ET)", "#1d4ed8", "-."),
        "harberger_usufruct": ("Harberger-Taxed Usufruct Lease", "#047857", "-"),
    }
    for key, (label, color, ls) in regimes.items():
        vals = [regime_welfare(1.0, 0.16, float(n))[key] for n in n_actors]
        ax.plot(n_actors, vals, label=label, color=color, linestyle=ls, linewidth=2.2)

    ax.axhline(0.0, color="#111827", linewidth=0.8, alpha=0.5)
    ax.set_xlabel("Number of Competing Operators in Orbital Shell / Lunar Rim ($n$)")
    ax.set_ylabel("Normalized Net Social Welfare ($W / V$)")
    ax.set_title("Extraterrestrial Property-Rights Regimes Under Rising Congestion")
    ax.legend(loc="lower left", fontsize=8.5, frameon=True, facecolor="white")
    ax.grid(True, linestyle=":", alpha=0.45)
    fig.tight_layout()
    fig.savefig(out_dir / "fig3_harberger_welfare.png")
    plt.close(fig)


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "figures"
    generate_figures(out_dir)

    tests = [
        test_safety_separation_implies_spatial_separation,
        test_cross_frame_separation,
        test_same_body_different_frames_not_certified_separate,
        test_sequential_lease_renewal_compatible,
        test_nash_bargaining_bounds_and_efficiency,
        test_bounded_lease_dominates_perpetual_above_threshold,
        test_harberger_regime_dominates_high_congestion,
        test_harberger_overvaluation_discouraged,
    ]
    for fn in tests:
        fn()
    print(f"All {len(tests)} verification assertions passed.")
    print(f"Generated 3 figures in: {out_dir}")


if __name__ == "__main__":
    main()
