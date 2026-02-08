with open("input11.txt", "r") as f:
    n, m = map(int, f.read().strip().split())

# ages[i] = number of rabbit pairs aged i months
ages = [0] * m
ages[0] = 1  # start with one newborn pair

for _ in range(1, n):
    # Rabbits aged 1 month or more reproduce
    newborns = sum(ages[1:])
    
    # Age the population and remove rabbits older than m months
    ages = [newborns] + ages[:-1]

# Output total number of rabbit pairs
print(sum(ages))