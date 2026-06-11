a = 5
b = 8

text = input("Enter plaintext: ").lower()

cipher = ""

for ch in text:
    if ch.isalpha():
        p = ord(ch)-97
        c = (a*p+b)%26
        cipher += chr(c+97)

print("Ciphertext:", cipher)