# # Python program to find smallest number in a list
# size=int(input("Enter len of lst:"))
# if size<=0:
#     print("Invalid Input!")
# else:
#     lst1=[]
#     for i in range(1,size+1):
#         element=int(input("Enter elements of list {} :".format(i)))
#         lst1.append(element)
#     else:
#         print("Your list is {}".format(lst1))
#         lst1.sort()
#         print(lst1[0])
        

# -----------------------------------------------

# Python program to find smallest number in a list
size=int(input("Enter len of lst:"))
if size<=0:
    print("Invalid Input!")
else:
    lst1=[]
    for i in range(1,size+1):
        element=int(input("Enter elements of list {} :".format(i)))
        lst1.append(element)
    else:
        print("Your list is {}".format(lst1))
        for i in lst1:
            result=True
            for j in lst1:
                if i>j:
                    result=False
                    break
            if result:
                print(result,i)

            
     
     
        


