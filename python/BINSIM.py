from random import *

n = int(input("trials n = "))
p = float(input("p = "))
k = int(input("at least k = "))
runs = int(input("runs = "))
hits = 0
for i in range(runs):
    x = 0
    for j in range(n):
        if random() < p:
            x += 1
    if x >= k:
        hits += 1
term = (1 - p) ** n
exact = 0
for x in range(n + 1):
    if x >= k:
        exact += term
    term = term * (n - x) / (x + 1) * p / (1 - p)
print("simulated:", hits / runs)
print("exact:", round(exact, 4))
