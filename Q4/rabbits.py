n = int(input("n = ")) 
k = int(input("k = "))  
rabbits = [1, 1]  
for i in range(2, n):
    rabbits.append(rabbits[i-1] + k * rabbits[i-2])

print(rabbits[n-1])