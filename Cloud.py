
import tkinter as tk
from tkinter import messagebox
import csv

def submit():
    name = name_entry.get()
    email = email_entry.get()
    date = date_entry.get()

    if name == "" or email == "" or date == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    with open("attendance.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, email, date])

    messagebox.showinfo("Success", "Attendance Submitted Successfully!")

    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Attendance Form")
root.geometry("400x300")

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Date (DD-MM-YYYY)").pack()
date_entry = tk.Entry(root, width=40)
date_entry.pack()

tk.Button(root, text="Submit", command=submit).pack(pady=10)

root.mainloop()
