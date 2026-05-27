try:
    def add(a,b):
        return a+b
    def subtract(a,b):
        return a-b
    def divide(a,b):
        return a/b
    def multiply(a,b):
        return a*b
    num1=float(input("enter your first number"))
    num2=float(input("enter your second number"))
    question=int(input("would you like to \n 1.add\n 2.subtract\n3.multipy\n4.divide"))
    if question==1:
        print(add(num1,num2))
    elif question==2:
        print(subtract(num1,num2))
    elif question==3:
        print(multiply(num1,num2))        
    elif question==4:
        print(divide(num1,num2))
except ValueError:
    print("please print decimal numbers ")
except ZeroDivisionError:
    print("please do not try to divide by 0")          