a=int(input("enter number1"))
b=int(input("enter number2"))
print(a,b)
c=a
a=b
b=c
print(a,b)
#without temp
s=100
v=101
print("before swapping")
print("s=",s)
print("v=",v)
print("after swapping")
(s,v)=(v,s)
print("s=",s)
print("v=",v)            