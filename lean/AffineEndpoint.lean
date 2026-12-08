import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

open Filter
open scoped Topology

namespace ExteriorTower.Affine

/-- A lower bound for the limiting per-block logarithmic growth rate. The finite
mass inequality is required only eventually. The coefficient of its second
term may be any nonnegative constant. The sequence need not be monotone. -/
theorem mass_forces_log_growth {u : ℕ → ℝ} {a γ B ℓ : ℝ}
    (hγ : 0 < γ) (hB : 0 ≤ B)
    (hu : Tendsto (fun n : ℕ => u n / (n : ℝ)) atTop (𝓝 ℓ))
    (hmass : ∀ᶠ n : ℕ in atTop, 1 ≤ Real.exp ((n : ℝ) * (-γ)) +
      B * Real.exp ((n : ℝ) * a + 2 * u n)) :
    0 ≤ a + 2 * ℓ := by
  by_contra! hneg
  let q : ℝ := (a + 2 * ℓ) / 2
  have hq : q < 0 := by dsimp [q]; linarith
  have hconv : Tendsto (fun n : ℕ => a + 2 * (u n / (n : ℝ)))
      atTop (𝓝 (a + 2 * ℓ)) := tendsto_const_nhds.add (tendsto_const_nhds.mul hu)
  have hsmall := (tendsto_order.1 hconv).2 q (by dsimp [q]; linarith)
  have decay (s : ℝ) (hs : s < 0) :
      Tendsto (fun n : ℕ => Real.exp ((n : ℝ) * s)) atTop (𝓝 0) := by
    simpa only [Real.exp_nat_mul] using
      (tendsto_pow_atTop_nhds_zero_of_lt_one (Real.exp_pos s).le
        (show Real.exp s < 1 by simpa using hs))
  have hdecay : Tendsto (fun n : ℕ => Real.exp ((n : ℝ) * (-γ)) +
      B * Real.exp ((n : ℝ) * q)) atTop (𝓝 0) := by
    simpa using (decay (-γ) (by linarith)).add ((decay q hq).const_mul B)
  have hbelow := (tendsto_order.1 hdecay).2 1 (by norm_num)
  have hfalse : ∀ᶠ _n : ℕ in atTop, False := by
    filter_upwards [hmass, hsmall, hbelow, eventually_gt_atTop (0 : ℕ)]
      with n hm hs hb hn
    have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
    have he : (n : ℝ) * a + 2 * u n ≤ (n : ℝ) * q := calc
      (n : ℝ) * a + 2 * u n = (n : ℝ) * (a + 2 * (u n / (n : ℝ))) := by
        field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left (le_of_lt hs) hn'.le
    exact (not_lt_of_ge hm) ((add_le_add le_rfl
      (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr he) hB)).trans_lt hb)
  exact hfalse.exists.choose_spec

/-- Quantitative form of the affine endpoint implication. The sequence
`M h` denotes the peak at length `b*h*N`. The normalised log limit encodes
a radius `R` at rate `b*N` per block. -/
theorem endpoint_lower_bound {b N : ℕ} (hb : 0 < b) (hN : 0 < N)
    {γ c R : ℝ} (hγ : 0 < γ) (hc : 0 < c) (hc1 : c < 1) (hR : 0 < R)
    {M : ℕ → ℝ} (hM : ∀ h, 0 < M h)
    (hlim : Tendsto (fun h : ℕ => Real.log (M h) / (h : ℝ))
      atTop (𝓝 ((b : ℝ) * (N : ℝ) * Real.log R)))
    (hmass : ∀ᶠ h : ℕ in atTop,
      1 ≤ Real.exp ((h : ℝ) * (-(γ * b))) + (b : ℝ) * (c ^ h * (M h) ^ 2)) :
    c ^ (-(1 : ℝ) / (2 * (b : ℝ) * (N : ℝ))) ≤ R ∧ 1 < R := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hmass' : ∀ᶠ h : ℕ in atTop, 1 ≤ Real.exp ((h : ℝ) * (-(γ * b))) +
      (b : ℝ) * Real.exp ((h : ℝ) * Real.log c + 2 * Real.log (M h)) := by
    filter_upwards [hmass] with h hh
    simpa only [Real.exp_add, Real.exp_nat_mul, Real.exp_log hc, two_mul,
      Real.exp_log (hM h), pow_two] using hh
  have h := mass_forces_log_growth (mul_pos hγ hb') hb'.le hlim hmass'
  have hden : 0 < 2 * (b : ℝ) * (N : ℝ) := by positivity
  have hlog : -Real.log c / (2 * (b : ℝ) * (N : ℝ)) ≤ Real.log R := by
    apply (div_le_iff₀ hden).2
    nlinarith only [h]
  constructor
  · rw [Real.rpow_def_of_pos hc, ← Real.exp_log hR]
    apply Real.exp_le_exp.mpr
    convert hlog using 1
    ring
  · apply (Real.log_pos_iff hR.le).1
    have hcneg := Real.log_neg hc hc1
    exact lt_of_lt_of_le (div_pos (neg_pos.mpr hcneg) hden) hlog

/-- The paper's endpoint implication in terms of the global nth-root limit.
Here `M n` is the peak at length `n`, before passing to the block subsequence. -/
theorem endpoint_from_root_limit {b N : ℕ} (hb : 0 < b) (hN : 0 < N)
    {γ c R : ℝ} (hγ : 0 < γ) (hc : 0 < c) (hc1 : c < 1) (hR : 0 < R)
    {M : ℕ → ℝ} (hM : ∀ n, 0 < M n)
    (hlim : Tendsto (fun n : ℕ => M n ^ (1 / (n : ℝ))) atTop (𝓝 R))
    (hmass : ∀ᶠ h : ℕ in atTop, 1 ≤ Real.exp ((h : ℝ) * (-(γ * b))) +
      (b : ℝ) * (c ^ h * (M (h * (b * N))) ^ 2)) :
    c ^ (-(1 : ℝ) / (2 * (b : ℝ) * (N : ℝ))) ≤ R ∧ 1 < R := by
  have hseq : Tendsto (fun h : ℕ => h * (b * N)) atTop atTop := by
    apply tendsto_atTop.2
    intro k
    exact (eventually_ge_atTop k).mono fun h hk =>
      hk.trans (Nat.le_mul_of_pos_right h (Nat.mul_pos hb hN))
  have hlog := (Real.continuousAt_log hR.ne').tendsto.comp (hlim.comp hseq)
  apply endpoint_lower_bound hb hN hγ hc hc1 hR (fun h => hM (h * (b * N))) _ hmass
  apply (hlog.const_mul ((b : ℝ) * (N : ℝ))).congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with h hh
  change (b : ℝ) * (N : ℝ) *
      Real.log (M (h * (b * N)) ^ (1 / ((h * (b * N) : ℕ) : ℝ))) =
    Real.log (M (h * (b * N))) / (h : ℝ)
  rw [Real.log_rpow (hM _)]
  push_cast
  have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast hb.ne'
  have hN' : (N : ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  have hh' : (h : ℝ) ≠ 0 := by exact_mod_cast hh.ne'
  field_simp

#print axioms endpoint_from_root_limit
#print axioms mass_forces_log_growth
#print axioms endpoint_lower_bound

end ExteriorTower.Affine