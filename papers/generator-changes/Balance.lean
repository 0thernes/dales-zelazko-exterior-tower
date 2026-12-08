import Mathlib

/-!
Two analytic steps in the generator-change argument. The exterior sampling
bound, the construction of its Hilbert fibers, and their singular values are
supplied in the accompanying paper. These lemmas check the optimization of the
exponential bound and the limit passage in the two-sided singular-value bound.
-/

namespace GeneratorChanges

open Filter
open scoped Topology

/-- A bound on each extreme atom gives the square-root concentration estimate. -/
theorem concentration_sq {L Q M : ℝ} (hL : 0 < L) (hM : 0 ≤ M)
    (hmgf : ∀ t : ℝ, 0 ≤ t → t * M ≤ Q + L * t ^ 2 / 8) :
    2 * M ^ 2 ≤ L * Q := by
  have h := hmgf (4 * M / L) (by positivity)
  field_simp [ne_of_gt hL] at h
  nlinarith [mul_pos hL hL, sq_nonneg L]

/-- In log-per-letter coordinates any vanishing sector error disappears
after a determinant-normalized change of generators. -/
theorem determinant_squeeze {a y err : ℕ → ℝ} {radius logScale : ℝ}
    (ha : Tendsto a atTop (𝓝 radius))
    (he : Tendsto err atTop (𝓝 (0 : ℝ)))
    (lo : ∀ n, a n + logScale - err n ≤ y n)
    (hi : ∀ n, y n ≤ a n + logScale + err n) :
    Tendsto y atTop (𝓝 (radius + logScale)) := by
  have base : Tendsto (fun n ↦ a n + logScale) atTop (𝓝 (radius + logScale)) :=
    ha.add tendsto_const_nhds
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le _ _ lo hi
  · simpa using base.sub he
  · simpa using base.add he

#print axioms concentration_sq
#print axioms determinant_squeeze

end GeneratorChanges
