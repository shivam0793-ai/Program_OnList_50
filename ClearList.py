# Different ways to clear a list in Python
lst=[10,20,30,40,50,"str"]

#Frist Ways:
print(lst.clear()) 

#Second Way:
del lst[::]

#Third Way:
a=0
a*=lst
print(a)