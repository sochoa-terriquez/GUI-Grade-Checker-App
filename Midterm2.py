#Question 4: GUI Grade Checker App
from tkinter import *  # Import everything from the Tkinter library
root = Tk()
root.title("Grade Checker App")
root.geometry("300x200")  # Set window size as a string "widthxheight"
#root.resizeable(0,0) or root.resizable(width=False, height=False) to not allow people to expand GUI window
#print(root)  # Print the reference of the Tkinter window object in the console

def check_grade():
    grade = int(entry.get())
    if grade >= 90:
        result.config(text="Grade received: A")
    else:
        result.config(text="Grade received: B or lower")

Label(root, text="Enter your grade (in # form): ").pack()
entry = Entry(root)
entry.pack()
Button(root, text="Submit", command=check_grade).pack()
result = Label(root, text="")
result.pack()
root.mainloop()

