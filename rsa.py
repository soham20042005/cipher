# rsa_demo.py
import random
from math import gcd

def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = egcd(b, a % b)
    return (g, y1, x1 - (a//b) * y1)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        return None
    return x % m

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(n**0.5)
    for i in range(3, r+1, 2):
        if n % i == 0:
            return False
    return True

def gen_prime(start=100, end=200):
    while True:
        p = random.randint(start, end)
        if is_prime(p):
            return p

def generate_keys():
    p = gen_prime(100, 200)
    q = gen_prime(100, 200)
    while q == p:
        q = gen_prime(100,200)
    n = p*q
    phi = (p-1)*(q-1)
    e = 65537
    if gcd(e, phi) != 1:
        # find alternative e
        for candidate in range(3, phi, 2):
            if gcd(candidate, phi) == 1:
                e = candidate
                break
    d = modinv(e, phi)
    return (e, n), (d, n), p, q

def encrypt(m, pub):
    e, n = pub
    return pow(m, e, n)

def decrypt(c, priv):
    d, n = priv
    return pow(c, d, n)

if __name__ == "__main__":
    pub, priv, p, q = generate_keys()
    print("Public key (e,n):", pub)
    print("Private key (d,n):", priv)
    msg = 42
    c = encrypt(msg, pub)
    print("Cipher:", c)
    print("Decrypted:", decrypt(c, priv))
    print("Primes used:", p, q)
