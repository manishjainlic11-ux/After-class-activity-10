base=int(input("base? "))
exp=int(input("power? "))
ans=1
if exp<0:
 print("enter a positive number only")
else:
 for x in range(exp):
  ans=ans*base
 print(base,"^",exp,"=",ans)