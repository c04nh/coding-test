num = int(input())

arr = [i for i in range(1, num+1) if 32 % i == 0]
print(arr)