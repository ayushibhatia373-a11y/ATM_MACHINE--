from data import accounts

def deposit():
    acc = input("Enter account number: ")
    pin = input("Enter PIN: ")

    if acc in accounts:
        if accounts[acc]["pin"] == pin:
            amt = int(input("Enter amount: "))
            accounts[acc]["balance"] += amt
            print("Money deposited!")
        else:
            print("Wrong PIN!")
    else:
        print("Account not found!")