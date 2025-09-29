# # Python | Count occurrences of an element in a list
#Frist Way:
# lst=[10,50,30,10,20,30,40,50]
# dict={}
# for i in set(lst):
#     a=lst.count(i)
#     dict[i]=a
# print(dict)


#Second Way:
# lst=[10,50,30,10,20,30,40,50]
# dict={}
# for i in lst:
    # if i not in dict:
        # dict[i]=1
    # else:
        # dict[i]=dict[i]+1    
# print(dict)


#Third Way:
# lst=[10,20,30,30,20,10,4+5j,"Hello",[],(10,20,30),{1:'Hyd'},{2:'pune'},{1:'hyd'},[10,20,30],[10,20,30]]
# lst1=[]
# for i in lst:
    # if i not in lst1:
        # lst1.append(i)
# print(lst1)
# for i in lst1:
    # print(f"{i}---{lst.count(i)}")