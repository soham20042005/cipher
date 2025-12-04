# hill_cipher.py
from math import gcd

def modinv(a, m):
    a = a % m
    if gcd(a, m) != 1:
        return None
    # Extended Euclid
    t0, t1 = 0, 1
    r0, r1 = m, a
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    return t0 % m

def matrix_det_2x2(mat):
    return (mat[0][0]*mat[1][1] - mat[0][1]*mat[1][0]) % 26

def matrix_inv_2x2(mat):
    det = matrix_det_2x2(mat)
    inv_det = modinv(det, 26)
    if inv_det is None:
        return None
    a, b = mat[0]
    c, d = mat[1]
    inv = [[d * inv_det % 26, (-b) * inv_det % 26],
           [(-c) * inv_det % 26, a * inv_det % 26]]
    return inv

def hill_encrypt(plaintext, key):
    # key: 2x2 matrix
    pt = plaintext.replace(" ", "").upper()
    if len(pt) % 2 != 0:
        pt += 'X'
    res = []
    for i in range(0, len(pt), 2):
        x = [ord(pt[i]) - ord('A'), ord(pt[i+1]) - ord('A')]
        y0 = (key[0][0]*x[0] + key[0][1]*x[1]) % 26
        y1 = (key[1][0]*x[0] + key[1][1]*x[1]) % 26
        res.append(chr(y0 + ord('A'))); res.append(chr(y1 + ord('A')))
    return ''.join(res)

def hill_decrypt(ciphertext, key):
    inv = matrix_inv_2x2(key)
    if inv is None:
        raise ValueError("Key matrix not invertible mod 26")
    return hill_encrypt(ciphertext, inv)  # reuse function with inverse key

if __name__ == "__main__":
    key = [[3,3],[2,5]]  # example invertible mod26
    pt = "HELP"
    ct = hill_encrypt(pt, key)
    print("Enc:", ct)
    print("Dec:", hill_decrypt(ct, key))
