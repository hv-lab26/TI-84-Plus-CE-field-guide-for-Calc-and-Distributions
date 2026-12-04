from math import *


def f(x):
    return exp(-x * x)


a = float(input("a = "))
b = float(input("b = "))
n = int(input("n (even) = "))
h = (b - a) / n
ends = f(a) + f(b)
odd = sum([f(a + k * h) for k in range(1, n, 2)])
even = sum([f(a + k * h) for k in range(2, n, 2)])
trap = h * (ends / 2 + odd + even)
simp = h / 3 * (ends + 4 * odd + 2 * even)
print("trapezoid =", trap)
print("simpson =", simp)
