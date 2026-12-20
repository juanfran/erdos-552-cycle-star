"""Arithmetic checks for PROOF.md, using only the Python 3 standard library."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise SystemExit("Run without -O so assertions are active.")


def at_16():
    d, m, n = 16, 15, 244
    possible = [s for s in range(n+1)
                if s*s-(2*d+7)*s-n*(d-7) <= 0 and (n*d-2*s) % 6 == 0]
    s = max(possible)
    assert s == 68
    # h*d-6*N <= sqrt(18)*(N-h) from mixing.
    h = max(a for a in range(n+1)
            if max(0, d*a-6*n)**2 <= 18*(n-a)**2)
    assert h == 123
    # Enumerate (p,z) directly, without dividing by the coefficient of z.
    best = max((p+min(h,p)+z,p,z)
               for p in range(n+1) for z in range(p+1)
               if z*max(0,d*p-6*n)**2 <= 18*p*(n-p)*(n-z))
    T = 2*best[0]
    assert T == 738
    for p in range(124,245):
        x = p-124
        gap = (246-p)*(16*p-1464)**2-18*p*(244-p)*(p-2)
        assert gap == 312320 + x*(1500624+x*(16860-238*x))
        assert gap >= 312320 + 96624*x > 0
    lower = -d-Q(3*d,2*m)-Q(27*d,8*m*(m-3))
    upper = (-d+Q(2*s-3*d,2*m)+Q(3*(T-9*d),8*m**2)
             +Q(5*(10*s+12*n-27*d),16*m**3)+Q(35*81*n,128*m**3*(m-3)))
    assert lower < upper < 0 and lower**2 < 25*m and upper**2 > 9*m
    print(f"d=16: s <= {s}, h <= {h}, T <= {T}, {lower} <= F <= {upper}")


def polynomial_checks():
    # Verify the polynomial identities by exact interpolation at eight nodes.
    # After clearing denominators the degrees are at most 6, 6, 7 respectively.
    cases = [
        [132,581,207,25,1],
        [23996,11592,2090,167,5,0],
        [2302560,3646404,1876008,474215,66788,5351,228,4],
    ]
    for x in range(8):
        u = Q(8+x)
        d = u*u
        m, n = d-1, d*(d-1)+4
        s, h = u**3+d-3*u, u**3+5*d
        high = (-d+(2*s-3*d)/(2*m)
                +3*(2*(n-s)+4*h-9*d)/(8*m*m)
                +135*n/(16*m*m*(m-3)))
        evaluations = [
            s*s-(2*d+7)*s-n*(d-7),
            u*(h*(d+u+1/u)-n*(6+u+1/u)),
            16*u*m*m*(m-3)*(-d+Q(1,2)+u-1/u-high),
        ]
        for value, coefficients in zip(evaluations, cases):
            assert min(coefficients) >= 0 and coefficients[0] > 0
            assert value == sum(a*x**i for i,a in enumerate(coefficients))
        assert (d+Q(9,4))**2*m-d*(d+Q(8,5))**2 == Q(3,10)*d*d-Q(799,400)*d-Q(81,16)
    assert Q(3*64,2*63)+Q(27*64,8*63*60) < Q(8,5)
    assert Q(625,16)*Q(1011,1000)/95 < Q(1,2)
    print("All polynomial identities and endpoint bounds passed.")


def values():
    for a in range(4, 41):
        q = 2**a
        k = isqrt(q)
        if k % 2:
            continue
        assert q == 16 or k*k <= q <= (k+1)**2-5
        n = (q-1)**2 + 3
        assert n+q == q*q-q+4
        print(f"q=2^{a}: f({n}) = {n+q}")


if __name__ == "__main__":
    at_16()
    polynomial_checks()
    values()
