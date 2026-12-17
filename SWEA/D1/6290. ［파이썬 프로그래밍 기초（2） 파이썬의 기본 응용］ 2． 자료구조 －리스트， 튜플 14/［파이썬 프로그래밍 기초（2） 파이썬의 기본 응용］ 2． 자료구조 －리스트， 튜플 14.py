inputWord = ['막', '부모님', '비용', '비행기', '원래', '처리', '최초', '꼴', '좀', '들다', '싶다', '수출', '계시다', '다', '뒤', '듣다', '함께', '아이', '무척', '보이다', '가지다', '그', '자르다', '데리다', '마리', '개', '정도', '옳다', '놀이','뜨겁다']
dicBase = (('가','깋'), ('나','닣'), ('다','딯'), ('라','맇'), ('마','밓'), ('바','빟'), ('사','싷'), ('아','잏'), ('자','짛'), ('차','칳'), ('카','킿'), ('타','팋'), ('파','핗'), ('하','힣'))

arr = [[] for i in range(14)]

for i in inputWord:
    if dicBase[0][0] <= i[0] <= dicBase[0][1]:
        arr[0].append(i)
    elif dicBase[1][0] <= i[0] <= dicBase[1][1]:
        arr[1].append(i)
    elif dicBase[2][0] <= i[0] <= dicBase[2][1]:
        arr[2].append(i)
    elif dicBase[3][0] <= i[0] <= dicBase[3][1]:
        arr[3].append(i)
    elif dicBase[4][0] <= i[0] <= dicBase[4][1]:
        arr[4].append(i)
    elif dicBase[5][0] <= i[0] <= dicBase[5][1]:
        arr[5].append(i)
    elif dicBase[6][0] <= i[0] <= dicBase[6][1]:
        arr[6].append(i)
    elif dicBase[7][0] <= i[0] <= dicBase[7][1]:
        arr[7].append(i)
    elif dicBase[8][0] <= i[0] <= dicBase[8][1]:
        arr[8].append(i)
    elif dicBase[9][0] <= i[0] <= dicBase[9][1]:
        arr[9].append(i)
    elif dicBase[10][0] <= i[0] <= dicBase[10][1]:
        arr[10].append(i)
    elif dicBase[11][0] <= i[0] <= dicBase[11][1]:
        arr[11].append(i)
    elif dicBase[12][0] <= i[0] <= dicBase[12][1]:
        arr[12].append(i)
    elif dicBase[13][0] <= i[0] <= dicBase[13][1]:
        arr[13].append(i)
        
print(arr)