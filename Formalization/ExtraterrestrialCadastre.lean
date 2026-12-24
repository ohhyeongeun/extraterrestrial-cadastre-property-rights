/-
  ExtraterrestrialCadastre.lean

  Formalization of core structural, topological, temporal, and game-theoretic
  lemmas for Extraterrestrial Cadastral Science & Property-Rights Governance.

  Extends the companion repository:
    ohhyeongeun/post-labor-asi-political-economy

  Note: Written in self-contained Lean 4 core syntax (zero Mathlib dependency
  required for core algebraic/order proofs using Int/Nat and explicit
  ordered-ring rational bounds via scaled integers, or Nat arithmetic).
  Compile status in the authoring VM: `lean` / `lake` not installed locally;
  intended for Lean 4.x verification via `lake env lean`.
-/

namespace ExtraterrestrialCadastre

/-! ## 1. Coordinate Frames and 3D Extraterrestrial Parcel Topology -/

/-- Supported planetary and orbital reference frames extending ISO 19152 (LADM). -/
inductive ReferenceFrame where
  | lunarMeanEarth      -- Moon ME (Mean Earth / Polar Axis, IAU 2015)
  | lunarPrincipalAxis  -- Moon PA (Principal Axis, ephemeris)
  | marsIAU2015         -- Mars planetocentric rotating frame (IAU 2015)
  | earthLEO            -- Earth-centered orbital shell (LEO, altitude band)
  | earthGEO            -- Earth-centered geostationary orbital slot (GEO)
  deriving DecidableEq, Repr

/-- Physical region described by a reference frame. -/
inductive SpatialDomain where
  | moon
  | mars
  | earthLEO
  | earthGEO
  deriving DecidableEq, Repr

/-- The two lunar frames describe the same body; ME and PA coordinates of one point
    differ by up to roughly 1 km on the surface. -/
def ReferenceFrame.domain : ReferenceFrame → SpatialDomain
  | .lunarMeanEarth     => .moon
  | .lunarPrincipalAxis => .moon
  | .marsIAU2015        => .mars
  | .earthLEO           => .earthLEO
  | .earthGEO           => .earthGEO

/-- An axis-aligned 3D cadastral bounding box in integer-scaled frame units
    (e.g., millimeters or milli-degrees), avoiding floating-point ambiguity. -/
structure Box3D where
  frame : ReferenceFrame
  xMin  : Int
  xMax  : Int
  yMin  : Int
  yMax  : Int
  zMin  : Int
  zMax  : Int
  wx    : xMin < xMax
  wy    : yMin < yMax
  wz    : zMin < zMax

/-- A closed-open temporal validity interval [tStart, tEnd) in integer ticks. -/
structure TimeInterval where
  tStart : Nat
  tEnd   : Nat
  valid  : tStart < tEnd

/-- Two 1D intervals [a1, a2) and [b1, b2) are disjoint if one ends at or before
    the other begins. -/
def disjoint1D (a1 a2 b1 b2 : Int) : Prop :=
  a2 ≤ b1 ∨ b2 ≤ a1

/-- Temporal non-overlap for usufruct leases and dynamic safety zones. -/
def temporalDisjoint (i j : TimeInterval) : Prop :=
  i.tEnd ≤ j.tStart ∨ j.tEnd ≤ i.tStart

/-- Certified separation of two 3D boxes: they lie in different physical domains, or
    they share one frame and are disjoint along at least one axis. Boxes on the same body
    in different frames are not certified until transformed to a common frame. -/
def spatiallySeparated (a b : Box3D) : Prop :=
  a.frame.domain ≠ b.frame.domain ∨
  (a.frame = b.frame ∧
    (disjoint1D a.xMin a.xMax b.xMin b.xMax ∨
     disjoint1D a.yMin a.yMax b.yMin b.yMax ∨
     disjoint1D a.zMin a.zMax b.zMin b.zMax))

/-- Safety-zone buffered separation along the x, y, or z axis by buffer delta ≥ 0. -/
def safetySeparated (delta : Int) (a b : Box3D) : Prop :=
  a.frame.domain ≠ b.frame.domain ∨
  (a.frame = b.frame ∧
    ((a.xMax + delta ≤ b.xMin ∨ b.xMax + delta ≤ a.xMin) ∨
     (a.yMax + delta ≤ b.yMin ∨ b.yMax + delta ≤ a.yMin) ∨
     (a.zMax + delta ≤ b.zMin ∨ b.zMax + delta ≤ a.zMin)))

