# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from math import factorial
lo=sum(F(1,factorial(i)) for i in range(4))
# After 1/4!, the ratio to the next term is at most 1/5.
hi=lo+F(1,24)*F(5,4)
assert F(5,2)<lo<hi<3
ymin,ymax=F(44,100),F(46,100)
nearest=ymin-F(1,4)
farthest=ymax-F(1,4)
assert (1-lo**-4)/2>ymax
assert 1/lo<ymin+F(1,4)
assert 1/lo**2<nearest
assert 1/hi-1/hi**2>farthest
print('e bounds',lo,hi,'Y',ymin,ymax,'arm distance',nearest,farthest)
print('PASS N71 | exactly one differing comparison A1 < Y | imposed backgrounds')
