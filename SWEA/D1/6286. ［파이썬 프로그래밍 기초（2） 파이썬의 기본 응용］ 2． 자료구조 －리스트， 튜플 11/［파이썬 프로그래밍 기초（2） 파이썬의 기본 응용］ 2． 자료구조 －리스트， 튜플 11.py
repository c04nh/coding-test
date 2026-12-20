arr = [1, 1]

for i in range(1, 9):
	arr.append(arr[i-1] + arr[i])

print(arr)
    