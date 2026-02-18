# pyodbc is a python library that allows you to connect to databases using
# the ODBC(Open Database Connectivity) interface.
import pyodbc

# Connection string with the correct path and file name
conn_str = r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)}; DBQ=C:\Users\Bilal\OneDrive\Documents\Database1.accdb;'

# Connect to the Access Database using connection string
conn = pyodbc.connect(conn_str)

# Creating a cursor object to interact with SQL queries
cursor = conn.cursor()

# Execute a sample query to retrieve all records from the 'Customers' table
cursor.execute('SELECT * FROM Customers')

# Fetch and print each row in the result
for row in cursor.fetchall():
    print(row)

# Testing other queries with restrictions
# *to print the row where address is gulshan in our table
# cursor.execute("select * from Customers where Address='gulshan'")
# for row in cursor.fetchall():
#     print(row)

# *print name and number when orderid is 101
# cursor.execute("select Name, ContactNumber from Customers where OrderID='101'")
# for row in cursor.fetchall():
#     print(row)

# cursor.execute("select Name, Email from Customers "
#                "where Address='johar' OR OrderID='103'")
# for row in cursor.fetchall():
#     print(row)

# cursor.execute("select Name, Email from Customers "
#                "where Address in ('johar', 'gulshan') and OrderID in ('101', '103')")
# for row in cursor.fetchall():
#     print(row)

# INSERTING A RECORD
# cursor.execute("INSERT INTO Customers(CustomerID, Name, ContactNumber, Email, Address, OrderID) "
#                "VALUES('4', 'noman', '37412289', 'hasdfjj@mail.com','malir', '104')")
# print("One record has been inserted")
# conn.commit()

# UPDATING A RECORD
# cursor.execute("UPDATE Customers set Address='DHA'"
#                "WHERE Address='malir'")
# print("One record has been updated")
# conn.commit()

# DELETING A RECORD
# cursor.execute("DELETE * FROM Customers "
#                "WHERE Address='DHA'")
# print("One record has been deleted")
# conn.commit()