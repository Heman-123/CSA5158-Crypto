def mod_inverse(a, m):
    for i in range(m):
        if (a * i) % m == 1:
            return i
def affine_encrypt(text, a, b):
    return ''.join([chr(((a*(ord(c)-65)+b)%26)+65) for c in text])
def affine_decrypt(text, a, b):
    a_inv = mod_inverse(a, 26)
    return ''.join([chr((a_inv*((ord(c)-65)-b)%26)+65) for c in text])
text = input("Enter plaintext: ")
a = int(input("Enter key a: "))
b = int(input("Enter key b: "))
cipher = affine_encrypt(text, a, b)
plain = affine_decrypt(cipher, a, b)
print("Cipher:", cipher)
print("Decrypted:", plain)