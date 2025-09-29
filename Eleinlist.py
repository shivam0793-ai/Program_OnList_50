# Python | Ways to check if element exists in list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    for i in range(1,size+1):
        element=(input("Enter elements of list {} :".format(i)))
        lst1.append(element)
    else:
        find=input("Enter which element you want to Find:")
        if find in lst1:
            print("{} this value present in lst".format(find))
        else:
            print("This value not exist in lst")
        

        

