import string

def generate_key(keyword):
    seen = ""
    for c in keyword.upper():
        if c not in seen:
            seen += c
            seen += c
    for c in string.ascii_uppercase:
        if c not in seen:
            seen += c
    return seen

def encrypt(text, key):
    alphabet = string.ascii_uppercase
    return ''.join(key[alphabet.index(c)] for c in text)

keyword = input("Enter keyword: ")
text = input("Enter plaintext: ")

key = generate_key(keyword)
cipher = encrypt(text.upper(), key)

print("Cipher:", cipher)