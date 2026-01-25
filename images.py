# from tkinter import *
# from PIL import Image, ImageTk

# root = Tk()
# root.title('image')
# root.geometry("600x600")

# upload = Image.open("flower.jpg")


# image = ImageTk.PhotoImage(upload)

# label = Label(root, image=image, height=350, width=300)
# label.place(x=100, y=100)
# label2 = Label(root, text="This is how you add an image in Tkinter Window")
# label.place(x=40, y=360)

# root.mainloop()

from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title('image')
root.geometry("600x600")

upload = Image.open("flower.jpg")
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image)
label.pack(pady=20)  # centered horizontally

label2 = Label(root, text="This is how you add an image in Tkinter Window")
label2.pack()

root.mainloop()
