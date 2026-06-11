key = 7
iv = 170

plaintext = [1, 2, 3, 4]

cipher = []
prev = iv

for p in plaintext:
    c = (p ^ prev) ^ key
    cipher.append(c)
    prev = c

print("Ciphertext:", cipher)

decrypted = []
prev = iv

for c in cipher:
    p = (c ^ key) ^ prev
    decrypted.append(p)
    prev = c

print("Decrypted:", decrypted)