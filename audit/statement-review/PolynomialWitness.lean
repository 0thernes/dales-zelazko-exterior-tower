import JustInfinite
import Mathlib.RingTheory.AdjoinRoot

/-! A non-vacuity witness and a false strengthening of the Zorn theorem.
The algebra here has no topology. -/

namespace ExteriorTower.StatementReview

variable (K : Type*) [Field K]

theorem polynomial_inputs :
    (∀ I : Ideal (Polynomial K), I.IsTwoSided →
      Module.Finite K (Polynomial K ⧸ I.restrictScalars K) → I.FG) ∧
    ¬ Module.Finite K
      (Polynomial K ⧸ (⊥ : Ideal (Polynomial K)).restrictScalars K) := by
  constructor
  · exact fun I _ _ => IsNoetherian.noetherian I
  · intro h
    let e := Submodule.quotEquivOfEqBot ((⊥ : Ideal (Polynomial K)).restrictScalars K) rfl
    exact Polynomial.not_finite (Module.Finite.of_surjective e.toLinearMap e.surjective)

theorem polynomial_cofinite_of_ne_bot (J : Ideal (Polynomial K)) (hJ : J ≠ ⊥) :
    Module.Finite K (Polynomial K ⧸ J.restrictScalars K) := by
  obtain ⟨f, rfl⟩ := Submodule.IsPrincipal.principal J
  have hf : f ≠ 0 := by
    rintro rfl
    exact hJ (by simp)
  exact Module.Finite.of_basis (AdjoinRoot.powerBasis hf).basis

theorem zero_not_maximal : ¬ (⊥ : Ideal (Polynomial K)).IsMaximal := by
  intro h
  exact Polynomial.not_isField K ((Ring.isField_iff_maximal_bot).mpr h)

theorem polynomial_output :
    ∃ Q : Ideal (Polynomial K), Q.IsTwoSided ∧
      ¬ Module.Finite K (Polynomial K ⧸ Q.restrictScalars K) ∧
      (∀ J : Ideal (Polynomial K), Q < J → J.IsTwoSided →
        Module.Finite K (Polynomial K ⧸ J.restrictScalars K)) ∧ ¬ Q.IsMaximal := by
  obtain ⟨hfg, hinf⟩ := polynomial_inputs K
  obtain ⟨Q, _, htwo, hinfQ, hmax⟩ := exists_maximal_infinite_codim
    hfg ⊥ inferInstance hinf
  have hQ : Q = ⊥ := by
    by_contra h
    exact hinfQ (polynomial_cofinite_of_ne_bot K Q h)
  exact ⟨Q, htwo, hinfQ, hmax, hQ ▸ zero_not_maximal K⟩

end ExteriorTower.StatementReview
