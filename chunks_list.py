# Break a list into chunks of size N in Python---Result: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n=int(input("Enter the length of list:"))
if n<=0:
    print("Invalid input!")
else:
    lst=[]
    for i in range(1,n+1):
        data=int(input("Enter Data (Only int-) {} :".format(i)))
        lst.append(data)
    else:
        print("This is your List:{}".format(lst))
        print('*'*55)
        n=int(input("Size of chunks:"))
        chunks=[lst[i:i+n] for i in range(0,len(lst),n)]
        print(chunks)     



