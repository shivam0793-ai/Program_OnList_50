# Python program to find largest number in a list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    for i in range(1,size+1):
        element=(input("Enter elements of list {} :".format(i)))
        lst1.append(element)
    else:
        for i in lst1:
            a=True
            for j in lst1:
                if i<j:
                    a=False
                    break
            if(a):
                print("Largest Digit is {}".format(i))
# 

# Second way
# lst=[10,20,304]
# lst.sort()
# print(lst[-1])