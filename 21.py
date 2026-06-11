block_size = 8

msg = input("Enter message: ")

binary = ''.join(format(ord(ch), '08b') for ch in msg)

binary += '1'

while len(binary) % block_size != 0:
    binary += '0'

print("Padded Binary:")
print(binary)