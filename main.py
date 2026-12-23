# Fast run‑length decoder (Python 3.13, stdlib only)
# Reads the single file in /input, decodes, and writes result to /output

import os

# Assume exactly one file in /input
name = os.listdir('/input')[0]

# Read raw data
with open(f'/input/{name}', 'rb') as f:
    data = f.read()

# Translation tables: map digits and newline to themselves, others to space
TA = bytes(32 if 48 <= n <= 57 or n == 10 else n for n in range(256))
# Map lowercase letters and newline to space, others unchanged
TB = bytes(n if 48 <= n <= 57 or n == 10 else 32 for n in range(256))

# Split into letters and counts using the translation tables
letters = data.translate(TA).split()
counts = data.translate(TB).split()

out = bytearray()
for ch, c in zip(letters, counts):
    n = int(c)
    out += ch if n == 1 else ch * n


# Write decoded output
out += b'\n'
# Write decoded output to a file named like the input but with .out extension
with open(f'/output/{name[:-3]}.out', 'wb') as f:
    f.write(out)