/-- Theorem 1: Safety-zone separation with non-negative buffer delta implies
    strict spatial separation of the underlying 3D cadastral parcels. -/
theorem safetySeparated_implies_spatiallySeparated
    (delta : Int) (hDelta : 0 ≤ delta) (a b : Box3D)
    (h : safetySeparated delta a b) : spatiallySeparated a b := by
  cases h with
  | inl hDomain => exact Or.inl hDomain
  | inr hSame =>
    refine Or.inr ⟨hSame.1, ?_⟩
    cases hSame.2 with
    | inl hx =>
      apply Or.inl
      cases hx with
      | inl h1 => exact Or.inl (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h1)
      | inr h2 => exact Or.inr (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h2)
    | inr hyz =>
      apply Or.inr
      cases hyz with
      | inl hy =>
        apply Or.inl
        cases hy with
        | inl h1 => exact Or.inl (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h1)
        | inr h2 => exact Or.inr (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h2)
      | inr hz =>
        apply Or.inr
        cases hz with
        | inl h1 => exact Or.inl (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h1)
        | inr h2 => exact Or.inr (Int.le_trans (Int.le_add_of_nonneg_right hDelta) h2)

/-- Theorem 2: Symmetry of 1D interval disjointness. -/
theorem disjoint1D_symm {a1 a2 b1 b2 : Int} (h : disjoint1D a1 a2 b1 b2) :
    disjoint1D b1 b2 a1 a2 := by
  cases h with
  | inl h1 => exact Or.inr h1
  | inr h2 => exact Or.inl h2

/-- Theorem 3: Symmetry of spatial separation. -/
theorem spatiallySeparated_symm {a b : Box3D} (h : spatiallySeparated a b) :
    spatiallySeparated b a := by
  cases h with
  | inl hDomain => exact Or.inl (Ne.symm hDomain)
  | inr hSame =>
    refine Or.inr ⟨hSame.1.symm, ?_⟩
    cases hSame.2 with
    | inl hx => exact Or.inl (disjoint1D_symm hx)
    | inr hyz =>
      apply Or.inr
      cases hyz with
      | inl hy => exact Or.inl (disjoint1D_symm hy)
      | inr hz => exact Or.inr (disjoint1D_symm hz)

/-- Theorem 4: Temporal non-overlap is symmetric. -/
theorem temporalDisjoint_symm {i j : TimeInterval} (h : temporalDisjoint i j) :
    temporalDisjoint j i := by
  cases h with
  | inl h1 => exact Or.inr h1
  | inr h2 => exact Or.inl h2

/-! ## 2. 4D Usufruct Lease Registry and Non-Overlap Invariant -/

/-- A 4D extraterrestrial usufruct lease record (LADM Party-RRR-SpatialUnit-Time). -/
structure UsufructLease where
  parcelId : Nat
  holderId : Nat
  box      : Box3D
  period   : TimeInterval
  isPerpetualDeFacto : Bool := false

/-- Two leases conflict iff they are neither certified as spatially separated nor
    temporally disjoint. Leases in untransformed lunar ME and PA frames count as conflicts. -/
def leasesConflict (l1 l2 : UsufructLease) : Prop :=
  ¬ spatiallySeparated l1.box l2.box ∧ ¬ temporalDisjoint l1.period l2.period

/-- Two leases are 4D-compatible iff they are spatially separated or temporally disjoint. -/
def leasesCompatible (l1 l2 : UsufructLease) : Prop :=
  spatiallySeparated l1.box l2.box ∨ temporalDisjoint l1.period l2.period

/-- Theorem 5: 4D compatibility strictly prevents lease conflict. -/
theorem compatible_not_conflict (l1 l2 : UsufructLease)
    (h : leasesCompatible l1 l2) : ¬ leasesConflict l1 l2 := by
  intro hc
  cases h with
  | inl hs => exact hc.1 hs
  | inr ht => exact hc.2 ht

