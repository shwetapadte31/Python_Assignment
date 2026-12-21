#Q3.Predict the output
def fun():
    x=10
    print(x)
fun()
print(x)
#output:
#10
# File "C:\Users\Shweta\Desktop\Python\Assignment 3\function1.py", line 6, in <module>
#print(x)
#NameError: name 'x' is not defined
# it is because x is a local variable that worksonly within the function and when it is called...so x value is printed only once