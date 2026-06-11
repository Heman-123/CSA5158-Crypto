rate = 1024
state = 1600

capacity = state - rate

lanes = capacity // 64

print("Capacity bits =", capacity)
print("Capacity lanes =", lanes)

print("After absorbing one block,")
print("all lanes eventually become non-zero")
print("through permutation rounds.")