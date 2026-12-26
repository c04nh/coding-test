arr = []

for i in range(5):
    arr.append(int(input()))
    
print("입력된 값 ", end="")
print(arr, end="")
print("의 평균은 ", end="")
print(str(sum(arr)/5) + "입니다.")