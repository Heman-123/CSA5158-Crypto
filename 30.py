X = 25
T = 40

second_block = X ^ T

print("Block 1:", X)
print("Block 2:", second_block)

print("Forged Message:")
print([X, second_block])

print("CBC-MAC remains:", T)