arr = [1, 2, '4', 3]

def mul(arr):
    num = 1
    for i in arr:
        if type(i) is str:
            return "에러발생"
        else:
            num *= i
    return num
        
print(mul(arr))