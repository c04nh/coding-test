text = "ADCBBBBCABBCBDACBDCAACDDDCAABABDBCBCBDBDBDDABBAAAAAAADADBDBCBDABADCADC"

answer = sum(map(lambda ch: {"A": 4, "B": 3, "C": 2, "D": 1}[ch], text))

print(answer)