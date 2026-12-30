import Std

/- Exact algebra for C3 prescribed-divisor and discriminant reductions.
   No root-count, divisor-bound, or analytic theorem is formalized. -/
namespace C3BaseDivisor

private theorem int_sq (x : Int) : x^2=x*x := by
  change x^(1+1)=x*x
  rw [Int.pow_succ]
  change x^(0+1)*x=x*x
  rw [Int.pow_succ, Int.pow_zero, Int.one_mul]
private theorem two_mul (x : Int) : 2*x=x+x := by omega
private theorem four_mul (x : Int) : 4*x=x+x+x+x := by omega
private theorem mul_two (x : Int) : x*2=x+x := by omega
private theorem mul_four (x : Int) : x*4=x+x+x+x := by omega

theorem norm_discriminant (p t : Int) :
  4*(p*p-p+t)=(2*p-1)^2+(4*t-1) := by
  try simp only [int_sq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul]
  try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem edge_divisor_constant (a b h t : Int) :
  (a+b)*((t-a*h)*b+a)+a*b*(h*(a+b)-t)=t*b^2+a*(a+b) := by
  try simp only [int_sq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul]
  try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem edge_modular_elimination (d a b h t : Int)
    (h1 : d ∣ h*(a+b)-t) (h2 : d ∣ h*b^2+a) :
    d ∣ t*b^2+a*(a+b) := by
  have h3 := Int.dvd_trans h2 (Int.dvd_mul_left (a+b) _)
  have h4 := Int.dvd_trans h1 (Int.dvd_mul_left (b^2) _)
  have H := Int.dvd_sub h3 h4
  have E : (a+b)*(h*b^2+a)-b^2*(h*(a+b)-t)=t*b^2+a*(a+b) := by
    try simp only [int_sq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul]
    try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  exact E ▸ H

theorem dual_resultant_identity (a h p t l m : Int) (hp:p=t-a*h) :
    (m*t+l*a^2)^2-l*m*a^2
      =m^2*(p^2+a*h)+a*(l*a+m*h)*(2*m*p+a*(l*a+m*h)-m) := by
  rw [hp]
  try simp only [int_sq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul]
  try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem dual_modular_elimination (d a h p t l m : Int)
    (hp:p=t-a*h) (h1 : d ∣ p^2+a*h) (h2 : d ∣ l*a+m*h) :
    d ∣ (m*t+l*a^2)^2-l*m*a^2 := by
  rw [dual_resultant_identity a h p t l m hp]
  apply Int.dvd_add
  · exact Int.dvd_trans h1 (Int.dvd_mul_left _ _)
  · exact Int.dvd_trans (Int.dvd_trans h2 (Int.dvd_mul_left _ _)) (Int.dvd_mul_right _ _)

theorem discriminant_split_identity (a b c h t : Int)
  (heq : h*(b*c+a*(b+c))=t*(b+c)+a) :
  (b+2*a)*(c+2*a)
   =(4*a*h+1)*(b*c+a*(b+c))-a*(4*t-1)*(b+c) := by
  have hh := congrArg (fun x : Int => (4*a)*x) heq
  try simp only [Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul] at hh ⊢
  try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul] at hh ⊢
  try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at hh ⊢
  omega

theorem discriminant_edge_divisibility (d a b c h t : Int)
  (heq : h*(b*c+a*(b+c))=t*(b+c)+a)
  (h1 : d ∣ 4*a*h+1) (h2 : d ∣ 4*t-1) :
  d ∣ (b+2*a)*(c+2*a) := by
  rw [discriminant_split_identity a b c h t heq]
  apply Int.dvd_sub
  · exact Int.dvd_trans h1 (Int.dvd_mul_right _ _)
  · exact Int.dvd_trans (Int.dvd_trans h2 (Int.dvd_mul_left _ _)) (Int.dvd_mul_right _ _)

theorem squarepart_norm_identity (a k f d : Int)
  (heq : d*f^2=4*a^2*k+3) :
  (2*a*k)^2-k*d*f^2 = -3*k := by
  have hh := congrArg (fun x : Int => k*x) heq
  try simp only [int_sq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul] at hh ⊢
  try simp only [two_mul, four_mul, mul_two, mul_four, Int.mul_one, Int.one_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul] at hh ⊢
  try simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at hh ⊢
  omega

/-- Exact log-exponent margins for splitting the square-part argument
    at F=T^(15/4); t is an arbitrary integer scale. -/
theorem squarepart_small_exponents (t f delta : Int)
    (h : f≥delta) (hcap : 4*f≤15*t) :
    4*(8*t+f)≤47*t ∧ 12*t-f≤12*t-delta := by omega
theorem squarepart_large_exponents (t f : Int) (h : 15*t≤4*f) :
    2*(19*t-2*f)≤23*t := by omega

#print axioms dual_modular_elimination
#print axioms discriminant_edge_divisibility
#print axioms squarepart_norm_identity
end C3BaseDivisor
