# playfair.py
import string

def generate_table(key):
    key = ''.join(dict.fromkeys(key.upper().replace('J','I')))  # remove duplicates; J->I
    alph = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J excluded
    table = []
    for ch in key + alph:
        if ch not in table:
            table.append(ch)
    # make 5x5
    mat = [table[i*5:(i+1)*5] for i in range(5)]
    pos = {mat[r][c]: (r,c) for r in range(5) for c in range(5)}
    return mat, pos

def prepare_text(pt):
    pt = pt.upper().replace('J','I').replace(" ", "")
    out = ""
    i = 0
    while i < len(pt):
        a = pt[i]
        b = ''
        if i+1 < len(pt):
            b = pt[i+1]
        if a == b:
            out += a + 'X'
            i += 1
        else:
            if b:
                out += a + b
                i += 2
            else:
                out += a + 'X'
                i += 1
    return out

def playfair_encrypt(pt, key):
    mat, pos = generate_table(key)
    pt2 = prepare_text(pt)
    res = []
    for i in range(0, len(pt2), 2):
        a, b = pt2[i], pt2[i+1]
        ra, ca = pos[a]; rb, cb = pos[b]
        if ra == rb:
            res.append(mat[ra][(ca+1)%5])
            res.append(mat[rb][(cb+1)%5])
        elif ca == cb:
            res.append(mat[(ra+1)%5][ca])
            res.append(mat[(rb+1)%5][cb])
        else:
            res.append(mat[ra][cb])
            res.append(mat[rb][ca])
    return ''.join(res)

if __name__ == "__main__":
    plaintext = "Hide the gold"
    key = "PLAYFAIR EXAMPLE"
    cipher = playfair_encrypt(plaintext, key)
    print("Enc:", cipher)
