"""Exact coefficient diagnostic for a(z) and a(z)/(1-z)."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import accumulate

# At order n, (1-z)^(1/2) has coefficient -C(2n,n)/(4^n(2n-1)) for n>0.
def square_root(j):
    return -F(comb(2*j,j),4**j*(2*j-1))
nmax = 80
a = [sum(square_root(k)*F(1,4**(n-k)*factorial(n-k)) for k in range(n+1))
     for n in range(nmax+1)]
assert a[0]==1 and all(x<0 for x in a[1:])
s = list(accumulate(a))
scaled = [x * 4**n * factorial(n) for n,x in enumerate(s)]
assert scaled[:2]==[1,3] and all(x>0 for x in s)
assert all(scaled[k+2]==(4*k+7)*scaled[k+1]-4*(k+1)*scaled[k] for k in range(nmax-1))
print("81 exact analytic coefficients checked, including the scaled partial-sum recurrence.")
