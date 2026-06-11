keys = []

for i in range(1,17):
    keys.append("K"+str(i))

print("Encryption Order")
print(keys)

print("\nDecryption Order")
print(keys[::-1])