import PhaseBound
import FiniteDivision
import AffineEndpoint
import WedgePlateau
import JustInfinite

/-! Literal public types and transitive axiom contracts for seven companion results.
Run on freshly compiled source modules with tools/replay_companion_contracts.py. -/

open Filter Polynomial
open scoped Topology

universe u v

-- Fix the meaning of the polynomial occurring in the first public bound.
example (r : ℝ) (n k : ℕ) :
    _root_.ExteriorTower.phasePolynomial r n k =
      ∑ i ∈ Finset.range (k + 1), (n.choose i : ℝ) * r ^ i := rfl

example : ∀ (u : ℕ → ℕ → ℝ) (q c : ℝ), 0 < q → 0 ≤ c →
    (∀ k, u 0 k ≤ 1) → (∀ n, u (n + 1) 0 ≤ q * u n 0) →
    (∀ n k, u (n + 1) (k + 1) ≤ q * u n (k + 1) + c * u n k) →
    ∀ n k, u n k ≤ q ^ n * _root_.ExteriorTower.phasePolynomial (c / q) n k :=
  @_root_.ExteriorTower.finite_phase_bound

example : ∀ (u : ℕ → ℕ → ℝ) (q c : ℝ), 0 < q → 0 ≤ c →
    (∀ k, u 0 k ≤ 1) → (∀ n, u (n + 1) 0 ≤ q * u n 0) →
    (∀ n k, u (n + 1) (k + 1) ≤ q * u n (k + 1) + c * u n k) →
    ∀ n k, u n k ≤ q ^ n * ((k + 1 : ℝ) * (1 + (n : ℝ) * (c / q)) ^ k) :=
  @_root_.ExteriorTower.finite_phase_polynomial_bound

example : ∀ {A : Type u} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]
    [Nontrivial A],
    ((∀ a : A, ∃ c : ℂ, a - algebraMap ℂ A c ∈ Ring.jacobson A) ∧
      ∃ x : A, Ring.jacobson A = Ideal.span {x}) ↔
    ∃ m : ℕ, 0 < m ∧
      Nonempty ((Polynomial ℂ ⧸ Ideal.span {(X : Polynomial ℂ)^m}) ≃ₐ[ℂ] A) :=
  @_root_.ExteriorTower.principal_radical_iff_truncated_polynomial

example : ∀ {A : Type u} [NormedRing A] [NormedAlgebra ℂ A] (m : ℕ),
    ((Polynomial ℂ ⧸ Ideal.span {(X : Polynomial ℂ)^m}) ≃ₐ[ℂ] A) →
    Module.finrank ℂ A = m :=
  @_root_.ExteriorTower.finrank_eq_truncation_exponent

example : ∀ {b N : ℕ}, 0 < b → 0 < N → ∀ {γ c R : ℝ},
    0 < γ → 0 < c → c < 1 → 0 < R → ∀ {M : ℕ → ℝ}, (∀ n, 0 < M n) →
    Tendsto (fun n : ℕ => M n ^ (1 / (n : ℝ))) atTop (𝓝 R) →
    (∀ᶠ h : ℕ in atTop, 1 ≤ Real.exp ((h : ℝ) * (-(γ * b))) +
      (b : ℝ) * (c ^ h * (M (h * (b * N))) ^ 2)) →
    c ^ (-(1 : ℝ) / (2 * (b : ℝ) * (N : ℝ))) ≤ R ∧ 1 < R :=
  @_root_.ExteriorTower.Affine.endpoint_from_root_limit

/-- info: 'ExteriorTower.finite_phase_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.finite_phase_bound

/-- info: 'ExteriorTower.finite_phase_polynomial_bound' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.finite_phase_polynomial_bound

/-- info: 'ExteriorTower.principal_radical_iff_truncated_polynomial' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.principal_radical_iff_truncated_polynomial

/-- info: 'ExteriorTower.finrank_eq_truncation_exponent' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.finrank_eq_truncation_exponent

/-- info: 'ExteriorTower.Affine.endpoint_from_root_limit' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.Affine.endpoint_from_root_limit

example : ∀ {K : Type u} {A : Type v} [Field K] [Ring A] [Algebra K A]
    [FiniteDimensional K A] [Nontrivial A] (V : Submodule K A) (x : Aˣ),
    (x : A) ∈ V → ∃ n < Module.finrank K A, ∀ m,
      ExteriorTower.normalizedSpan V x (n + m) = ExteriorTower.normalizedSpan V x n :=
  @ExteriorTower.exists_stable_normalizedSpan

/-- info: 'ExteriorTower.exists_stable_normalizedSpan' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms ExteriorTower.exists_stable_normalizedSpan

example : ∀ {k : Type u} {R : Type v} [Field k] [Ring R] [Algebra k R],
    (∀ I : Ideal R, I.IsTwoSided → Module.Finite k (R ⧸ I.restrictScalars k) → I.FG) →
    ∀ I : Ideal R, I.IsTwoSided → ¬ Module.Finite k (R ⧸ I.restrictScalars k) →
    ∃ Q : Ideal R, I ≤ Q ∧ Q.IsTwoSided ∧ ¬ Module.Finite k (R ⧸ Q.restrictScalars k) ∧
      ∀ J : Ideal R, Q < J → J.IsTwoSided → Module.Finite k (R ⧸ J.restrictScalars k) :=
  @_root_.ExteriorTower.exists_maximal_infinite_codim

/-- info: 'ExteriorTower.exists_maximal_infinite_codim' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms _root_.ExteriorTower.exists_maximal_infinite_codim
