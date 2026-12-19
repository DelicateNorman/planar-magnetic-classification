"""Exact diagnostics for PC-90353. No numerical growth assumption."""
from sympy import I, symbols, exp, diff, factor, expand, factorial, Matrix

x,y,u,v,a,b,c,d,k = symbols("x y u v a b c d k",real=True)
X = a*exp(k*x)+b*exp(-k*x)
Y = (c+I*d)*exp(I*k*y)+(c-I*d)*exp(-I*k*y)
B = X+Y
F = -k**2*u**2/2-diff(Y,y)*u+diff(X,x)*v+B**2/2

def lie(G,H):
    return expand(u*diff(H,x)+v*diff(H,y)+G*(v*diff(H,u)-u*diff(H,v)))

assert lie(B,F)==0
assert expand(u*diff(F,v)-v*diff(F,u))!=0
assert lie(B+1,F)!=0
assert lie(B,F-B**2/2)!=0
assert lie(B,F+k**2*u**2)!=0
assert expand(diff(B,x,2)+diff(B,y,2)-k*k*(X-Y))==0
print("Cartesian integral, two signs, independence and three negative controls OK")

# Directly compute each angular exponent from a velocity Laurent monomial.
t,L = symbols("t L",nonzero=True)
p,q = symbols("p q",nonzero=True)
for h in range(-9,11):
    m = 1-2*h
    U = p**h*q**(1-h)
    g = (-1)**(1-h) if h<=1 else (-1)**(h-1)
    val = g*L**h*t**m
    subst = {p:L/t,q:-t}
    assert factor(U.subs(subst)-val)==0
    assert factor((p*diff(U,p)-q*diff(U,q)).subs(subst)+m*val)==0
    assert factor(val.subs(t,L/t)-g*L**(1-h)*t**(-m))==0
print("20 Laurent monomials, Euler signs and reciprocal exponents OK")

# Four tied growing phases at r=9: coefficients in s=1/t through order 5.
w = symbols("w")
modes = (1,I,-1,-I)
assert Matrix([[z**j for z in modes] for j in range(4)]).det()!=0
for j in range(4):
    coeff = [expand(sum(z**(j+n) for z in modes)*w**n/factorial(n))
             for n in range(6)]
    m = next(n for n,h in enumerate(coeff) if h!=0)
    r = next(n for n,h in enumerate(coeff) if diff(h,w)!=0)
    assert r>=m and m==(-j)%4
    scale = factor(diff(coeff[r],w)/coeff[m])
    assert (r-m+1,scale)==((5,w**3/6) if j==0 else (1,m/w))
    print("tie",j,"orders",m,r,"ratio power",r-m+1,"coefficient",scale)

# Repeat finite-support weight elimination for all nonempty ray pairs in a grid.
total=survivors=0
for low in range(1,128):
    a1=[i+1 for i in range(7) if low&(1<<i)]
    for high in range(1,128):
        a2=[i+1 for i in range(7) if high&(1<<i)]
        total+=1
        permitted=(max(a1)-min(a2)<=0 and max(a2)-min(a1)<=0)
        assert permitted==(len(set(a1+a2))==1)
        survivors+=permitted
print(total,"support pairs;",survivors,"matched singleton pairs")
