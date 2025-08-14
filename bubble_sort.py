list1 = [6,3,8,5,12,7,2,9,4]
pencil = len(list1)
for i in range(pencil):
    print("pass", i+1)
    swap = False
    for j in range(pencil -1):
        if list1[j] > list1[j+1]:
            swap = True
            # a = list1[j]
            # list1[j] = list1[j+1]
            # list1[j+1] = a
            list1[j],list1[j+1] = list1[j+1], list1[j]
            print(list1)
    if not swap:
        break