from data import accounts

def withdraw():
    acc = input("Enter account number: ")
    pin = input("Enter PIN: ")

    if acc in accounts:
        if accounts[acc]["pin"] == pin:
            amt = int(input("Enter amount: "))
            
            if amt <= accounts[acc]["balance"]:
                accounts[acc]["balance"] -= amt
                print("Money withdrawn!")
            else:
                print("Not enough balance!")
        else:
            print("Wrong PIN!")
    else:
        print("Account not found!")