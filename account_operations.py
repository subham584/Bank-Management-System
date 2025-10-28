import random
import string
from db_config import connect

def generate_account_no():
    alpha = ''.join(random.choices(string.ascii_uppercase, k=3))
    num = ''.join(random.choices(string.digits, k=3))
    spchar = random.choice("!@#$%^&*")
    return alpha + num + spchar


def create_account():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    email = input("Enter your email: ")
    pin = int(input("Enter your 4-digit PIN: "))

    if age < 18 or len(str(pin)) != 4:
        print("Sorry, you cannot create an account.")
        return

    acc_no = generate_account_no()
    db = connect()
    cursor = db.cursor()

    sql = "INSERT INTO accounts (name, age, email, pin, account_number, balance) VALUES (%s,%s,%s,%s,%s,%s)"
    values = (name, age, email, pin, acc_no, 0)
    cursor.execute(sql, values)
    db.commit()

    print("\n✅ Account created successfully!")
    print(f"Account Number: {acc_no}")
    db.close()


def deposit_money():
    acc_no = input("Enter your Account Number: ")
    pin = int(input("Enter your PIN: "))
    amount = float(input("Enter deposit amount: "))

    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT balance FROM accounts WHERE account_number=%s AND pin=%s", (acc_no, pin))
    result = cursor.fetchone()

    if not result:
        print("❌ Account not found.")
    else:
        if amount > 10000 or amount <= 0:
            print("❌ Invalid amount. Deposit below ₹10,000 only.")
        else:
            cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_number=%s", (amount, acc_no))
            db.commit()
            print("✅ Amount deposited successfully!")

    db.close()


def withdraw_money():
    acc_no = input("Enter your Account Number: ")
    pin = int(input("Enter your PIN: "))
    amount = float(input("Enter withdrawal amount: "))

    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT balance FROM accounts WHERE account_number=%s AND pin=%s", (acc_no, pin))
    result = cursor.fetchone()

    if not result:
        print("❌ Account not found.")
    elif result[0] < amount:
        print("❌ Insufficient balance.")
    else:
        cursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_number=%s", (amount, acc_no))
        db.commit()
        print("✅ Amount withdrawn successfully.")

    db.close()


def show_details():
    acc_no = input("Enter your Account Number: ")
    pin = int(input("Enter your PIN: "))

    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT name, age, email, account_number, balance FROM accounts WHERE account_number=%s AND pin=%s", (acc_no, pin))
    result = cursor.fetchone()

    if result:
        print("\n===== ACCOUNT DETAILS =====")
        print(f"Name: {result[0]}")
        print(f"Age: {result[1]}")
        print(f"Email: {result[2]}")
        print(f"Account No: {result[3]}")
        print(f"Balance: ₹{result[4]}")
    else:
        print("❌ Account not found or wrong PIN.")
    db.close()


def update_details():
    acc_no = input("Enter your Account Number: ")
    pin = int(input("Enter your PIN: "))

    db = connect()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM accounts WHERE account_number=%s AND pin=%s", (acc_no, pin))
    result = cursor.fetchone()

    if not result:
        print("❌ No such user found.")
        db.close()
        return

    new_name = input("Enter new name (or press enter to skip): ")
    new_email = input("Enter new email (or press enter to skip): ")
    new_pin = input("Enter new 4-digit PIN (or press enter to skip): ")

    if new_name == "":
        new_name = result[1]
    if new_email == "":
        new_email = result[3]
    if new_pin == "":
        new_pin = result[4]

    cursor.execute("UPDATE accounts SET name=%s, email=%s, pin=%s WHERE account_number=%s",
                   (new_name, new_email, new_pin, acc_no))
    db.commit()
    print("✅ Details updated successfully.")
    db.close()


def delete_account():
    acc_no = input("Enter your Account Number: ")
    pin = int(input("Enter your PIN: "))
    confirm = input("Are you sure you want to delete your account? (y/n): ")

    if confirm.lower() != 'y':
        print("❌ Account deletion cancelled.")
        return

    db = connect()
    cursor = db.cursor()
    cursor.execute("DELETE FROM accounts WHERE account_number=%s AND pin=%s", (acc_no, pin))
    db.commit()

    if cursor.rowcount > 0:
        print("✅ Account deleted successfully.")
    else:
        print("❌ Account not found.")
    db.close()
