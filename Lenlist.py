# Python | Ways to find length of list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    length=0
    for i in range(1,size+1):
        element=(input("Enter elements of list {} :".format(i)))
        lst1.append(element)
        length+=1
    else:
        # print(len(lst1))
        print(length)
