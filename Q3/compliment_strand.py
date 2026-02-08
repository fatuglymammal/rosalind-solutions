with open("input3.txt") as f:
    s = f.read().strip()

complement = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C"
}

rev_comp = "".join(complement[base] for base in reversed(s))

print(rev_comp)