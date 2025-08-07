##3. Create a class BankAccount with attributes account_holder,
##account_number, and balance.
##● Add methods deposit(amount) and withdraw(amount) that update the
##balance.
##● Add a method show_balance() that prints the current balance.
##● Create an object and perform a deposit, a withdrawal, and show the
##balance.

class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.name=account_holder
        self.acc_no=account_number
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print(f"HEllo {self.name},You have successfully deposited Rs.{amount:.2f} in your account") 

    def withdraw(self,amount):
        if amount>self.balance:
            print(f"sorry you dont have  amount Rs.{amount:.2f} in your account")
            return
        else:
             self.balance-=amount
             print(f"HEllo {self.name},You have successfully withdrawn Rs.{amount:.2f} from your account")

    def Show_Balance(self):
        print(f"Hello {self.name}, your current balance is Rs.{self.balance:.2f}")


account1=BankAccount("sangam","081BEL",0.0)
        

while True:
    print("\nMenu:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        try:
            amount=float(input("Enter the amount of money you want to deposite: "))
            if amount>0:
                account1.deposit(amount)

            else:
                print("Enter valid amount to deposit")
        except Exception as e:
            print(e)
            
    elif choice == '2':
        try:
            amount=float(input("Enter the amount of money you want to withdraw: "))
            if amount>0:
                account1.withdraw(amount)
            
            else:
                print("Enter valid amount to withdraw.")
        except Exception as e:
            print(e)
               
    elif choice == '3':
        account1.Show_Balance()
        
    elif choice == '4':
        print("Thank you for using the Bank Account system!")
        break
    else:
        print("Invalid choice. Please try again.")
