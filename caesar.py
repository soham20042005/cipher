# caesar.py
def caesar_encrypt(plaintext, shift):
    result = []
    for ch in plaintext:
        if ch.isalpha():
            base = 'A' if ch.isupper() else 'a'
            x=ord(ch) - ord(base)
            result.append(chr((x+shift)%26 + ord(base)))
        else:
            result.append(ch)
    return ''.join(result)

def caesar_decrypt(ciphertext, shift):
    return caesar_encrypt(ciphertext, -shift)


if __name__ == "__main__":
    text = input("Enter text: ")
    k = 3
    c = caesar_encrypt(text, k)
    print("Encrypted:", c)
    print("Decrypted:", caesar_decrypt(c, k))