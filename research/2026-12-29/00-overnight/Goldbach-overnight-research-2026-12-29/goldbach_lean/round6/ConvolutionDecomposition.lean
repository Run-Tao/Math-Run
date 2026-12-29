import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

open scoped BigOperators
namespace ReflectionConvolution

/-- Exact ordered additive coefficient on n∈[0,N]. For a sum restricted
to n,m≥2, take both weights to vanish at indices below two. -/
noncomputable def conv (a b : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑ n ∈ Finset.range (N+1), a n*b (N-n)

/-- Reflection n↦N−n is a bijection of the actual finite summation set,
so the two cross-correlation terms agree without dropping endpoints. -/
theorem conv_symm (a b : ℕ → ℝ) (N : ℕ) : conv a b N = conv b a N := by
  unfold conv
  refine Finset.sum_bij (fun n _ => N-n) ?_ ?_ ?_ ?_
  · intro n hn
    change N-n ∈ Finset.range (N+1)
    have hh := Finset.mem_range.mp hn
    exact Finset.mem_range.mpr (by omega)
  · intro n hn m hm hh
    change N-n=N-m at hh
    have h₁ := Finset.mem_range.mp hn
    have h₂ := Finset.mem_range.mp hm
    omega
  · intro m hm
    have hh := Finset.mem_range.mp hm
    refine ⟨N-m,Finset.mem_range.mpr (by omega),?_⟩
    change N-(N-m)=m
    omega
  · intro n hn
    have hh := Finset.mem_range.mp hn
    have hf : N-(N-n)=n := by omega
    rw [hf,mul_comm]

/-- For any decomposition W=P+L, the unknown two-sided tail can be
isolated by an identity; there is no assumed estimate of this tail. -/
theorem decomposition (W P L : ℕ → ℝ) (N : ℕ)
    (h : ∀ n, W n=P n+L n) :
    conv W W N = 2*conv P W N - conv P P N + conv L L N := by
  have hswap : (∑ n ∈ Finset.range (N+1), L n*P (N-n)) =
      ∑ n ∈ Finset.range (N+1), P n*L (N-n) := conv_symm L P N
  simp only [conv,h,add_mul,mul_add,Finset.sum_add_distrib]
  rw [hswap]
  ring

end ReflectionConvolution
#print axioms ReflectionConvolution.conv_symm
#print axioms ReflectionConvolution.decomposition