/-- Theorem 6: A sequential lease renewal starting at or after the prior lease ends
    is always 4D-compatible even on the exact same 3D parcel. -/
theorem sequential_renewal_compatible (l1 l2 : UsufructLease)
    (hSeq : l1.period.tEnd ≤ l2.period.tStart) : leasesCompatible l1 l2 :=
  Or.inr (Or.inl hSeq)

/-- Theorem 7: Compatibility is symmetric. -/
theorem leasesCompatible_symm {l1 l2 : UsufructLease}
    (h : leasesCompatible l1 l2) : leasesCompatible l2 l1 := by
  cases h with
  | inl hs => exact Or.inl (spatiallySeparated_symm hs)
  | inr ht => exact Or.inr (temporalDisjoint_symm ht)

/-! ## 3. Rent Dissipation vs Bounded-Lease Welfare Threshold (Integer-Scaled) -/

/-- Discrete economic comparison using exact integer arithmetic (avoiding rounding):
    Suppose a lunar or orbital resource generates gross surplus `V`,
    perpetual-claim racing dissipates fraction `d_perm / S` of surplus (Tullock contest),
    while bounded usufruct lease incurs administrative + monitoring cost `C_adm`
    and smaller residual contest dissipation `d_lease / S`.

    Net welfare under perpetual claim:  W_perm  = V * (S - d_perm)
    Net welfare under bounded lease:    W_lease = V * (S - d_lease) - C_adm * S
-/
def welfarePerpetual (V S dPerm : Nat) : Nat :=
  V * (S - dPerm)

def welfareBounded (V S dLease CAdm : Nat) : Int :=
  (V : Int) * ((S : Int) - (dLease : Int)) - (CAdm : Int) * (S : Int)

/-- Theorem 8: Bounded-lease usufruct strictly dominates perpetual de facto claim
    whenever the saved rent dissipation strictly exceeds registry administration cost:
      C_adm * S < V * (d_perm - d_lease). -/
theorem bounded_dominates_perpetual
    (V S dPerm dLease CAdm : Nat)
    (hd : dLease ≤ dPerm)
    (hS : dPerm ≤ S)
    (hThreshold : (CAdm : Int) * (S : Int) < (V : Int) * ((dPerm : Int) - (dLease : Int))) :
    (welfarePerpetual V S dPerm : Int) < welfareBounded V S dLease CAdm := by
  unfold welfarePerpetual welfareBounded
  have hSub : ((S - dPerm : Nat) : Int) = (S : Int) - (dPerm : Int) := by
    omega
  rw [Int.natCast_mul, hSub, Int.mul_sub]
  have hL : (V : Int) * ((S : Int) - (dLease : Int)) = (V : Int) * (S : Int) - (V : Int) * (dLease : Int) :=
    Int.mul_sub (V : Int) (S : Int) (dLease : Int)
  have hD : (V : Int) * ((dPerm : Int) - (dLease : Int)) = (V : Int) * (dPerm : Int) - (V : Int) * (dLease : Int) :=
    Int.mul_sub (V : Int) (dPerm : Int) (dLease : Int)
  omega

/-! ## 4. Asymmetric Nash Bargaining Payoff Bounds (Scaled Basis Points) -/

/-- Integer-scaled asymmetric Nash bargaining payoff for player 1 (early autonomous
    AI-robotic settler) and player 2 (latecomer state/human polity):
      u1 = d1 + alpha * (W - d1 - d2) / scale
      u2 = d2 + (scale - alpha) * (W - d1 - d2) / scale
    where `0 ≤ alpha ≤ scale`, `scale > 0`, and `d1 + d2 ≤ W`. -/
def nashPayoff1 (W d1 d2 alpha scale : Int) : Int :=
  d1 + (alpha * (W - d1 - d2)) / scale

def nashPayoff2 (W d1 d2 alpha scale : Int) : Int :=
  d2 + ((scale - alpha) * (W - d1 - d2)) / scale

/-- Theorem 9 (Individual Rationality for Early Settler):
    With non-negative surplus and `alpha ≥ 0`, player 1 earns at least its outside option d1. -/
