#Q.3
lst=[10,20,30]
tpl=(10,20,30)

lst[0]=100
tpl[0]=100
#Traceback (most recent call last):
 # File "C:\Users\Shweta\Desktop\Python\Assignment 4\listtuple1.py", line 5, in <module>
  #  tpl[0]=100
#TypeError: 'tuple' object does not support item assignment
#Line 5 produces error because there is already assigned integer to the position that we are trying to access
#there is no error in 4th line during list assignment because list is mutable but tuple is immutable