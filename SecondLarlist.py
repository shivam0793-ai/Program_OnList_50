# Python program to find second largest number in a list.
size = int(input("Enter len of lst:"))
if size <= 0:
    print("Invalid Input!")
else:
    lst1 = []
    for i in range(1, size + 1):
        element = int(input("Enter elements of list {} :".format(i)))
        lst1.append(int(element))
    else:
        for i in lst1:
            a = True
            for j in lst1:
                if i < j:
                    a = False
                    break
            if a:
                largest = i
                break

        lst = []
        for p in lst1:
            if p != largest:
                lst.append(p)
        if lst:
            print("Second largest number is:", max(lst))
        else:
            print("No second largest number exists")



# Second way
# lst=[10,20,304]
# lst.sort()
# print(lst[-2])