theorem nashPayoff1_ge_disagreement
    (W d1 d2 alpha scale : Int)
    (hSurplus : 0 ≤ W - d1 - d2)
    (hAlpha : 0 ≤ alpha)
    (hScale : 0 < scale) :
    d1 ≤ nashPayoff1 W d1 d2 alpha scale := by
  unfold nashPayoff1
  have hNum : 0 ≤ alpha * (W - d1 - d2) := Int.mul_nonneg hAlpha hSurplus
  have hDiv : 0 ≤ (alpha * (W - d1 - d2)) / scale := Int.ediv_nonneg hNum (Int.le_of_lt hScale)
  omega

/-- Theorem 10 (Individual Rationality for Latecomer):
    With non-negative surplus and `alpha ≤ scale`, player 2 earns at least its outside option d2. -/
theorem nashPayoff2_ge_disagreement
    (W d1 d2 alpha scale : Int)
    (hSurplus : 0 ≤ W - d1 - d2)
    (hAlphaLe : alpha ≤ scale)
    (hScale : 0 < scale) :
    d2 ≤ nashPayoff2 W d1 d2 alpha scale := by
  unfold nashPayoff2
  have hComp : 0 ≤ scale - alpha := by omega
  have hNum : 0 ≤ (scale - alpha) * (W - d1 - d2) := Int.mul_nonneg hComp hSurplus
  have hDiv : 0 ≤ ((scale - alpha) * (W - d1 - d2)) / scale := Int.ediv_nonneg hNum (Int.le_of_lt hScale)
  omega

/-- Theorem 11 (Feasibility / No Over-Allocation):
    Because integer floor division rounds down, u1 + u2 ≤ W always holds. -/
theorem nashPayoffs_feasible
    (W d1 d2 alpha scale : Int)
    (hScale : 0 < scale) :
    nashPayoff1 W d1 d2 alpha scale + nashPayoff2 W d1 d2 alpha scale ≤ W := by
  unfold nashPayoff1 nashPayoff2
  let S := W - d1 - d2
  have h1 : (alpha * S) / scale + ((scale - alpha) * S) / scale ≤
      (alpha * S + (scale - alpha) * S) / scale := by
    have hq1 : scale * ((alpha * S) / scale) ≤ alpha * S := by
      have := Int.mul_ediv_add_emod (alpha * S) scale
      have hm : 0 ≤ (alpha * S) % scale := Int.emod_nonneg _ (Int.ne_of_gt hScale)
      omega
    have hq2 : scale * (((scale - alpha) * S) / scale) ≤ (scale - alpha) * S := by
      have := Int.mul_ediv_add_emod ((scale - alpha) * S) scale
      have hm : 0 ≤ ((scale - alpha) * S) % scale := Int.emod_nonneg _ (Int.ne_of_gt hScale)
      omega
    have hsum_mul : scale * ((alpha * S) / scale + ((scale - alpha) * S) / scale) ≤
        alpha * S + (scale - alpha) * S := by
      rw [Int.mul_add]
      omega
    exact (Int.le_ediv_iff_mul_le hScale).mpr (by rw [Int.mul_comm]; exact hsum_mul)
  have h2 : alpha * S + (scale - alpha) * S = scale * S := by
    have := Int.add_mul alpha (scale - alpha) S
    have hsum : alpha + (scale - alpha) = scale := by omega
    rw [hsum] at this
    exact this.symm
  rw [h2] at h1
  have h3 : (scale * S) / scale = S := Int.mul_ediv_cancel_left S (Int.ne_of_gt hScale)
  rw [h3] at h1
  dsimp only [S] at h1
  omega

/-- Theorem 12 (Harberger Self-Assessed Tax Holding Condition):
    An incumbent holds a parcel under a Harberger tax rate `tau` iff the private
    use-value flow `v_priv` is at least the tax payment `tau * p_self / scale`. -/
def harbergerHoldProfitable (vPriv pSelf tau scale : Int) : Prop :=
  (tau * pSelf) / scale ≤ vPriv

theorem harberger_overvaluation_discouraged
    (vPriv pSelf tau scale : Int)
    (hOver : vPriv < (tau * pSelf) / scale) :
    ¬ harbergerHoldProfitable vPriv pSelf tau scale := by
  unfold harbergerHoldProfitable
  omega

end ExtraterrestrialCadastre
