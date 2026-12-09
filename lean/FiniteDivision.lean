import Mathlib.Analysis.Normed.Algebra.GelfandFormula
import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.Analysis.Normed.Module.RieszLemma
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.RingTheory.Jacobson.Ideal
import Mathlib.RingTheory.Artinian.Module
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.RingTheory.AdjoinRoot
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-!
# Bounded principal division and truncated polynomial algebras

Let `A` be a complete unital complex normed algebra. If every element is a scalar
modulo its Jacobson radical, and this radical is generated as a left ideal by
one element, then `A` is a truncated complex polynomial algebra. Its dimension
determines the exponent. The proof uses the open mapping theorem, the spectral
radius formula and Riesz's lemma. The starting algebra may be noncommutative.
-/

namespace ExteriorTower

variable {A : Type*} [NormedRing A] [NormedAlgebra ℂ A]

/-- Span of the first `n` powers, starting with the identity. -/
noncomputable def powerSpan (x : A) (n : ℕ) : Submodule ℂ A :=
  Submodule.span ℂ (Set.range fun i : Fin n => x ^ (i : ℕ))

private theorem powerSpan_step (x : A) (n : ℕ) :
    powerSpan x n ≤ powerSpan x (n + 1) :=
  Submodule.span_mono <| by
    rintro _ ⟨i, rfl⟩
    exact ⟨i.castSucc, rfl⟩

