import random

def otp_encrypt(text):
    key = ''.join(chr(random.randint(65,90)) for _ in text)
    cipher = ''.join(chr((ord(t)-65 + ord(k)-65)%26 +65) for t,k in zip(text,key))
    return cipher, key

text = input("Enter plaintext: ").upper()
cipher, key = otp_encrypt(text)

print("Key:", key)
print("Cipher:", cipher)