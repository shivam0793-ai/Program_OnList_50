# Python | Multiply all numbers in the list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    mul=1
    for i in range(1,size+1):
        element=int(input("Enter elements of list {} :".format(i)))
        mul*=element
        lst1.append(element)
    else:
        print("Your list is {}".format(lst1))
        print("Mul is {}".format(mul))
        

