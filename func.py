#functions
'''function accepts the data 
function returns the data 
def func_name(args_list):
                    a,str
        function_body
        
        function calling
        func_name(args_lsit)
                    10,sharanya'''

#function with no args and no return 
def add():
    a=10
    b=20
    c=a+b
    print("sum",c)
add()
#function with args and no return value
def add(x,y):
    c=x+y
    print("the addition value:",c)
a=10
b=20
add(a,b)
#function with args and with return type
def add(x,y):
    c=x+y
    return c
a=10
b=20
z=add(a,b)
print("addition value:",z)
#function without args with return
def add():
    c=a+b
    return z
a=10
b=20
z=add()
print("addition value",z)