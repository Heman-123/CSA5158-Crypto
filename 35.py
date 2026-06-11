plaintext = input("Enter plaintext: ").lower()

key = [3,19,5,8,12,7,4,2,10,6]

cipher = ""

for i in range(len(plaintext)):
    p = ord(plaintext[i]) - 97
    c = (p + key[i % len(key)]) % 26
    cipher += chr(c + 97)

print("Ciphertext:", cipher)