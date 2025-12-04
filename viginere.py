# vigenere.py
def vigenere_encrypt(plaintext, keyword):
    res=[]
    keyword = keyword.upper()
    j=0
    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            p_val = ord(ch.upper()) - ord('A')
            k_val = ord(keyword[j % len(keyword)]) - ord('A')
            c = chr((p_val + k_val) % 26 + (ord('A') if ch.isupper() else ord('a')))
            res.append(c)
            j+=1
        else:
            res.append(ch)
    return ''.join(res)

def vigenere_decrypt(ciphertext, keyword):
    res=[]
    keyword = keyword.upper()
    j=0
    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            c_val = ord(ch.upper()) - ord('A')
            k_val = ord(keyword[j % len(keyword)]) - ord('A')
            p = chr((c_val - k_val) % 26 + (ord('A') if ch.isupper() else ord('a')))
            res.append(p)
            j+=1
        else:
            res.append(ch)
    return ''.join(res)

if __name__ == "__main__":
    pt = "Attack at dawn"
    key = "LEMON"
    ct = vigenere_encrypt(pt, key)
    print("Enc:", ct)
    print("Dec:", vigenere_decrypt(ct, key))
