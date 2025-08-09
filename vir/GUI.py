from tkinter import*
from PIL import Image, ImageTk
import speech_to_text
import action

root = Tk()
root.title("my desktop assistant") #provide the title of the frame
root.geometry("550x675") #specify the size of the frame were 550 is width and 675 is height bt still we can resize it through the mouse
root.resizable(False, False) #it will not allow to resize the frame
root.config(bg="#09023b") #specify the color of the frame

#implementing ask function
def ask():
    user_val= speech_to_text.speech_to_text()
    bot_val= action.Action(user_val)
    text.insert(END, 'user--->'+user_val+"\n")
    if bot_val != None:
        text.insert(END,"bot <---"+str(bot_val)+"\n")
    if bot_val == "ok sir":
        root.destroy()


def send():
    send= entry.get()
    bot= action.Action(send)
    text.insert(END, 'user--->'+send+"\n")
    if bot != None:
        text.insert(END,"bot <---"+str(bot)+"\n")
    if bot == "ok sir":
        root.destroy()


def del_text():
    text.delete('1.0', "end")

# frame

frame = LabelFrame(root, padx=65, pady=1, borderwidth=3, relief="raised")
frame.config(bg="#09023b")
frame.grid(row=0, column=1, padx=55, pady=10)

# for creating text label
text_label=Label(frame, text="my desktop assistant", font=("Algerian", 14, "italic"), bg="#b17fb0")
text_label.grid(row=0, column=0, padx=20, pady=10)

#for inserting an image
image = ImageTk.PhotoImage(Image.open(r"C:\Users\gowri chandana p.b\OneDrive\Desktop\image\assistant.png"))
image_label = Label(frame, image=image)
image_label.grid(row=1, column=0, pady=2)

#for creating text field
text= Text(root, font=('BaskervilleOldFace 10 bold'), bg="#c19fbc")
text.grid(row=2, column=0)
text.place(x=100, y=395, width=395, height=100)

#for creating entry widget
entry= Entry(root, justify=CENTER)
entry.place(x=100, y=500, width=395, height=30)

#for creating buttons
button1= Button(root, text="ASK",bg="#9b7d97", pady=16, padx=40, borderwidth=3, relief=SOLID, command=ask)
button1.place(x=70, y=575)

button2= Button(root, text="send",bg="#9b7d97", pady=16, padx=40, borderwidth=3, relief=SOLID, command=send)
button2.place(x=400, y=575)

button3= Button(root, text="delete",bg="#9b7d97", pady=16, padx=40, borderwidth=3, relief=SOLID, command=del_text)
button3.place(x=225, y=575)

root.mainloop()