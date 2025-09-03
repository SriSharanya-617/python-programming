p=int(input("enter the principal amount"))
t=int(input("enter the total number of months"))
r=int(input("enter rate of interest"))
#simple interest
s=p*t*r/100
print("simple interest",s)
total_amount=s+p
print("total amount",total_amount)