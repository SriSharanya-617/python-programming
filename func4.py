def func(a,b):
    add=a+b
    sub=a-b
    pro=a*b
    div=a/b
    floor=a//b
    expo=a**b
    return add,sub,pro,div,floor,expo
print(func(55,89))
#
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def pro(a,b):
    return a*b
def div(a,b):
    return a/b
def floor(a,b):
    return a//b
def expo(a,b):
    return a**b
a=5
b=2
print("addition:",add(a,b))
print("substraction:",sub(a,b))
print("multiplication:",pro(a,b))
print("division:",div(a,b))
print("floor division:",floor(a,b))
print("power:",expo(a,b))
#logical
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
if a==b and b==c and c==a:
    print("all are equal")
else:
    print("variables are not equal")
#identity operators 
'''is and is not are the identity operators.they are used to check tow values or variables
if identitical returns true
is 
is not'''
#membership operators
'''"in" and "not in" are the membership operators in python
a in st
a not in n
'''
a='abcde'
print('b' in a)