# # Task 1
# import pyodbc
# from tkinter import *
# from tkinter import ttk
#
# # CONNECTION FUNCTION
# def connect_db():
#     conn_str = (r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
#                 r' DBQ=C:\Users\Bilal\OneDrive\Documents\Python\university.accdb;')
#     conn = pyodbc.connect(conn_str)
#     return conn
#
# # FUNCTION TO FETCH DATA
# def fetch_data():
#     conn = connect_db()
#     cursor = conn.cursor()
#     cursor.execute("SELECT Tid, tname, designation, salary, deptid FROM Teacher")
#     rows = cursor.fetchall()
#     conn.close()
#     return rows
#
# def load_data():
#     for row in tree.get_children():
#         tree.delete(row) # clear existing data
#     for record in fetch_data():
#         tree.insert("", END, values=record)
#
# root = Tk()
# root.title("Teacher Table")
#
# # treeview to display data
# columns = ('Tid', 'Name', 'Designation', 'Salary', 'Deptid')
# tree = ttk.Treeview(root, columns=columns, show="headings")
# for col in columns:
#     tree.heading(col, text=col)
#     tree.column(col, width=100, anchor='center')
# tree.pack(fill=BOTH, expand=True)
#
# button = Button(root, text="Load Data", command=load_data)
# button.pack(pady=10)
#
# root.mainloop()

# Task 2
import pyodbc
from tkinter import *
root = Tk()
root.title("Insert and Delete")
conn_str = (r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
            r'DBQ=C:\Users\Bilal\OneDrive\Documents\Python\university.accdb;')
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()
def insert():
    cursor.execute("INSERT INTO Teacher(Tid, tname, designation, salary, deptid)"
                   "VALUES('t500', 'Wahaj', 'Professor', '100000', 'd100')")
    conn.commit()
    l = Label(root, text="Record has been inserted!", font="Arial 14")
    l.pack(anchor='center')
def delete():
    cursor.execute("DELETE * FROM Teacher WHERE tname='Wahaj'")
    conn.commit()
    l = Label(root, text="Record has been deleted!", font="Arial 14")
    l.pack(anchor='center')

insert_button = Button(root, text="Click here to Insert!", command=insert)
insert_button.pack(anchor='w', padx=10, pady=10, fill=BOTH)
delete_button = Button(root, text="Click here to Delete!", command=delete)
delete_button.pack(anchor='w', padx=10, pady=10, fill=BOTH)
root.mainloop()