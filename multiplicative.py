# multiplicative.py
from math import gcd

def modinv(a, m):
    # modular inverse via extended Euclid
    a = a % m
    if gcd(a, m) != 1:
        return None
    # Extended Euclidean
    t0, t1 = 0, 1
    r0, r1 = m, a
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    return t0 % m

def mul_encrypt(plaintext, a):
    if gcd(a, 26) != 1:
        raise ValueError("Key 'a' must be coprime with 26.")
    out = []
    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            x = ord(ch) - base
            out.append(chr((a * x) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

def mul_decrypt(ciphertext, a):
    inv = modinv(a, 26)
    if inv is None:
        raise ValueError("No modular inverse for key 'a'.")
    out = []
    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            y = ord(ch) - base
            out.append(chr((inv * y) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

if __name__ == "__main__":
    pt = input("Enter text: ")
    a = 5  # gcd(5,26)=1, ok
    ct = mul_encrypt(pt, a)
    print("Enc:", ct)
    print("Dec:", mul_decrypt(ct, a))
