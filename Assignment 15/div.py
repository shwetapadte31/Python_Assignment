num=[3,45,2,27,33,30,60,87,46,99,21,72]
ans=list(filter(lambda x: x%3==0 and x%5==0,num))
print(ans)
