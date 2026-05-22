from tkinter import *

# Main Window
root = Tk()
root.title("Classic Calculator")
root.geometry("360x520")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

# Entry Screen
entry = Entry(
    root,
    width=15,
    font=("Poppins", 28),
    bd=0,
    bg="#2d2d2d",
    fg="white",
    justify=RIGHT
)

entry.place(x=20, y=30, width=320, height=60)

# Functions
def click(number):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, str(current) + str(number))

def clear():
    entry.delete(0, END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, result)
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

# Button Design Function
def create_button(text, x, y, color, command):
    Button(
        root,
        text=text,
        command=command,
        font=("Arial", 18, "bold"),
        bg=color,
        fg="white",
        activebackground="#555",
        activeforeground="white",
        bd=0,
        cursor="hand2"
    ).place(x=x, y=y, width=70, height=70)

# Row 1
create_button("C", 20, 120, "#ff4d4d", clear)
create_button("/", 105, 120, "#ff9500", lambda: click("/"))
create_button("*", 190, 120, "#ff9500", lambda: click("*"))
create_button("-", 275, 120, "#ff9500", lambda: click("-"))

# Row 2
create_button("7", 20, 210, "#3a3a3a", lambda: click("7"))
create_button("8", 105, 210, "#3a3a3a", lambda: click("8"))
create_button("9", 190, 210, "#3a3a3a", lambda: click("9"))
create_button("+", 275, 210, "#ff9500", lambda: click("+"))

# Row 3
create_button("4", 20, 300, "#3a3a3a", lambda: click("4"))
create_button("5", 105, 300, "#3a3a3a", lambda: click("5"))
create_button("6", 190, 300, "#3a3a3a", lambda: click("6"))
create_button("=", 275, 300, "#00b894", equal)

# Row 4
create_button("1", 20, 390, "#3a3a3a", lambda: click("1"))
create_button("2", 105, 390, "#3a3a3a", lambda: click("2"))
create_button("3", 190, 390, "#3a3a3a", lambda: click("3"))
create_button(".", 275, 390, "#3a3a3a", lambda: click("."))

# Row 5
Button(
    root,
    text="0",
    command=lambda: click("0"),
    font=("Arial", 18, "bold"),
    bg="#3a3a3a",
    fg="white",
    activebackground="#555",
    activeforeground="white",
    bd=0,
    cursor="hand2"
).place(x=20, y=480, width=325, height=50)

# Run Window
root.mainloop()