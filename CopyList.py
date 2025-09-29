# Python | Cloning or Copying a list

#Shallow copy:
# lst=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[10,20,30]]
# lst1=lst.copy()
# lst1.append("HELLO")
# print(lst)
# print(lst1)

#Deep Copy Assignment
# lst=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[10,20,30]]
# lst1=lst
# lst1.append("HELLO")
# print(lst)
# print(lst1)

# Using For loop Shallow copy
# lst=[10,20,30,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},[10,20,30]]
# lst1=[]
# for i in lst:
    # lst1.append(i)
# lst1.append("HELLO")
# print(lst)
# print(lst1)



# SHallow copy
# import copy
# lst = [10, 20, 30, 4+5j, "Hello", [], (10, 20, 30), {1: 'Hyd'}, [10, 20, 30]]
# lst1 = copy.deepcopy(lst) # real deep copy
# lst1[5].append("NEW")       # modifying nested list in lst1
# print("Original List:", lst)
# print("Deep Copied List:", lst1)
