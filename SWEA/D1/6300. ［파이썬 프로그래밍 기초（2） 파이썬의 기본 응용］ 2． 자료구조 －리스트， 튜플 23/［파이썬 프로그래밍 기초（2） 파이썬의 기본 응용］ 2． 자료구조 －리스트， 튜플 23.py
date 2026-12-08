arr = [12, 24, 35, 70, 88, 120, 155]
arr = [arr[i] for i in range(len(arr)) if i % 2 != 0] 

print(arr)