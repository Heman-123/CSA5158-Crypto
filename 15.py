cipher = input("Ciphertext: ").lower()
for shift in range(10):
    plain = ""
    for ch in cipher:
        if ch.isalpha():
            plain += chr((ord(ch)-97-shift)%26+97)
        else:
            plain += ch
    print("Key", shift, ":", plain)