a,b=map(int,input().split())
print(a+b)
print(a-b)
print(a*b)
if a<0 or b<0:
    print((abs(a)//abs(b))*-1)
    print((abs(a)%abs(b))*-1)
else:
  print(a//b)
  print(a%b)
