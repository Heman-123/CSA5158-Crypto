print("RSA encrypting each character separately is insecure.")

print("Only 26 possible plaintext values exist.")

for i in range(26):
    print(i, "->", chr(i + 65))