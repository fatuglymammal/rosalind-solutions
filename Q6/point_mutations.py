with open("input6.txt") as f:
    lines = f.read().splitlines()
    
s = lines[0]
t = lines[1]

hamming_distance = sum(1 for a, b in zip(s, t) if a != b)
print(hamming_distance)