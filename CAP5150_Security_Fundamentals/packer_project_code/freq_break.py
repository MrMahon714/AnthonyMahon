# Frequency-analysis attack against the single-byte rolling XOR key.
# A large fraction of the hidden ELF's bytes are 0x00 (padding, alignment,
# unused struct fields). If the most frequent ciphertext byte is assumed
# to correspond to a plaintext 0x00, XOR-ing it with 0x00 recovers the key.
from collections import Counter

with open("data_packed.bin", "rb") as f:
    packed = f.read()

most_common_byte, freq = Counter(packed).most_common(1)[0]
guessed_key = most_common_byte ^ 0x00
ACTUAL_KEY = 0x5A

print(f"Most frequent byte in packed .data: 0x{most_common_byte:02x} (appears {freq} times, {100*freq/len(packed):.1f}% of section)")
print(f"Guessed key (assuming it encodes 0x00): 0x{guessed_key:02x}")
print(f"Actual key used by the packer:          0x{ACTUAL_KEY:02x}")
print(f"Key recovered correctly: {guessed_key == ACTUAL_KEY}")
