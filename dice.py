import tkinter as tk
from PIL import Image, ImageTk
import random 

window=tk.Tk()
window.geometry("800x800")
window.title("Dice Simulator")  

dice =[
    r"C:\Users\Welcome\Downloads\Untitled design.png",
       r"C:\Users\Welcome\Downloads\Untitled design (1).png",
       r"C:\Users\Welcome\Downloads\Untitled design (2).png",
       r"C:\Users\Welcome\Downloads\Untitled design (3).png",
       r"C:\Users\Welcome\Downloads\Untitled design (4).png",
       r"C:\Users\Welcome\Downloads\Untitled design (5).png"
    ]
image1= ImageTk.PhotoImage(Image.open(random.choice(dice)))
image2= ImageTk.PhotoImage(Image.open(random.choice(dice)))

label1= tk.Label(window, image=image1)
label2= tk.Label(window, image=image2)

label1.image= image1
label2.image= image2

label1.place(x=50, y=100)
label2.place(x=500, y=100)

def roll_dice():
    image1=ImageTk.PhotoImage(Image.open(random.choice(dice)))
    label1.configure(image=image1)
    label1.image = image1

    image2=ImageTk.PhotoImage(Image.open(random.choice(dice)))
    label2.configure(image=image2)
    label2.image =image2

button= tk.Button(window, text="ROLL", bg="red", fg="black", command=roll_dice)
button.place(x=500 , y=10)
window.mainloop()

