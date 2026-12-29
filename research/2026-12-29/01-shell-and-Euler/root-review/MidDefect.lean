import Std
namespace MidDefect
-- d=3, t=1/2. P(z)=1-z/2-3z²/8-5z³/48.
-- a_k = 48^k m_k. Newton at k≤3, then the characteristic recurrence.
def a1 : Nat := 24
def a2 : Nat := 24*a1 + 2*864
def a3 : Nat := 24*a2 + 864*a1 + 3*11520
def a4 : Nat := 24*a3 + 864*a2 + 11520*a1
theorem middle_first_three : 2*a1=48 ∧ a2=48^2 ∧ a3=48^3 := by decide
theorem middle_last_defect : 96*a4=89*48^4 := by decide
#print axioms middle_first_three
#print axioms middle_last_defect
end MidDefect
