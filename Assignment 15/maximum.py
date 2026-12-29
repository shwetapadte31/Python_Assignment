from functools import reduce
num=[1,2,3,4,5,6,7,8,9]
max=reduce(lambda a,b:a if a>b else b,num)
print(max)