/-- Iterating pointwise bounded division controls the last coefficient. -/
theorem principal_division_iterate (x : A) {C : ℝ} (hC : 0 ≤ C)
    (divide : ∀ a : A, ∃ c : ℂ, ∃ b : A,
      a = algebraMap ℂ A c + b * x ∧ ‖b‖ ≤ C * ‖a‖)
    (a : A) (n : ℕ) :
    ∃ d ∈ powerSpan x n, ∃ b : A, a = d + b * x ^ n ∧ ‖b‖ ≤ C ^ n * ‖a‖ := by
  induction n with
  | zero => exact ⟨0, Submodule.zero_mem _, a, by simp, by simp⟩
  | succ n ih =>
    obtain ⟨d, hd, b, ha, hb⟩ := ih
    obtain ⟨c, z, he, hz⟩ := divide b
    have hp : x ^ n ∈ powerSpan x (n+1) := Submodule.subset_span ⟨Fin.last n, rfl⟩
    refine ⟨d + c • x ^ n, Submodule.add_mem _ (powerSpan_step x n hd)
      (Submodule.smul_mem _ c hp), z, ?_, ?_⟩
    · rw [ha, he, add_mul, Algebra.smul_def, mul_assoc, ← pow_succ', add_assoc]
    · calc ‖z‖ ≤ C * ‖b‖ := hz
           _ ≤ C * (C ^ n * ‖a‖) := mul_le_mul_of_nonneg_left hb hC
           _ = _ := by rw [pow_succ']; ring

/-- A strict contraction at any word length forces the finite power span to exhaust the algebra. -/
theorem powerSpan_eq_top_of_contraction (x : A) {C : ℝ} (hC : 0 ≤ C)
    (divide : ∀ a : A, ∃ c : ℂ, ∃ b : A,
      a = algebraMap ℂ A c + b * x ∧ ‖b‖ ≤ C * ‖a‖)
    (n : ℕ) (hc : C^n * ‖x^n‖ < 1) : powerSpan x n = ⊤ := by
  classical
  by_contra h
  have : FiniteDimensional ℂ (powerSpan x n) :=
    FiniteDimensional.span_of_finite ℂ (Set.finite_range _)
  have hex : ∃ a : A, a ∉ powerSpan x n := by
    by_contra! hall
    exact h (eq_top_iff.mpr fun a _ => hall a)
  obtain ⟨r, hlow, hhigh⟩ := exists_between hc
  obtain ⟨a, _, hnorm, hsep⟩ := riesz_lemma_of_lt_one
    (powerSpan x n).isClosed_of_finiteDimensional hex hhigh
  obtain ⟨d, hd, b, ha, hb⟩ := principal_division_iterate x hC divide a n
  have he : a - d = b * x^n := by rw [ha, add_sub_cancel_left]
  refine (not_lt_of_ge (hsep d hd)) ?_
  rw [he]
  exact ((norm_mul_le _ _).trans
    (mul_le_mul_of_nonneg_right (by simpa [hnorm] using hb : ‖b‖ ≤ C^n) (norm_nonneg _))).trans_lt hlow

/-- Open mapping supplies the coefficient bound from algebraic division alone. -/
theorem principal_division_bounded [CompleteSpace A] (x : A)
    (surj : ∀ a : A, ∃ c : ℂ, ∃ b : A, a = algebraMap ℂ A c + b * x) :
    ∃ C > (0 : ℝ), ∀ a : A, ∃ c : ℂ, ∃ b : A,
      a = algebraMap ℂ A c + b * x ∧ ‖b‖ ≤ C * ‖a‖ := by
  let f := (algebraMapCLM ℂ A).coprod ((ContinuousLinearMap.mul ℂ A).flip x)
  have hf : Function.Surjective f := by
    intro a
    obtain ⟨c, b, ha⟩ := surj a
    exact ⟨(c,b), ha.symm⟩
  obtain ⟨C, hC, hc⟩ := f.exists_preimage_norm_le hf
  refine ⟨C, hC, fun a => ?_⟩
  obtain ⟨z, hz, hnorm⟩ := hc a
  exact ⟨z.1, z.2, hz.symm, (norm_snd_le z).trans hnorm⟩

private theorem contraction_of_radius_zero [CompleteSpace A] {x : A}
    (hx : spectralRadius ℂ x = 0) {C : ℝ} (hC : 0 < C) :
    ∃ n : ℕ, C^n * ‖x^n‖ < 1 := by
  have h := spectrum.pow_norm_pow_one_div_tendsto_nhds_spectralRadius x
  rw [hx] at h
  have hreal : Filter.Tendsto (fun n : ℕ => ‖x^n‖ ^ (1 / (n : ℝ))) Filter.atTop (nhds 0) := by
    simpa [Function.comp_def, ENNReal.toReal_ofReal (Real.rpow_nonneg (norm_nonneg _) _)] using
      (ENNReal.tendsto_toReal ENNReal.zero_ne_top).comp h
  obtain ⟨n, hn, hr⟩ := ((Filter.eventually_ge_atTop (1 : ℕ)).and
    (hreal.eventually_lt_const (inv_pos.mpr hC))).exists
  have hn0 : n ≠ 0 := by omega
  have hp := pow_lt_pow_left₀ hr (Real.rpow_nonneg (norm_nonneg _) _) hn0
  have hpow : (‖x^n‖ ^ (1 / (n : ℝ))) ^ n = ‖x^n‖ := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (norm_nonneg _), one_div_mul_cancel (by exact_mod_cast hn0), Real.rpow_one]
  rw [hpow, inv_pow] at hp
  exact ⟨n, (lt_inv_mul_iff₀ (pow_pos hC n)).mp (by simpa only [mul_one] using hp)⟩

/-- A quasinilpotent single element with scalar-plus-left-multiple division
forces finite dimension in a complete, possibly noncommutative complex algebra. -/
theorem finite_of_principal_division_radius_zero [CompleteSpace A] (x : A)
    (hx : spectralRadius ℂ x = 0)
    (divide : ∀ a : A, ∃ c : ℂ, ∃ b : A, a = algebraMap ℂ A c + b * x) :
    FiniteDimensional ℂ A := by
  classical
  obtain ⟨C, hC, hc⟩ := principal_division_bounded x divide
  obtain ⟨n, hn⟩ := contraction_of_radius_zero hx hC
  have hspan := powerSpan_eq_top_of_contraction x hC.le hc n hn
  have : FiniteDimensional ℂ (powerSpan x n) :=
    FiniteDimensional.span_of_finite ℂ (Set.finite_range _)
  exact Module.Finite.of_surjective (powerSpan x n).subtype fun a =>
    ⟨⟨a, by rw [hspan]; trivial⟩, rfl⟩

/-- A Jacobson-radical perturbation of the identity has a two-sided inverse,
also in a noncommutative ring. -/
private theorem unit_of_difference_in_radical {R : Type*} [Ring R] (u : R)
    (hu : u - 1 ∈ Ring.jacobson R) : IsUnit u := by
  let J := Ring.jacobson R
  have leftInv (v : R) (hv : v - 1 ∈ J) : ∃ s, s * v = 1 := by
    obtain ⟨s, hs⟩ := Ideal.exists_mul_sub_mem_of_sub_one_mem_jacobson
      v (show v - 1 ∈ Ideal.jacobson (⊥ : Ideal R) by rwa [Ideal.jacobson_bot])
    exact ⟨s, sub_eq_zero.mp (show s * v - 1 = 0 from hs)⟩
  obtain ⟨s, hs⟩ := leftInv u hu
  have hsJ : s - 1 ∈ J := by
    have hneg := J.neg_mem (J.mul_mem_left s hu)
    simpa [mul_sub, hs] using hneg
  obtain ⟨t, ht⟩ := leftInv s hsJ
  exact isUnit_iff_exists.mpr ⟨s, (left_inv_eq_right_inv ht hs) ▸ ht, hs⟩

/-- In a complex normed algebra every Jacobson radical element has spectral radius zero. -/
theorem radius_zero_of_mem_jacobson (x : A) (hx : x ∈ Ring.jacobson A) :
    spectralRadius ℂ x = 0 := by
  rw [spectralRadius_eq_of_unital]
  apply le_antisymm _ bot_le
  refine iSup₂_le fun c hc => ?_
  have hzero : c = 0 := by
    by_contra hne
    apply (spectrum.notMem_iff.mpr ?_) hc
    let q := algebraMap ℂ A
    have hu : IsUnit (1 - q c⁻¹ * x) := by
      apply unit_of_difference_in_radical
      simpa using (Ring.jacobson A).neg_mem ((Ring.jacobson A).mul_mem_left (q c⁻¹) hx)
    have hcunit : IsUnit (q c) := (isUnit_iff_ne_zero.mpr hne).map q
    have he : q c * (1 - q c⁻¹ * x) = q c - x := by
      rw [mul_sub, mul_one, ← mul_assoc, ← map_mul, mul_inv_cancel₀ hne, map_one, one_mul]
    exact he ▸ hcunit.mul hu
  simp [hzero]

private theorem divide_of_principal_radical (x : A)
    (hlocal : ∀ a : A, ∃ c : ℂ, a - algebraMap ℂ A c ∈ Ring.jacobson A)
    (hprincipal : Ring.jacobson A = Ideal.span {x}) (a : A) :
    ∃ c : ℂ, ∃ b : A, a = algebraMap ℂ A c + b * x := by
  obtain ⟨c, hc⟩ := hlocal a
  rw [hprincipal] at hc
  obtain ⟨b, hb⟩ := Ideal.mem_span_singleton'.mp hc
  exact ⟨c, b, by rw [hb]; abel⟩

/-- Local principal-radical case. Surjectivity of the scalar-plus-radical
decomposition and algebraic left generation yield finite dimension. -/
theorem finite_of_principal_radical [CompleteSpace A] (x : A)
    (hlocal : ∀ a : A, ∃ c : ℂ, a - algebraMap ℂ A c ∈ Ring.jacobson A)
    (hprincipal : Ring.jacobson A = Ideal.span {x}) : FiniteDimensional ℂ A := by
  apply finite_of_principal_division_radius_zero x
  · apply radius_zero_of_mem_jacobson
    rw [hprincipal]
    exact Ideal.subset_span (Set.mem_singleton _)
  · exact divide_of_principal_radical x hlocal hprincipal

/-- At any contraction length the complex dimension is at most that length. -/
theorem finrank_le_of_contraction (x : A) {C : ℝ} (hC : 0 ≤ C)
    (divide : ∀ a : A, ∃ c : ℂ, ∃ b : A,
      a = algebraMap ℂ A c + b * x ∧ ‖b‖ ≤ C * ‖a‖)
    (n : ℕ) (hc : C^n * ‖x^n‖ < 1) : Module.finrank ℂ A ≤ n := by
  simpa using
    (finrank_le_of_span_eq_top (v := fun i : Fin n => x ^ (i : ℕ))
      (powerSpan_eq_top_of_contraction x hC divide n hc))

/-- A finite-dimensional algebra has nilpotent Jacobson radical. -/
theorem nilpotent_of_mem_jacobson [FiniteDimensional ℂ A] {x : A}
    (hx : x ∈ Ring.jacobson A) : IsNilpotent x := by
  let : IsArtinianRing A := isArtinian_of_tower ℂ inferInstance
  obtain ⟨n, hn⟩ := (IsSemiprimaryRing.isNilpotent (R := A))
  exact ⟨n, by simpa [hn] using Ideal.pow_mem_pow hx n⟩

open Polynomial in
/-- The full algebra has a polynomial presentation by one power relation.
The exponent can vanish for the zero algebra. -/
theorem exists_truncated_polynomial_of_principal_radical [CompleteSpace A] (x : A)
    (hlocal : ∀ a : A, ∃ c : ℂ, a - algebraMap ℂ A c ∈ Ring.jacobson A)
    (hprincipal : Ring.jacobson A = Ideal.span {x}) :
    ∃ m : ℕ, Nonempty ((Polynomial ℂ ⧸ Ideal.span {(X : Polynomial ℂ)^m}) ≃ₐ[ℂ] A) := by
  have hx : x ∈ Ring.jacobson A := by rw [hprincipal]; exact Ideal.mem_span_singleton_self _
  let := finite_of_principal_radical x hlocal hprincipal
  obtain ⟨k, hk⟩ := nilpotent_of_mem_jacobson hx
  have divide := divide_of_principal_radical x hlocal hprincipal
  let f := (aeval x : Polynomial ℂ →ₐ[ℂ] A)
  obtain ⟨C, hC, hc⟩ := principal_division_bounded x divide
  have hsurj : Function.Surjective f := by
    have hs : powerSpan x k ≤ LinearMap.range f.toLinearMap := by
      apply Submodule.span_le.mpr
      rintro _ ⟨i, rfl⟩
      exact ⟨X^(i : ℕ), by simp [f]⟩
    intro a
    obtain ⟨d, hd, b, ha, _⟩ := principal_division_iterate x hC.le hc a k
    rw [hk, mul_zero, add_zero] at ha
    exact hs (ha ▸ hd)
  have hd : minpoly ℂ x ∣ (X : Polynomial ℂ)^k := minpoly.dvd ℂ x (by simp [hk])
  obtain ⟨m, _, hm⟩ := (dvd_prime_pow prime_X k).mp hd
  have he : RingHom.ker f = Ideal.span {(X : Polynomial ℂ)^m} := by
    change RingHom.ker (aeval x) = _
    rw [minpoly.ker_aeval_eq_span_minpoly]
    exact Ideal.span_singleton_eq_span_singleton.mpr hm
  refine ⟨m, ?_⟩
  rw [← he]
  exact ⟨Ideal.quotientKerAlgEquivOfSurjective hsurj⟩

open Polynomial in
/-- Classification up to complex algebra isomorphism. Nontriviality forces a positive exponent. -/
theorem principal_radical_iff_truncated_polynomial [CompleteSpace A] [Nontrivial A] :
    ((∀ a : A, ∃ c : ℂ, a - algebraMap ℂ A c ∈ Ring.jacobson A) ∧
      ∃ x : A, Ring.jacobson A = Ideal.span {x}) ↔
    ∃ m : ℕ, 0 < m ∧
      Nonempty ((Polynomial ℂ ⧸ Ideal.span {(X : Polynomial ℂ)^m}) ≃ₐ[ℂ] A) := by
  classical
  constructor
  · rintro ⟨hlocal, x, hprincipal⟩
    obtain ⟨m, ⟨e⟩⟩ := exists_truncated_polynomial_of_principal_radical x hlocal hprincipal
    refine ⟨m, ?_, ⟨e⟩⟩
    by_contra! hm
    obtain rfl := Nat.eq_zero_of_le_zero hm
    let J := Ideal.span {(X : Polynomial ℂ)^0}
    have h : (Ideal.Quotient.mk J) 1 = 0 :=
      Ideal.Quotient.eq_zero_iff_mem.mpr (by simp [J])
    exact one_ne_zero (by simpa using congrArg e h : (1 : A) = 0)
  · rintro ⟨m, _, ⟨e⟩⟩
    let J := Ideal.span {(X : Polynomial ℂ)^m}
    let f := e.toAlgHom.comp (Ideal.Quotient.mkₐ ℂ J)
    have hs : Function.Surjective f := e.surjective.comp (Ideal.Quotient.mkₐ_surjective ℂ J)
    let x := f X
    have hx : x^m = 0 := by
      have h : (Ideal.Quotient.mk J) ((X : Polynomial ℂ)^m) = 0 :=
        Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self _)
      simpa [x, f, ← map_pow] using congrArg e h
    have hcomm (a : A) : Commute a x := by
      obtain ⟨p, rfl⟩ := hs a
      exact (Commute.all p X).map f
    have hxJ : x ∈ Ring.jacobson A := by
      rw [← Ideal.jacobson_bot, Ideal.mem_jacobson_iff]
      intro y
      have hn : IsNilpotent (y * x) := ⟨m, by rw [(hcomm y).mul_pow, hx, mul_zero]⟩
      obtain ⟨z, _, hz⟩ := isUnit_iff_exists.mp hn.isUnit_add_one
      exact ⟨z, by simpa [mul_add, ← mul_assoc] using sub_eq_zero.mpr hz⟩
    have hspan : Ideal.span {x} ≤ Ring.jacobson A := Ideal.span_le.mpr (Set.singleton_subset_iff.mpr hxJ)
    have divide (a : A) : ∃ c : ℂ, ∃ b : A, a = b*x + algebraMap ℂ A c := by
      obtain ⟨p, rfl⟩ := hs a
      refine ⟨p.coeff 0, f p.divX, ?_⟩
      have hc : f (C (p.coeff 0)) = algebraMap ℂ A (p.coeff 0) := f.commutes _
      simpa only [map_add, map_mul, hc] using congrArg f p.divX_mul_X_add.symm
    constructor
    · intro a
      obtain ⟨c, b, ha⟩ := divide a
      exact ⟨c, by rw [ha, add_sub_cancel_right]; exact (Ring.jacobson A).mul_mem_left b hxJ⟩
    · refine ⟨x, le_antisymm ?_ hspan⟩
      intro a ha
      obtain ⟨c, b, he⟩ := divide a
      have hscalar : algebraMap ℂ A c ∈ Ring.jacobson A := by
        simpa [he] using (Ring.jacobson A).sub_mem ha ((Ring.jacobson A).mul_mem_left b hxJ)
      have hc : c = 0 := by
        by_contra hne
        exact (Ring.jacobson_lt_top A).ne ((Ring.jacobson A).eq_top_of_isUnit_mem hscalar
          ((isUnit_iff_ne_zero.mpr hne).map (algebraMap ℂ A)))
      rw [he, hc, map_zero, add_zero]
      exact Ideal.mem_span_singleton'.mpr ⟨b, rfl⟩

open Polynomial in
/-- The classification exponent is uniquely determined by the vector-space dimension. -/
theorem finrank_eq_truncation_exponent (m : ℕ)
    (e : (Polynomial ℂ ⧸ Ideal.span {(X : Polynomial ℂ)^m}) ≃ₐ[ℂ] A) :
    Module.finrank ℂ A = m := by
  rw [← e.toLinearEquiv.finrank_eq, finrank_quotient_span_eq_natDegree, natDegree_X_pow]

#print axioms finrank_eq_truncation_exponent

#print axioms principal_radical_iff_truncated_polynomial

#print axioms finrank_le_of_contraction
#print axioms nilpotent_of_mem_jacobson
#print axioms exists_truncated_polynomial_of_principal_radical

#print axioms powerSpan_eq_top_of_contraction
#print axioms finite_of_principal_division_radius_zero
#print axioms finite_of_principal_radical

end ExteriorTower
