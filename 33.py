plaintext = input("Enter plaintext: ")
key = int(input("Enter key: "))

cipher = ""

for ch in plaintext:
    cipher += chr(ord(ch) ^ key)

print("Ciphertext:", cipher)

plain = ""

for ch in cipher:
    plain += chr(ord(ch) ^ key)

print("Decrypted:", plain)