import math, sys

def shannon_entropy(data):
    if not data: return 0.0
    freq = [0]*256
    for b in data: freq[b]+=1
    ent = 0.0
    for f in freq:
        if f:
            p = f/len(data)
            ent -= p*math.log2(p)
    return ent

for fname in ["payload_unpacked", "packed_binary"]:
    with open(fname,"rb") as f:
        data = f.read()
    print(f"{fname}: size={len(data)} bytes, overall entropy={shannon_entropy(data):.3f} bits/byte")
