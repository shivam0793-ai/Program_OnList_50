# Python program to find Cumulative sum of a list Cumulative sum: [10, 30, 60, 100]
O_lst=[10, 20, 30, 40]
lst=[]
a=0
for i in range(len(O_lst)):
    a+=O_lst[i]
    lst.append(a)
print(lst)