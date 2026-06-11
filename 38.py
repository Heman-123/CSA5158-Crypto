import numpy as np

P = np.array([[7,4],
              [11,11]])

C = np.array([[15,2],
              [10,7]])

print("Plaintext Matrix")
print(P)

print("\nCiphertext Matrix")
print(C)

print("\nKnown plaintext attack:")
print("K = C × P^-1 mod 26")