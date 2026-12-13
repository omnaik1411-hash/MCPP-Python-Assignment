def add(a,b):
    return a+b
def subtract (a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
      return "error: division by zero is not allowed."
    return a/b
def main():
    while True:
        print("\n    simple calculator   ")
        print("1  - add")
        print("2  - subtract")
        print("3  - multiply")
        print("4  - divide")
        print("5  - exit")
        choice = input("enter your choice (1-5): ")
        if choice=="5":
            print("goodbye!")
            break
        if choice !="1" and choice !="2" and choice !="3" and choice != "4":
            print("invaild choice.please select 1-5.")
            continue
        
        number1=float(input("enter first number:"))
        number2=float(input("enter second number:"))
        if choice=="1":
            print("result :",add(number1,number2))
        elif choice=="2":
            print("result :",subtract(number1,number2))
        elif choice=="3":
            print("result :",multily(number1,number2))
        elif choice=="4":
            print("result :",divide(number1,number2))

main()
