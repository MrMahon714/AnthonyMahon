# Frequency-analysis attack against the single-byte rolling XOR key,
# plus a full 256-key brute-force cross-check under two heuristics.
#
# Heuristic 1 (zero-byte count): a large fraction of the hidden ELF's
# bytes are 0x00 (padding, alignment, unused struct fields). The key
# whose decoding produces the most 0x00 bytes is the best guess.
#
# Heuristic 2 (printable-ASCII ratio): the key whose decoding produces
# the highest fraction of printable-ASCII bytes is the best guess.
# This one is included to show it does NOT find the right key here,
# because the hidden payload is a binary (machine code + ELF headers),
# not text -- an informative negative result discussed in the report.

import string
from collections import Counter

ACTUAL_KEY = 0x5A
PRINTABLE = set(bytes(string.printable, "ascii"))

with open("data_packed.bin", "rb") as f:
    packed = f.read()

# --- Single-guess frequency analysis (the headline result) ---
most_common_byte, freq = Counter(packed).most_common(1)[0]
guessed_key = most_common_byte ^ 0x00

print(f"Most frequent byte in packed .data: 0x{most_common_byte:02x} "
      f"(appears {freq} times, {100*freq/len(packed):.1f}% of section)")
print(f"Guessed key (assuming it encodes 0x00): 0x{guessed_key:02x}")
print(f"Actual key used by the packer:          0x{ACTUAL_KEY:02x}")
print(f"Key recovered correctly: {guessed_key == ACTUAL_KEY}")

# --- Full 256-key brute force under both heuristics (Table 2) ---
zero_scores = []
printable_scores = []
for k in range(256):
    decoded = bytes(b ^ k for b in packed)
    zero_scores.append((decoded.count(0), k))
    printable_ratio = sum(1 for b in decoded if b in PRINTABLE) / len(decoded)
    printable_scores.append((printable_ratio, k))

zero_scores.sort(reverse=True)
printable_scores.sort(reverse=True)

print("\nTop 3 candidate keys by zero-byte count:")
for count, k in zero_scores[:3]:
    print(f"  0x{k:02x}  ({count:,})")

print("\nTop 3 candidate keys by printable-ASCII ratio:")
for ratio, k in printable_scores[:3]:
    print(f"  0x{k:02x}  ({100*ratio:.1f}%)")

true_key_rank = next(i for i, (_, k) in enumerate(printable_scores, start=1) if k == ACTUAL_KEY)
true_key_ratio = dict((k, r) for r, k in printable_scores)[ACTUAL_KEY]
print(f"\nTrue key 0x{ACTUAL_KEY:02x} under printable-ASCII heuristic: "
      f"{100*true_key_ratio:.1f}% (rank {true_key_rank} of 256)")
