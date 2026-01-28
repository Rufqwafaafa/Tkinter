from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x400')

upload = Image.open("calculator.jpg")
upload = upload.resize((300,300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg = 'light blue')
label.place(x=180, y=20)

label1 = Label(root,
    text = "Hey User! Weclome to the Demonination Counter Application",
    bg = 'light blue')
label1.place(relx=0.5, y=350, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
    "Alert", "Do you want to calcualte the following denomination")
    if MsgBox == "ok":
        topwin()

button1 = Button(root,
    text = "Let's get started",
    command=msg,
    bg='brown',
    fg='white')
button1.place(x=260, y=360)

def topwin():
    top = Toplevel(root)   # <-- Corrected TopLevel to Toplevel
    top.title("Currency Denomination Counter")
    top.configure(bg='grey')
    top.geometry("600x400")

    # Heading
    label = Label(top, text="Enter Amount", bg="grey", font=("Arial", 12))
    label.place(x=230, y=50)

    # Entry for amount
    entry = Entry(top, width=20)
    entry.place(x=200, y=80)

    # Result label
    lbl = Label(top, text="", bg="grey", font=("Arial", 10))
    lbl.place(x=140, y=170)

    # Denomination labels
    l1 = Label(top, text="100 :", bg="grey")
    l2 = Label(top, text="50 :", bg="grey")
    l3 = Label(top, text="10 :", bg="grey")

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    # Result textboxes
    t1 = Entry(top, width=10)
    t2 = Entry(top, width=10)
    t3 = Entry(top, width=10)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    # Calculation logic
    def calculate():
        try:
            amount = int(entry.get())

            n100 = amount // 100
            amount %= 100

            n50 = amount // 50
            amount %= 50

            n10 = amount // 10

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, n100)
            t2.insert(END, n50)
            t3.insert(END, n10)

            lbl.config(text="Denomination Calculated Successfully")

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    # Button
    btn = Button(top, text="Calculate", command=calculate, bg="brown", fg="white")
    btn.place(x=240, y=120)

    
    top.mainloop()

root.mainloop()