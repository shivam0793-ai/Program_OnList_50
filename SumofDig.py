# Python | Sum of number digits in List---Output : [3, 13, 17, 7]
def sumof():
    Input=[12, 67, 98, 34]
    lst=[]
    for i in Input:
     a=0
     for i in str(i):
        a+=int(i)
     lst.append(a)
    else:print(lst)
sumof()
        