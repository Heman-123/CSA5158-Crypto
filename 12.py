key = [[9,4],[5,7]]
text = "meetmeattheusualplaceattenratherthaneightoclock"
text = text.replace(" ","")
if len(text)%2:
    text += 'x'
def encrypt(pair):
    a,b = ord(pair[0])-97, ord(pair[1])-97
    c1 = (9*a + 4*b)%26
    c2 = (5*a + 7*b)%26
    return chr(c1+97)+chr(c2+97)
cipher = ""
for i in range(0,len(text),2):
    cipher += encrypt(text[i:i+2])
print("Ciphertext:", cipher)
