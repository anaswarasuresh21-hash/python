def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
while True:
    print("CALCULATOR")
    print("")
    print("1 add")
    print("2 substract")
    print("3 multyplay")
    print("4 division")
    ch=int(input("enter the choice:"))
    if ch==5:
        print("exiting")
        break
    if ch>=1 and ch<=4:
        a=float(input("enter the number"))
        b=float(input("\nenter the number"))
        if ch==1:
            print(add(a,b))
        elif ch==2:
            print(sub(a,b))
        elif ch==3:
            print(mul(a,b))
        elif ch==4:
            if b!=0:
                print(div(a,b))
            else:
                print("0 cont divide any numbers")
    else:
        print("invalid choice")
