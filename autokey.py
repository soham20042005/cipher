# autokey.py
def autokey_encrypt(plaintext, keyword):
    plaintext = plaintext.replace(" ", "")  
    key = keyword + plaintext
    key = key[:len(plaintext)]
    res = []
    for p_k, p_ch in zip(key, plaintext):
        if p_ch.isalpha():
            base = ord('A') if p_ch.isupper() else ord('a')
            p_val = ord(p_ch.upper()) - base
            k_val = ord(p_k.upper()) - base
            c_val = (p_val + k_val) % 26
            res.append(chr(c_val + base))  # output uppercase
        else:
            res.append(p_ch)
    return ''.join(res)

def autokey_decrypt(ciphertext, keyword):
    plaintext = ""
    key = keyword
    for c in ciphertext:
        if c.isalpha():
            Base= ord('A') if c.isupper() else ord('a')
            k_val = ord(key[0].upper()) - Base
            c_val = ord(c.upper()) - Base
            p_val = (c_val - k_val) % 26
            p_ch = chr(p_val + Base)
            plaintext += p_ch
            key += p_ch  # autokey uses recovered plaintext
            key = key[1:]
        else:
            plaintext += c
    return plaintext

if __name__ == "__main__":
    pt = input("Enter text: ")
    key = input("Enter keyword: ")
    ct = autokey_encrypt(pt, key)
    print("Enc:", ct)
    print("Dec:", autokey_decrypt(ct, key))
