import json
accounts = []

USERNAME = "Narendra"
PASSWORD = "1234"


def login():
    username = input("Enter Username : ")
    password = input("Enter Password : ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin Successful!\n")
        return True
    else:
        print("\nInvalid Username or Password")
        return False
def create_account():

    if len(accounts) == 0:
        account_number = "23456789"
    else:
        last_account = int(accounts[-1]["Account Number"])
        account_number = str(last_account + 1)

    name = input("Enter Customer Name : ")
    age = int(input("Enter Age : "))
    phone = input("Enter Phone Number : ")
    address = input("Enter Address : ")
    account_type = input("Enter Account Type (Savings/Current) : ")
    balance = float(input("Enter Initial Balance : "))
    pin = input("Set 4-Digit PIN : ")

    account = {
        "Account Number": account_number,
        "Name": name,
        "Age": age,
        "Phone": phone,
        "Address": address,
        "Account Type": account_type,
        "Balance": balance,
        "PIN": pin
    }

    accounts.append(account)

    print("\nAccount Created Successfully!")
    print("Your Account Number :", account_number)
def deposit_money():

    account_number = input("Enter Account Number : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            amount = float(input("Enter Deposit Amount : "))

            if amount > 0:
                account["Balance"] += amount
                print("\nMoney Deposited Successfully!")
                print("Current Balance :", account["Balance"])
            else:
                print("Invalid Amount")

            return

    print("Account Not Found")
def withdraw_money():

    account_number = input("Enter Account Number : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            amount = float(input("Enter Withdraw Amount : "))

            if amount <= 0:
                print("Invalid Amount")

            elif amount > account["Balance"]:
                print("Insufficient Balance")

            else:
                account["Balance"] -= amount
                print("\nMoney Withdrawn Successfully!")
                print("Current Balance :", account["Balance"])

            return

    print("Account Not Found")
def check_balance():

    account_number = input("Enter Account Number : ")
    pin = input("Enter PIN : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            if account["PIN"] == pin:
                print("\n===== ACCOUNT BALANCE =====")
                print("Account Number :", account["Account Number"])
                print("Customer Name  :", account["Name"])
                print("Balance        :", account["Balance"])
            else:
                print("Invalid PIN")

            return

    print("Account Not Found")
def view_account_details():

    account_number = input("Enter Account Number : ")
    pin = input("Enter PIN : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            if account["PIN"] == pin:

                print("\n========== ACCOUNT DETAILS ==========")
                print("Account Number :", account["Account Number"])
                print("Customer Name  :", account["Name"])
                print("Age            :", account["Age"])
                print("Phone Number   :", account["Phone"])
                print("Address        :", account["Address"])
                print("Account Type   :", account["Account Type"])
                print("Balance        :", account["Balance"])

            else:
                print("Invalid PIN")

            return

    print("Account Not Found")
def search_account():

    account_number = input("Enter Account Number : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            print("\n===== ACCOUNT FOUND =====")
            print("Account Number :", account["Account Number"])
            print("Customer Name  :", account["Name"])
            print("Phone Number   :", account["Phone"])
            print("Account Type   :", account["Account Type"])

            return

    print("Account Not Found")
def update_account():

    account_number = input("Enter Account Number : ")
    pin = input("Enter PIN : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            if account["PIN"] == pin:

                print("\nEnter New Details")

                account["Name"] = input("Enter Customer Name : ")
                account["Age"] = int(input("Enter Age : "))
                account["Phone"] = input("Enter Phone Number : ")
                account["Address"] = input("Enter Address : ")
                account["Account Type"] = input("Enter Account Type (Savings/Current) : ")

                print("\nAccount Updated Successfully!")

            else:
                print("Invalid PIN")

            return

    print("Account Not Found")
def delete_account():

    account_number = input("Enter Account Number : ")
    pin = input("Enter PIN : ")

    for account in accounts:

        if account["Account Number"] == account_number:

            if account["PIN"] == pin:

                accounts.remove(account)

                print("\nAccount Deleted Successfully!")

            else:
                print("Invalid PIN")

            return

    print("Account Not Found")
def view_all_accounts():

    if len(accounts) == 0:
        print("\nNo Accounts Found!")
        return

    print("\n========== ALL ACCOUNTS ==========")

    for account in accounts:

        print("---------------------------------")
        print("Account Number :", account["Account Number"])
        print("Customer Name  :", account["Name"])
        print("Phone Number   :", account["Phone"])
        print("Account Type   :", account["Account Type"])
        print("Balance        :", account["Balance"])
def save_data():

    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)

    print("\nData Saved Successfully!")
def load_data():

    global accounts

    try:

        with open("accounts.json", "r") as file:
            accounts = json.load(file)

        print("Data Loaded Successfully!")

    except FileNotFoundError:
        print("No Saved Data Found!")


def main_menu():

    while True:

        print("\n========== UNIVERSAL BANK MANAGEMENT SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View Account Details")
        print("6. Search Account")
        print("7. Update Account")
        print("8. Delete Account")
        print("9. View All Accounts")
        print("10. Save Data")
        print("11. Exit")

        choice = input("\nEnter Your Choice : ")

        if choice == "1":
            create_account()

        elif choice == "2":
            deposit_money()

        elif choice == "3":
            withdraw_money()

        elif choice == "4":
            check_balance()

        elif choice == "5":
            view_account_details()
        elif choice == "6":
            search_account()

        elif choice == "7":
            update_account()
        elif choice == "8":
            delete_account()

        elif choice == "9":
            view_all_accounts()

        elif choice == "10":
            save_data()
        elif choice == "11":
            print("Thank You")
            break

        else:
            print("Invalid Choice")


if login():
    load_data()
    main_menu()
