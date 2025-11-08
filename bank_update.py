balance=1200
def check_balance():
    print(f"your current balance is={balance}")
def deposit_balance():
    global balance
    try:
        amount=float(input("Enter the amount of money to deposit:"))
        if amount<=0:
            print("Enter a valid amount too low")
        else:
            balance+=amount
            print(f"Balance updated,new balance is={balance}")
    except ValueError:
        print("invalid amount")
def Withdraw_balance():
    global balance
    try:
        withdraw_amount=float(input("Enter the amount of money to withdraw:"))
        if withdraw_amount<=0:
            print("Enter a valid amount")
        else:
            balance-=withdraw_amount
            print(f"Remaining balance is={balance}")
    except ValueError:
        print("invalid amount")
def show_menu():
    print("1 check balane")
    print("2 deposit balance")
    print("3 withdraw balance")
    print("Exit")
def main():
    while True:
        show_menu()
        choice=input("Enter your choice:")
        if choice=='1':
            check_balance()
        elif choice=='2':
            deposit_balance()
        elif choice=='3':
            Withdraw_balance()
        elif choice=='4':
            print("thanks for your time")
            break
        else:
            print("invalid input")

main()