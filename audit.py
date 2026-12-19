"""Scaled contour diagnostics. These are not interval bounds."""
import mpmath as mp


def ratios(L, cutoff=13):
    # Sum the four tied mode contributions before forming the ratio.
    h = mp.mpf(L)
    roots = (mp.mpf(1),mp.j,-mp.mpf(1),-mp.j)
    a = mp.sqrt(72*h**9)
    c = mp.sqrt(56*h**7)
    def ray(v,j):
        u = 1+v/a
        t = h*u
        weight = mp.exp(h**9*(9*u-u**9-8))/u
        return weight*sum(x**j*mp.exp(x*(2/t-t**-9)) for x in roots)

    def circle(v,j):
        u = mp.exp(mp.j*v/c)
        weight = mp.exp(h**7*(7*u+u**-7-8)-2*h)
        return weight*sum(x**j*mp.exp(x*(2*h/u+(u/h)**7)) for x in roots)

    def mean(f):
        return mp.quadgl(f,[-cutoff,0,cutoff],maxdegree=7)
    def one(j):
        q = mean(lambda v: ray(v,j+1)/(h*(1+v/a))**2)/mean(lambda v:ray(v,j))
        return q*h*2/3 if j else q*h**5*6/8

    Q = mean(lambda v: circle(v,1)*mp.exp(-2*mp.j*v/c))/mean(lambda v:circle(v,0))
    return one(1),one(0),Q


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    mp.mp.dps=50
    prev=None
    for L in (3,6,12,24):
        row=ratios(L)
        print(L,*[mp.nstr(x.real,14) for x in row])
        assert all(abs(x.imag)<mp.mpf("1e-35") for x in row)
        if prev:
            assert all(abs(x-1)<abs(y-1) for x,y in zip(row,prev))
        prev=row
    assert all(abs(x-1)<mp.mpf("0.00002") for x in row)
    mp.mp.dps=72
    again=ratios(24,16)
    assert all(abs(x-y)<mp.mpf("1e-26") for x,y in zip(again,row))
    print("higher precision and wider sampled intervals agree")
