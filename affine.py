# affine.py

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

def affine_encrypt(plaintext, a, b):
    if gcd(a,26) != 1:
        raise ValueError("'a' must be coprime with 26")
    res=[]
    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            x = ord(ch) - base
            res.append(chr((a*x + b) % 26 + base))
        else:
            res.append(ch)
    return ''.join(res)

def affine_decrypt(ciphertext, a, b):
    inv = modinv(a,26)
    if inv is None:
        raise ValueError("No inverse for 'a'")
    res=[]
    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            y = ord(ch) - base
            res.append(chr((inv*(y - b)) % 26 + base))
        else:
            res.append(ch)
    return ''.join(res)

if __name__ == "__main__":
    p = input("Enter text: ")
    a, b = input("Enter keys a and b (space separated): ").split()
    a, b = int(a), int(b)
    c = affine_encrypt(p, a, b)
    print("Enc:", c)
    print("Dec:", affine_decrypt(c, a, b))
