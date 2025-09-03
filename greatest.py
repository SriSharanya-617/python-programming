def greatest(a,b,c):
    if(a>b):
        if(a>c):
            print("a is greater")
        else(b>c):
            print("b is greater")
    else:
        if(b>a):
            print("b is greater")
        else:
            print("c is greater")


greatest(10,20,30)
greatest(10,10,10)