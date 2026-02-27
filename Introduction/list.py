temperatures = [10.5,21.2,35.3,41.5,59.9]

total = 0

for temp in temperatures:
    total += temp
    
average = total/len(temperatures) 
print(average)