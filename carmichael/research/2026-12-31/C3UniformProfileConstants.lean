import Std
namespace C3UniformProfileConstants
/- Finite rational constants used in the analytic rearrangement inequality.
The integral proof and its infinite-dimensional scope are not formalized here. -/
abbrev Fr := Int × Int
def q (n d : Int) : Fr := (n,d)
def qa (a b : Fr) : Fr := (a.1*b.2+b.1*a.2,a.2*b.2)
def qs (a b : Fr) : Fr := (a.1*b.2-b.1*a.2,a.2*b.2)
def qm (a b : Fr) : Fr := (a.1*b.1,a.2*b.2)
def qd (a b : Fr) : Fr := (a.1*b.2,a.2*b.1)
def eqr (a b : Fr) : Prop := a.1*b.2=b.1*a.2
instance (a b : Fr) : Decidable (eqr a b) := Int.decEq _ _
def qlt (a b : Fr) : Prop := a.1*b.2 < b.1*a.2
instance (a b : Fr) : Decidable (qlt a b) := Int.decLt _ _
infixl:65 " ⊞ " => qa
infixl:65 " ⊟ " => qs
infixl:70 " ⊠ " => qm
infixl:70 " ⊡ " => qd
def baseline (a b l : Fr) := (a ⊞ b ⊟ l ⊡ q 2 1) ⊡ q 3 1
def slope (a b l : Fr) := (l ⊟ q 2 1 ⊠ a ⊟ b) ⊡ q 2 1
def residual (a b l : Fr) := baseline a b l ⊟ (slope a b l ⊠ slope a b l) ⊡ (q 4 1 ⊠ a)
theorem first_baseline : eqr (baseline (q 39 40) (q 139 20) (q 12 1)) (q 77 120) := by decide
theorem first_slope : eqr (slope (q 39 40) (q 139 20) (q 12 1)) (q 31 20) := by decide
theorem first_residual : eqr (residual (q 39 40) (q 139 20) (q 12 1)) (q 1 39) := by decide
theorem second_baseline : eqr (baseline (q 59 40) (q 119 20) (q 12 1)) (q 19 40) := by decide
theorem second_slope : eqr (slope (q 59 40) (q 119 20) (q 12 1)) (q 31 20) := by decide
theorem second_residual : qlt (q 0 1) (residual (q 59 40) (q 119 20) (q 12 1)) := by decide
theorem symmetric_residual : eqr (residual (q 12 5) (q 64 5) (q 24 1)) (q 0 1) := by decide
theorem adjacent_gap : eqr (q 1 20 ⊟ q 2 3 ⊠ q 1 100) (q 13 300) := by decide
theorem final_gap : eqr (q 13 300 ⊟ q 1 100) (q 1 30) := by decide
end C3UniformProfileConstants
