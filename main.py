import os

name = os.listdir("/input")[0]
data = open("/input/" + name, "rb").read().rstrip(b"\r\n")

# Prebuilt "letter+count" byte strings for the common short runs, so the
# hot loop only extends the output instead of formatting numbers per run.
PAIR = {c: [bytes([c]) + str(i).encode() for i in range(100)] for c in range(97, 123)}

out = bytearray()
extend = out.extend
pair = PAIR
prev = data[0]
count = 1
for c in data[1:]:
    if c == prev:
        count += 1
    else:
        extend(pair[prev][count] if count < 100 else bytes([prev]) + str(count).encode())
        prev = c
        count = 1
extend(pair[prev][count] if count < 100 else bytes([prev]) + str(count).encode())

open("/output/" + name[:-3] + ".out", "wb").write(out)
