from math import gcd

n = int(input("Enter n: "))
m = int(input("Enter known plaintext block: "))

factor = gcd(n, m)

if factor > 1:
    print("Common factor found:", factor)
    print("n can be factored.")
else:
    print("No common factor found.")