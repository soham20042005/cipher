# keyed_transposition.py
def column_order(key):
    # returns order of columns by sorting key characters
    pairs = sorted([(ch, i) for i,ch in enumerate(key)])
    order = [None]*len(key)
    for rank, (_, orig_idx) in enumerate(pairs):
        order[orig_idx] = rank
    return order

def encrypt_columnar(plaintext, key):
    plaintext = plaintext.replace(" ", "")
    cols = len(key)
    rows = (len(plaintext) + cols - 1) // cols
    # fill grid row-wise with padding 'X'
    grid = [['X']*cols for _ in range(rows)]
    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx < len(plaintext):
                grid[r][c] = plaintext[idx]
                idx += 1
    order = column_order(key)
    # read columns by increasing order
    ciphertext = []
    for rank in range(cols):
        col_idx = order.index(rank)
        for r in range(rows):
            ciphertext.append(grid[r][col_idx])
    return ''.join(ciphertext)

def decrypt_columnar(ciphertext, key):
    cols = len(key)
    rows = (len(ciphertext) + cols - 1) // cols
    grid = [['']*cols for _ in range(rows)]
    order = column_order(key)
    idx = 0
    for rank in range(cols):
        col_idx = order.index(rank)
        for r in range(rows):
            grid[r][col_idx] = ciphertext[idx]
            idx += 1
    # read row-wise
    return ''.join(grid[r][c] for r in range(rows) for c in range(cols)).rstrip('X')

if __name__ == "__main__":
    text = "DEFENDTHEEASTWALLOFTHECASTLE"
    key = "ZEBRAS"
    enc = encrypt_columnar(text, key)
    print("Enc:", enc)
    print("Dec:", decrypt_columnar(enc, key))
