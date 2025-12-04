# railfence.py
def rail_fence_encrypt(plaintext, rails):
    if rails == 1:
        return plaintext
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    for ch in plaintext:
        fence[rail].append(ch)
        rail += direction
        if rail == rails-1 or rail == 0:
            direction *= -1
    return ''.join(''.join(row) for row in fence)

def rail_fence_decrypt(ciphertext, rails):
    if rails == 1:
        return ciphertext
    # reconstruct pattern
    pattern = [None] * len(ciphertext)
    idx = 0
    rail = 0
    direction = 1
    # mark positions for each rail
    positions = [[] for _ in range(rails)]
    for i in range(len(ciphertext)):
        positions[rail].append(i)
        rail += direction
        if rail == rails-1 or rail == 0:
            direction *= -1
    # fill rails with ciphertext
    result = [''] * len(ciphertext)
    ci = 0
    for r in range(rails):
        for pos in positions[r]:
            result[pos] = ciphertext[ci]
            ci += 1
    return ''.join(result)

if __name__ == "__main__":
    pt = "WEAREDISCOVEREDFLEEATONCE"
    r = 3
    c = rail_fence_encrypt(pt, r)
    print("Enc:", c)
    print("Dec:", rail_fence_decrypt(c, r))
