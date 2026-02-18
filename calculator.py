def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    return x/y

def calculator():
    print("Select Operation :")
    print("1. Add ")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice=input("Enter Operation (1/2/3/4) : ")
        if choice in ('1','2','3','4'):
            n1=float(input("Enter First Number :  "))
            n2=float(input("Enter Second Number : "))
            if choice == "1":
                print(f"{n1} + {n2} = {add(n1,n2)}")
            elif choice == "2":
                print(f"{n1} - {n2} = {subtract(n1,n2)}")
            elif choice == "3":
                print(f"{n1} * {n2} = {multiply(n1,n2)}")
            elif choice == "4":
                if n2!=0:
                    print(f"{n1} / {n2} = {divide(n1,n2)}")
                else:
                    print("Error! Division by number.")
        else:
            print("Invalid choice. Select from the given operations!")

        next_cal=input("Do you want to calculate more? (Yes/No) : ")
        if next_cal.lower()=="no":
            print("Goodbye!")
            break

if __name__=="__main__":
    calculator()


         
 


