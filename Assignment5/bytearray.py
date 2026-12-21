#Q.4
ba=bytearray([65,66,67])
ba[0]=97
print(ba)
#Output
#bytearray(b'aBC')
#It is allowed because byte array is mutable and hence we can manipulate 