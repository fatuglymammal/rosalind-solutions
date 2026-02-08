with open("input10.txt", "r") as f:
    lines = f.read().strip().splitlines()

dna_strings = []
current = ""

for line in lines:
    if line.startswith(">"):
        if current:
            dna_strings.append(current)
            current = ""
    else:
        current += line

# Append last sequence
dna_strings.append(current)

# Length of sequences
n = len(dna_strings[0])

# Initialize profile matrix
profile = {
    "A": [0] * n,
    "C": [0] * n,
    "G": [0] * n,
    "T": [0] * n
}

# Fill profile matrix
for seq in dna_strings:
    for i, base in enumerate(seq):
        profile[base][i] += 1

# Build consensus string
consensus = []
for i in range(n):
    most_common = max(profile.keys(), key=lambda b: profile[b][i])
    consensus.append(most_common)

consensus = "".join(consensus)

# Output
print(consensus)
for base in ["A", "C", "G", "T"]:
    print(f"{base}: {' '.join(map(str, profile[base]))}")