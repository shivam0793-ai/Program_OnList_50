# Python | Sort the values of first list using second list

list1 = ['apple', 'banana', 'cherry', 'date']
list2 = [3, 1, 4, 2]  
Dict={}
for i in range(0,len(list1)):
    Dict[list2[i]]=list1[i]
print(Dict)
lst3=[k for k in Dict.keys()]
lst3.sort()
print(lst3)
lst4=[]
for i in lst3:
        lst4.append(Dict[i])
print(lst4)