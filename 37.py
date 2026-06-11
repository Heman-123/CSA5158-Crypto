from collections import Counter

cipher = input("Enter ciphertext: ").lower()

freq = Counter(cipher)

print("Letter Frequencies")

for letter,count in freq.most_common():
    print(letter,"=",count)