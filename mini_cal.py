a=int(input("enter a value: "))
b=int(input("enter b value: "))
operation=input("enter add | sub | div | symbols: ")
match operation:
    case '+':
        print(a+b)
    case '-':
        print(a-b)
    case '%':
        print(a%b)
    case '/':
        print(a/b)
    case '*':
        print(a*b)
    case '//':
        print(a//b)
    case _:
        print("please enter a valid symbol")

#pice...
#i want ass second line...