from math import gcd

e = 31
n = 3599

for p in range(2, n):
    if n % p == 0:
        q = n // p
        break

phi = (p - 1) * (q - 1)

for d in range(1, phi):
    if (d * e) % phi == 1:
        break

print("p =", p)
print("q =", q)
print("Private Key d =", d)