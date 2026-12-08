import Mathlib.Algebra.Algebra.Operations
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Exact-length products of subspaces, normalized on the right by an invertible generator. -/
namespace ExteriorTower

variable {K A : Type*} [Field K] [Ring A] [Algebra K A]

/-- The one-dimensional span of a unit is invertible under subspace multiplication. -/
noncomputable def generatorLine (K : Type*) [Field K] {A : Type*} [Ring A] [Algebra K A]
    (x : Aˣ) : (Submodule K A)ˣ :=
  Units.map (Submodule.spanSingleton K).toMonoidHom x

/-- The exact-length word span multiplied on the right by the inverse power of the generator. -/
noncomputable def normalizedSpan (V : Submodule K A) (x : Aˣ) (n : ℕ) : Submodule K A :=
  V ^ n * ↑((generatorLine K x ^ n)⁻¹)

private theorem recover_power (V : Submodule K A) (x : Aˣ) (n : ℕ) :
    normalizedSpan V x n * ↑(generatorLine K x ^ n) = V ^ n := by
  rw [normalizedSpan, mul_assoc, Units.inv_mul, mul_one]

/-- A plateau in the normalized spans determines every later unnormalized power exactly. -/
theorem power_eq_of_normalized_plateau (V : Submodule K A) (x : Aˣ) {n : ℕ}
    (h : normalizedSpan V x n = normalizedSpan V x (n + 1)) (m : ℕ) :
    V ^ (n + m) = V ^ n * ↑(generatorLine K x ^ m) := by
  let X := generatorLine K x
  have step : V ^ (n + 1) = V ^ n * ↑X := by
    calc
      V ^ (n + 1) = normalizedSpan V x (n + 1) * ↑(X ^ (n + 1)) := (recover_power V x _).symm
      _ = normalizedSpan V x n * ((↑(X ^ n) : Submodule K A) * ↑X) := by
        rw [← h, pow_succ, Units.val_mul]
      _ = _ := by rw [← mul_assoc, recover_power V x]
  induction m with
  | zero => simp
  | succ m ih =>
    calc
      V ^ (n + (m + 1)) = V * V ^ (n + m) := pow_succ' _ _
      _ = (V * V ^ n) * ↑(X ^ m) := by rw [ih, mul_assoc]
      _ = (V ^ n * ↑X) * ↑(X ^ m) := by rw [← pow_succ', step]
      _ = _ := by rw [mul_assoc, pow_succ' X, Units.val_mul]

/-- Once adjacent normalized spans coincide, every subsequent span equals the plateau. -/
theorem normalizedSpan_stable (V : Submodule K A) (x : Aˣ) {n : ℕ}
    (h : normalizedSpan V x n = normalizedSpan V x (n + 1)) (m : ℕ) :
    normalizedSpan V x (n + m) = normalizedSpan V x n := by
  let X := generatorLine K x
  have he : X ^ m * (X ^ (n + m))⁻¹ = (X ^ n)⁻¹ := by
    rw [pow_add, mul_inv_rev, ← mul_assoc, mul_inv_cancel, one_mul]
  unfold normalizedSpan
  rw [power_eq_of_normalized_plateau V x h m, mul_assoc, ← Units.val_mul, he]

/-- Containment of the distinguished unit gives an ascending normalized chain. -/
theorem normalizedSpan_monotone (V : Submodule K A) (x : Aˣ) (hx : (x : A) ∈ V) :
    Monotone (normalizedSpan V x) := by
  let X := generatorLine K x
  have hxV : (X : Submodule K A) ≤ V := by
    change Submodule.span K {(x : A)} ≤ V
    exact Submodule.span_le.mpr (Set.singleton_subset_iff.mpr hx)
  apply monotone_nat_of_le_succ
  intro n
  have he : X * (X ^ (n + 1))⁻¹ = (X ^ n)⁻¹ := by
    rw [pow_succ, mul_inv_rev, ← mul_assoc, mul_inv_cancel, one_mul]
  calc
    normalizedSpan V x n = (V ^ n * (↑X : Submodule K A)) * ↑((X ^ (n + 1))⁻¹) := by
      rw [mul_assoc, ← Units.val_mul, he]
      rfl
    _ ≤ (V ^ n * V) * ↑((X ^ (n + 1))⁻¹) := by gcongr
    _ = normalizedSpan V x (n + 1) := by
      rw [← pow_succ]
      rfl

/-- For a nonzero finite-dimensional algebra, a permanently stationary index occurs strictly
before the ambient dimension. For matrices of size d this gives the bound d² − 1. -/
theorem exists_stable_normalizedSpan [FiniteDimensional K A] [Nontrivial A]
    (V : Submodule K A) (x : Aˣ) (hx : (x : A) ∈ V) :
    ∃ n < Module.finrank K A, ∀ m, normalizedSpan V x (n + m) = normalizedSpan V x n := by
  let d := Module.finrank K A
  let U := normalizedSpan V x
  have hm := normalizedSpan_monotone V x hx
  suffices hp : ∃ n < d, U n = U (n + 1) by
    obtain ⟨n, hn, h⟩ := hp
    exact ⟨n, hn, normalizedSpan_stable V x h⟩
  by_contra! h
  have grow : ∀ i, i ≤ d → i + 1 ≤ Module.finrank K (U i) := by
    intro i
    induction i with
    | zero =>
      intro _
      have hz : U 0 = (1 : Submodule K A) := by simp [U, normalizedSpan]
      rw [hz, Submodule.one_eq_span, finrank_span_singleton (one_ne_zero : (1 : A) ≠ 0)]
    | succ i ih =>
      intro hi
      have hi' : i < d := by omega
      have hl := Submodule.finrank_lt_finrank_of_lt
        (lt_of_le_of_ne (hm (Nat.le_succ i)) (h i hi'))
      change Module.finrank K (U i) < Module.finrank K (U (i + 1)) at hl
      have hp := ih (by omega)
      omega
  have lower := grow d (le_refl _)
  have upper := Submodule.finrank_le (U d)
  change Module.finrank K (U d) ≤ d at upper
  omega

#print axioms power_eq_of_normalized_plateau
#print axioms normalizedSpan_stable
#print axioms normalizedSpan_monotone
#print axioms exists_stable_normalizedSpan

end ExteriorTower
