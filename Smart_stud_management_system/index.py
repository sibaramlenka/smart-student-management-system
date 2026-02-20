import tkinter as tk
from tkinter import *
from tkinter import messagebox
import psycopg2


#DATABASE CONNECTION
def get_connection():
    return psycopg2.connect(dbname="postgres",user="postgres",password="sibaram@2005",host="localhost",port="5432")


#INSERTING STUDENTS
def add_student():
    try:
        conn=get_connection()
        cur=conn.cursor()
        
        cur.execute('''INSERT INTO students(name,roll,dept) VALUES(%s,%s,%s)''',
                    (name_entry.get(),roll_entry.get(),dept_entry.get()))
        
        
        conn.commit()
        cur.close()
        conn.close()
        
        messagebox.showinfo("SUCCESS","student data added successsfully")
        
    except Exception as e:
        messagebox.showerror("Error",str(e))
        
#RETRIEVING STUDENT DETAILS

def view_student():
    try:
        conn=get_connection()
        cur=conn.cursor()
        
        cur.execute("SELECT * FROM students")
        rows=cur.fetchall()
        
        output.delete(0,tk.END)
        for row in rows:
            output.insert(tk.END,row)
            
        cur.close()
        conn.close()
        
    except Exception as e:
        messagebox.showerror("Error",str(e))
        
#GUI - TKINTER

root=tk.Tk()
root.title("Smart Student Managemnt System")

tk.Label(root,text="name").grid(row=0,column=0)
tk.Label(root,text="Roll").grid(row=1,column=0)
tk.Label(root,text="Department").grid(row=2,column=0)

name_entry=tk.Entry(root)
roll_entry=tk.Entry(root)            
dept_entry=tk.Entry(root)

name_entry.grid(row=0,column=1)
roll_entry.grid(row=1,column=1)
dept_entry.grid(row=2,column=1)

tk.Button(root,text="Add Students",command=add_student).grid(row=3,column=0)
tk.Button(root,text="View Students",command=view_student).grid(row=3,column=1)

output=tk.Listbox(root,width=50)
output.grid(row=4,column=0,columnspan=2)

root.mainloop()