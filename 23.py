key = 7
counter = 0

plaintext = [1, 2, 4]

cipher = []

for p in plaintext:
    keystream = counter ^ key
    cipher.append(p ^ keystream)
    counter += 1

print("Ciphertext:", cipher)

counter = 0
plain = []

for c in cipher:
    keystream = counter ^ key
    plain.append(c ^ keystream)
    counter += 1

print("Decrypted:", plain)