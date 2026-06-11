import numpy as np
def hill_encrypt(text, key):
    key = np.array(key)
    text = text.upper()
    if len(text) % 2 != 0:
        text += 'X'
    result = ""
    for i in range(0, len(text), 2):
        pair = np.array([[ord(text[i])-65],[ord(text[i+1])-65]])
        res = np.dot(key, pair) % 26
        result += chr(res[0][0]+65) + chr(res[1][0]+65)
    return result
key = [[3,3],[2,5]]
text = input("Enter plaintext: ")
print("Cipher:", hill_encrypt(text, key))