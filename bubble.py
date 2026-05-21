# Bubble sort
# Created by Kyle Caron

ls = [5,2,18,9,20]

for i in range(4):
    if ls[i] > ls[i+1]:
        ls[i], ls[i+1] = ls[i+1], ls[i]
        
print(ls)