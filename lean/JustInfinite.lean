import Mathlib.Order.Zorn
import Mathlib.RingTheory.Ideal.Defs
import Mathlib.RingTheory.Finiteness.Basic
import Mathlib.Algebra.Algebra.RestrictScalars

/-! The algebraic Zorn step in the reduction to a just-infinite quotient.
The finite-generation hypothesis is supplied by the finite-codimension
ideal lemma in the paper. Codimension here is algebraic over the base field. -/

namespace ExteriorTower

/-- A two-sided ideal of infinite codimension extends to one maximal with this
property if every two-sided ideal of finite codimension is finitely generated
as a left ideal. The algebra need not be commutative. -/
theorem exists_maximal_infinite_codim {k R : Type*} [Field k] [Ring R] [Algebra k R]
    (hfg : ∀ I : Ideal R, I.IsTwoSided → Module.Finite k (R ⧸ I.restrictScalars k) → I.FG)
    (I : Ideal R) (hI : I.IsTwoSided) (hinf : ¬ Module.Finite k (R ⧸ I.restrictScalars k)) :
    ∃ Q : Ideal R, I ≤ Q ∧ Q.IsTwoSided ∧ ¬ Module.Finite k (R ⧸ Q.restrictScalars k) ∧
      ∀ J : Ideal R, Q < J → J.IsTwoSided → Module.Finite k (R ⧸ J.restrictScalars k) := by
  classical
  let candidates : Set (Ideal R) :=
    {J | J.IsTwoSided ∧ ¬ Module.Finite k (R ⧸ J.restrictScalars k)}
  have bounds : ∀ chain ⊆ candidates, IsChain (· ≤ ·) chain →
      ∀ K ∈ chain, ∃ U ∈ candidates, ∀ L ∈ chain, L ≤ U := by
    intro chain hsub hchain K hK
    have hne : chain.Nonempty := ⟨K, hK⟩
    have htwo : (sSup chain).IsTwoSided := by
      constructor
      intro x b hx
      obtain ⟨L, hL, hxL⟩ := (Submodule.mem_sSup_of_directed hne hchain.directedOn).mp hx
      exact le_sSup hL ((hsub hL).1.mul_mem_of_left b hxL)
    refine ⟨sSup chain, ⟨htwo, ?_⟩, fun L hL => le_sSup hL⟩
    intro hfin
    have hcompact := (Submodule.fg_iff_compact _).mp (hfg _ htwo hfin)
    obtain ⟨L, hL, hle⟩ :=
      (isCompactElement_iff_le_of_directed_sSup_le _).mp hcompact chain hne hchain.directedOn le_rfl
    exact (hsub hL).2 ((le_antisymm hle (le_sSup hL)) ▸ hfin)
  obtain ⟨Q, hIQ, hQ⟩ := zorn_le_nonempty₀ candidates bounds I ⟨hI, hinf⟩
  refine ⟨Q, hIQ, hQ.prop.1, hQ.prop.2, ?_⟩
  intro J hlt hJ
  by_contra hn
  exact hlt.not_ge (hQ.le_of_ge ⟨hJ, hn⟩ hlt.le)

end ExteriorTower
