from collections import Counter

cipher = input("Enter ciphertext: ").lower()

letters = [ch for ch in cipher if ch.isalpha()]

freq = Counter(letters)

print("\nFrequency Analysis:")
for letter, count in freq.most_common():
    print(f"{letter} = {count}")