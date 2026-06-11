IV = 5

plaintext = [10,20,30,40]

cipher = []

prev = IV

for p in plaintext:
    c = p ^ prev
    cipher.append(c)
    prev = c

print("Cipher Blocks:",cipher)