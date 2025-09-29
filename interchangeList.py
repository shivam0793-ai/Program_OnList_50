# Python program to interchange first and last elements in a list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    for i in range(1,size+1):
        element=(input("Enter elements of list {} :".format(i)))
        lst1.append(element)
    else:
        lst1[0],lst1[-1]=lst1[-1],lst1[0]
        print(lst1)

