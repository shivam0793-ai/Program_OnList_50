# Python program to print odd numbers in a List
# frist way
lst=[12, 7, 5, 8, 34, 21, 16, 9, 42, 3]
lst2=[i for i in lst if i%2!=0]
print("Odd Numbers",lst2)

# second way
lst=[12, 7, 5, 8, 34, 21, 16, 9, 42, 3]
lst1=[]
for i in range(0,len(lst)):
    if lst[i]%2!=0:
        lst1.append(lst[i])
else:print("Odd Number:",lst1)
        
