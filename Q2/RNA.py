with open("input2.txt") as f:
    dna = f.read().strip()

rna = dna.replace("T", "U")
print(rna)