#Q.5.Predict the output
s="Python"
print(id(s))
s=s+"3"
print(id(s))
#Output
#2640475240368
#2640475487184
#There is change in the id because string is immutable and when we concatenate
#3 with python it creates a new object instead of modifying the original string