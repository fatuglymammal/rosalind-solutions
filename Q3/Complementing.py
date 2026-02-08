with open("input3.txt") as f:
    dna = f.read().strip()

rna = dna.replace("A", "T")
rna = dna.replace("G", "C")
print(rna)