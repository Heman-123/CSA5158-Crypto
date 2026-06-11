block_size = 8

msg = input("Enter message: ")

binary = ''.join(format(ord(c),'08b') for c in msg)

binary += "1"

while len(binary) % block_size != 0:
    binary += "0"

print("Padded Message:")
print(binary)