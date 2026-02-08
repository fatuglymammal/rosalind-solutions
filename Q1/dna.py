with open("input.txt") as f:
    dna = f.read().strip()

print(dna.count('A'), dna.count('C'), dna.count('G'), dna.count('T'))

