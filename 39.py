cipher = input("Enter ciphertext: ")

for key in range(26):

    plain = ""

    for ch in cipher:
        if ch.isalpha():
            plain += chr((ord(ch.lower())-97-key)%26+97)

    print("Key", key, ":", plain)