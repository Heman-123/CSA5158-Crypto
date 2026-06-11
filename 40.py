from collections import Counter

cipher = input("Enter ciphertext: ").upper()

english = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

freq = Counter(ch for ch in cipher if ch.isalpha())

order = ''.join([x[0] for x in freq.most_common()])

mapping = {}

for i in range(min(len(order),len(english))):
    mapping[order[i]] = english[i]

print("Mapping:")

for k,v in mapping.items():
    print(k,"->",v)

plain = ""

for ch in cipher:
    plain += mapping.get(ch,ch)

print("\nPossible Plaintext:")
print(plain)