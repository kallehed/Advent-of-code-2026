import sys 
import numpy as np

lins = [line.strip() for line in sys.stdin]

i = len(lins) - 1 
bounds = [2026,2027]
while (i >= 0):
    l = lins[i]
    p = l.split(" ")
    if (len(p) <= 5):
        if (p[3] == "+"):
            num = int(p[4])
            bounds = [v - num for v in bounds]
        else: 
            num = int(p[2])
            bounds = [num - v+1 for v in bounds[::-1]]
    else:
        b_prev = []
        if (p[3] == "+"):
            num = int(p[4])
            b_prev = [v - num for v in bounds]
        else: 
            num = int(p[2])
            b_prev = [num - v+1 for v in bounds[::-1]]
        L, R = (bounds, b_prev) if p[7] == ">" else (b_prev, bounds)
        cut = int(p[8]) + (p[7] == ">")
        L = [v for v in L if v < cut]
        R = [v for v in R if v > cut]
        bounds = L + [cut] * ((len(L) + len(R))%2) + R


    i -= 1
print(sum(bounds[1::2]) - sum(bounds[::2]))

# better way? intervals
