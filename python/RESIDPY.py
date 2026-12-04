from ti_system import *
from math import sqrt

x = recall_list("1")
y = recall_list("2")
n = len(x)
mx = sum(x) / n
my = sum(y) / n
sxx = sum([(u - mx) ** 2 for u in x])
syy = sum([(v - my) ** 2 for v in y])
sxy = sum([(x[i] - mx) * (y[i] - my) for i in range(n)])
b = sxy / sxx
a = my - b * mx
r = sxy / sqrt(sxx * syy)
res = [y[i] - (a + b * x[i]) for i in range(n)]
s = sqrt(sum([e * e for e in res]) / (n - 2))
big = max([abs(e) for e in res])
changes = 0
for i in range(1, n):
    if res[i] * res[i - 1] < 0:
        changes += 1
store_list("3", res)
print("a =", round(a, 4))
print("b =", round(b, 4))
print("r =", round(r, 4))
print("s =", round(s, 4))
print("largest |e| =", round(big, 3))
print("sign changes =", changes)
print("residuals stored in L3")
