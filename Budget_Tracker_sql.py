import sqlite3

salary = input("Enter your salary: ")
rent = input("Enter your rent: ")
food_costs = input("Enter your food costs: ")

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute("CREATE TABLE budget (id INTEGER PRIMARY KEY AUTOINCREMENT, salary INTEGER, rent INTEGER, food_costs INTEGER)")
cursor.execute("INSERT INTO budget (salary, rent, food_costs) VALUES (?, ?, ?)", (salary, rent, food_costs))
connection.commit()

cursor.execute("SELECT salary - rent - food_costs FROM budget")
print("Remainder: ", cursor.fetchone()[0])

cursor.execute("SELECT rent * 100.0 / salary FROM budget")
print("Rent percentage: ", cursor.fetchone()[0], "%")

cursor.execute("SELECT rent + food_costs FROM budget")
print("Average consumption: ", cursor.fetchone()[0])

connection.close()