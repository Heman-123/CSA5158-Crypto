def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            shift = key % 26
            result += chr((ord(char.upper()) - 65 + shift) % 26 + 65)
        else:
            result += char
    return result
def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)
text = input("Enter plaintext: ")
key = int(input("Enter key: "))
cipher = caesar_encrypt(text, key)
plain = caesar_decrypt(cipher, key)
print("Ciphertext:", cipher)
print("Decrypted:", plain)