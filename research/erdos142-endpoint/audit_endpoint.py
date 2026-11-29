import sympy as s
p,q,w,r=s.symbols('p q w r', nonzero=True,real=True)
t=s.sqrt(2);pars={p:(15*t-4)/14,q:(3*t+2)/7,w:(5-3*t)/7}
E=(17-6*t)/28
formula=-(4*p**2+4*p*q+8*p*w-24*p+5*q**2+4*q*w-24*q+12*w**2-16*w+16)/(32*(p+q))
h=(1-w)/(p+q);m=(2-p-q/2-w)/(p+q);v=(q/2-w)/(p+q);c=(1-q/2-w)/(p+q)
def I(f,a,b):
 return s.integrate(f,(x,a,b))
x=s.symbols('x');U=1-2*p*x;P0=2*w+q-1+2*q*x;V1=1-2*w-2*q*x;V0=1-w-q/2+(p-q)*x;M0=p-1+2*p*x
lower=I((p*x+w+q*x)/2,0,h)+I(s.Rational(1,2),h,s.Rational(1,2))
upper=I(U/4,0,h)+I(P0/4,0,c)+I(U/4,c,h)+I(V0/4,0,v)+I(V1/4,v,h)+I(M0/4,0,m)+I(V0/4,m,v)+I(V1/4,v,h)
assert s.factor(lower+upper-formula)==0 and s.simplify(formula.subs(pars)-E)==0
for expr in [p/2,q/2,(p-q)/4]:
 assert 0<float(expr.subs(pars))<1
# For high and low folded points with opposite labels and discrepancy -1/2,
# 4*(du^2/2+1/8) - (|du|+1/2)^2 = (|du|-1/2)^2.
z=s.symbols('z',nonnegative=True)
assert s.factor(4*(z**2/2+s.Rational(1,8))-(z+s.Rational(1,2))**2-(z-s.Rational(1,2))**2)==0
print('profile integration and endpoint identities verified')
print('E =',s.N(E,16),'C =',s.N(2*s.sqrt(s.log(1/E)),16))
