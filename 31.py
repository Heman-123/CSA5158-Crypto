def left_shift(binary):
    return binary[1:] + "0"

L = "0110101010101010"

K1 = left_shift(L)
K2 = left_shift(K1)

print("L  =", L)
print("K1 =", K1)
print("K2 =", K2)