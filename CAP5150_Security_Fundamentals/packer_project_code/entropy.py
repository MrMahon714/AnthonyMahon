import math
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

if __name__ == "__main__":
    for fname in ["payload_unpacked", "packed_binary"]:
        with open(fname,"rb") as f:
            data = f.read()
        print(f"{fname}: size={len(data)} bytes, overall entropy={shannon_entropy(data):.3f} bits/byte")
    for fname in ["data_unpacked.bin", "data_packed.bin"]:
        with open(fname,"rb") as f:
            data = f.read()
        print(f"{fname} (.data): size={len(data)} bytes, entropy={shannon_entropy(data):.3f} bits/byte")
        
