P = [[7,4],[11,15]]
C = [[3,8],[20,5]]
P_inv = [[17,8],[15,21]]  
K = [[sum(C[i][k]*P_inv[k][j] for k in range(2)) % 26
      for j in range(2)] for i in range(2)]
print("Plaintext Matrix:", P)
print("Ciphertext Matrix:", C)
print("Key Matrix:", K)