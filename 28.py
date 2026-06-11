a = 5

alice_secret = 6
bob_secret = 15

alice_send = alice_secret ** a
bob_send = bob_secret ** a

print("Alice sends:", alice_send)
print("Bob sends:", bob_send)

shared_key = alice_send * bob_send

print("Shared Key:", shared_key)