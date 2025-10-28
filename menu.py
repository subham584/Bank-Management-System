from account_operations import *

def menu():
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Show Account Details")
        print("5. Update Account Details")
        print("6. Delete Account")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            show_details()
        elif choice == "5":
            update_details()
        elif choice == "6":
            delete_account()
        elif choice == "7":
            print("Exiting system. Thank you!")
            break
        else:
            print("Invalid choice. Try again.")
