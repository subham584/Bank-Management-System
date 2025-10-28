import mysql.connector as myconn

def connect():
    return myconn.connect(
        host="localhost",
        user="root",                 
        password="your MySQL password",    
        database="bank_management_system"
    )
