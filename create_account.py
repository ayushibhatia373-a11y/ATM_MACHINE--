from data import accounts

def create_account():
    acc_no = input("Enter account number: ")
    
    if acc_no in accounts:
        print("Account already exists!")
    else:
        name = input("Enter name: ")
        pin = input("Set PIN: ")
        
        accounts[acc_no] = {"name":name,"pin":pin,"balance":0}
        
        print("Account created successfully!")