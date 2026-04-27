from data import accounts

def check_balance():
    acc = input("Enter account number: ")
    pin = input("Enter PIN: ")

    if acc in accounts:
        if accounts[acc]["pin"] == pin:
            print("Balance:", accounts[acc]["balance"])
        else:
            print("Wrong PIN!")
    else:
        print("Account not found!")