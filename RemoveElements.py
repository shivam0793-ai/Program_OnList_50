# # Remove multiple elements from a list in Python
# size=int(input("Enter len of lst:"))
# if size<=0:
#     print("Invalid Input!")
# else:
#     lst1=[]
#     for i in range(1,size+1):
#         element=(input("Enter elements of list {} :".format(i)))
#         lst1.append(element)
#     else:
#         print('*'*50)
#         print(f"Original List:{lst1}")
#         print('*'*50)
#         dlt=int(input("Enter How many numbers you want to delect:"))
#         dele=[]
#         for i in range(dlt):
#             n=input("Enter which number you want to delect.")
#             dele.append(n)
#         print(f"This element you want to delect:{dele}")

#         for i in dele:
#             lst1.remove(i)
#         print("After delecting:",lst1)



# -----------------------------------------------------------------------------------------------------------------
# Python – Remove empty List from List
# frist Way:
# lst=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[10,20,30]]
# lst.remove([])
# print(lst)

#Second Way:
# lst=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[],[10,20,30]]
# for i in lst:
    # if i==list():
        # lst.remove(i)
# else:print(lst)

#Third Way:
# lst1=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[],[10,20,30]]
# lst2=[i for i in lst1 if i!=[]]
# print(lst2)

# -----------------------------------------------------------------------------------------------------------------

# Python | Remove empty tuples from a list
# frist Way:
# lst=[(),10,20,30,4+5j,"Hello",[],(),(10,20,30),{1:'Hyd'},(),[10,20,30]]
# lst.remove(())
# print(lst)

# Second Way:
# lst=[(),10,20,30,4+5j,"Hello",[],(),(10,20,30),{1:'Hyd'},(),[10,20,30]]
# for i in lst:
    # if i==set():
        # lst.remove(i)
# else:print(lst)

# Third Way:
# lst=[(),10,20,30,4+5j,"Hello",[],(),(10,20,30),{1:'Hyd'},(),[10,20,30]]
# lst2=[i for i in lst if i!=()]
# print(lst2)
# -----------------------------------------------------------------------------------------------------------------


