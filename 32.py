import random

message = "HELLO"

k1 = random.randint(1,100)
k2 = random.randint(1,100)

print("Message:", message)

print("Signature 1:", k1)
print("Signature 2:", k2)

if k1 != k2:
    print("Different signatures generated.")