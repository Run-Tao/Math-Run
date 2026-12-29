"""Exact symbolic and finite integer checks supplementing the geometry proofs."""
import sympy as s,json
x,a,b=s.symbols('x a b', real=True)
diff=s.expand((x+a)**2+(x+b)**2+(a+b)**2-(x*x+a*a+b*b+(x+a+b)**2))
assert diff==0
A=s.Matrix(3,3,lambda i,j:s.Symbol(f'a{min(i,j)}{max(i,j)}'))
B=s.Matrix(3,3,lambda i,j:s.Symbol(f'b{min(i,j)}{max(i,j)}'))
M=A.row_join(-B).col_join((-B).row_join(-A))
O=s.zeros(3);I=s.eye(3);J=O.row_join(-I).col_join(I.row_join(O))
assert M*J+J*M==s.zeros(6)
count=0
for g in range(8):
 for h in range(8):
  m=min(g*g,h*h); best=min((x-g)**2+(y-h)**2 for x in range(8)for y in range(8)if x*y==0)
  assert m==best;count+=1
print(json.dumps({'triangle_SOS_symbolic_remainder':str(diff),'symbolic_complex_structure_anticommutator_zero':True,'finite_integer_zero_face_distance_cases':count,'all_exact':True},indent=2))
