from collections import Counter
cipher = input("Enter ciphertext: ")
freq = Counter(cipher)
print("Frequencies:", freq)
most_common = freq.most_common(1)[0][0]
key = ord(most_common) - ord('E')
print("Estimated Key:", key)
plain = ''.join(chr((ord(c)-65-key)%26+65) for c in cipher)
print("Decrypted:", plain)