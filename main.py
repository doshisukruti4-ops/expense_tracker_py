import mysql.connector

con=mysql.connector.connect(
    host="localhost",user="root",password="",database="expense_db"
)
cursor=con.cursor()
def add_expense():
    name = input("Enter expense name:\n")
    category = input("Enter category:\n")
    amount = input("Enter amount:\n")
    expense_date = input("Enter date (YYYY-MM-DD):\n")

    sql = """INSERT INTO expenses (name, category, amount, expense_date)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (name, category, amount, expense_date))
    con.commit()
    print("Expense added successfully!")
def display_expense():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    if not rows:
        print("No expenses found.")
    else:
        print("\n----- EXPENSES -----")

        for row in rows:
            print("ID:", row[0])
            print("Name:", row[1])
            print("Category:", row[2])
            print("Amount:", row[3])
            print("Date:", row[4])
            print("--------------------")
def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print("Total Expense:", total)
while True:
     print("\n===== EXPENSE TRACKER =====")
     print("1. Add Expense")
     print("2. Display Expenses")
     print("3. Total Expense")
     print("4. Exit")

     choice = input("\nEnter your choice:\n") 
     if choice == "1":
           add_expense()
     elif choice == "2":
         display_expense()
     elif choice== "3":
         total_expense()
     elif choice == "4":
         break
     else :
         print("invalid choice..")
cursor.close()
con.close()                              
