import Mathlib.RingTheory.Ideal.Defs
import Mathlib.RingTheory.Finiteness.Basic
import Mathlib.Algebra.Algebra.RestrictScalars

namespace ExteriorTower

/-- The algebraic selection step of the PI paper: for any starting two-sided
ideal of infinite algebraic codimension, finite generation on the left of
cofinite two-sided ideals suffices to obtain a maximal infinite-codimension
extension. The last quantifier ranges over strictly larger two-sided ideals. -/
theorem exists_maximal_infinite_codim {k R : Type*} [Field k] [Ring R] [Algebra k R]
    (hfg : ∀ I : Ideal R, I.IsTwoSided → Module.Finite k (R ⧸ I.restrictScalars k) → I.FG)
    (I : Ideal R) (hI : I.IsTwoSided) (hinf : ¬ Module.Finite k (R ⧸ I.restrictScalars k)) :
    ∃ Q : Ideal R, I ≤ Q ∧ Q.IsTwoSided ∧ ¬ Module.Finite k (R ⧸ Q.restrictScalars k) ∧
      ∀ J : Ideal R, Q < J → J.IsTwoSided → Module.Finite k (R ⧸ J.restrictScalars k) := by
  sorry

end ExteriorTower