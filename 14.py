plain = "sendmoremoney".upper()
key = [9,0,1,7,23,15,21,14,11,11,2,8,9]
cipher = ""
for p,k in zip(plain,key):
    c = (ord(p)-65+k)%26
    cipher += chr(c+65)
print("Ciphertext:", cipher)