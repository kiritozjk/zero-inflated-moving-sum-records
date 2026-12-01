from fractions import Fraction as F
from math import comb, factorial, log, pi, sqrt
from itertools import product
import sys
def c(k):return F(comb(2*k,k),4**k)
def d(k,s):
    if k==0:return F(1)
    return (1-s)*sum(comb(k-1,h)*(1-s)**h*s**(k-1-h)*c(h+1) for h in range(k))
def ten():
    wins=cuts=good=0
    for x in product(range(3),repeat=7):
        y=[sum(x[i:i+3]) for i in range(5)]
        wins+=y[-1]>max(y[:-1])
        C=[sum(x[(i-j)%7] for j in range(3)) for i in range(7)]
        T=sum(all(C[i]>C[(i-j)%7] for j in range(1,5)) for i in range(7));cuts+=T
        assert 0<=T<=3
        if x.count(max(x))==1:
            J=x.index(max(x));ix=[(J+j)%7 for j in range(3)]
            if min(C[i] for i in ix)>max(C[i] for i in range(7) if i not in ix):
                good+=1
                assert T==sum(all(C[ix[j]]>C[ix[h]] for h in range(j)) for j in range(3))
    assert (wins,cuts,good)==(345,2415,231)
    for r in [F(i,16) for i in range(16)]:
        assert sum(d(k,r*r) for k in range(3))==(15-6*r*r-r**4)/8
    print('Astra 10: exact 2187 cyclic paths; 345 terminal winners; 2415 cuts; 231 dominant clusters; 16 dry-rate formula checks PASS')

ten()
