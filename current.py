n=int(input("enter the consumer number: "))
name=input("enter the consumer name :")
pmr=int(input("enter the present month readings:"))
lmr=int(input("enter the last month readings:"))
total_units=pmr-lmr
print("total units:",total_units)
current_bill=total_units*3.80
print("consumer number: ",n)
print("consumer name :")
print("present month readings:")
print("last month readings:")
print("total units: ",total_units)
print("current bill: ",current_bill)
