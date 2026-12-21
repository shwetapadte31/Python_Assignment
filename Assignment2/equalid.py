a=10
b=10
print(id(a)==id(b))
#output True 
#This happens because python creates first a =10 and then uses the same object to assign for b hence their addresses are equal and returns true
