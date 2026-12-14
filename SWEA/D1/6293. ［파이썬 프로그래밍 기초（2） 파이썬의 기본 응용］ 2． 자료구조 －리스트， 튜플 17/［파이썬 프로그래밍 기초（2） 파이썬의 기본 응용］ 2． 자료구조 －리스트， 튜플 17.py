import math

arr = list(map(int, input().split(', ')))

arr = [round(i * 2 * math.pi, 2) for i in arr]
print(*arr, sep=", ") 