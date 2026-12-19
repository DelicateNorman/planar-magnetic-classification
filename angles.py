"""Check the hierarchy on Cartesian jets and a split pair of leading exits."""
from math import factorial as f, comb
from itertools import product
import mpmath as mp


def falling(n, d):
    return 0 if n < d else f(n)//f(n-d)


def jets():
    count = 0
    for k,l,a,i,j in product(range(6),range(6),range(9),range(10),range(10)):
        # Apply d_w^p(-d_z)^q separately to each term of R(T) times z^i w^j
        direct = 0
        for h in range(a+1):
            p,q = k+h,l+a-h
            direct += (comb(a,h)*(-1)**(h+q)*(p-q)
                       *falling(i+a-h,q)*falling(j+h,p))
        # Sum the two grouped bracket contributions on the output monomial.
        euler = (i-l)+(j-k)
        N = k+l+a
        s = (-1)**a*(k-l)*falling(euler+N+1,a)
        if a:
            s += (-1)**(a-1)*a*(i-j)*falling(euler+N+1,a-1)
        assert direct==s*(-1)**l*falling(i,l)*falling(j,k)
        count += 1
    print(count, "integer jets including zero derivatives")


def split(h,theta):
    # r=7, g_7=g_3=1, lambda^3=1. All three growing leading terms agree.
    # Store actual critical values without using the comparison expansion.
    roots = [mp.exp(2*mp.pi*mp.j*i/3) for i in range(3)]
    xi = mp.exp(mp.j*theta)
    vals = []
    for s in roots:
        u = mp.findroot(lambda v: 7*(xi-v**6)-3*v**2/(s*h**4), 1)
        vals.append(h**7*(7*xi*u-u**7)-h**3*u**3/s)
    i = max(range(3),key=lambda j:vals[j].real)
    observed = (vals[1]-vals[2]).real/h**3
    predicted = -mp.sqrt(3)*mp.sin(theta/2)
    return i,observed,predicted


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    jets()
    mp.mp.dps=54
    for sign in (-1,1):
        for h in (5,10,20,40):
            i,b,c=split(h,mp.mpf(sign)/12)
            assert i==(1 if sign<0 else 2)
            print(sign,h,i,mp.nstr(b,12),mp.nstr(c,12))
            assert abs(b-c)<mp.mpf("0.06")/h**4
