from tkinter import *
from tkinter import messagebox
subs = {}
dets = {}
def totsum():
    try:
        totalsum = int(entry2.get())+int(entry3.get())+int(entrya.get())+int(entryb.get())
    except ValueError:
        result_label.config(text="Enter valid marks!")    
        return
    subjects = get_sub.get().strip()
    if not subjects:
        result_label.config(text="Enter subject name!")
        return
    subs[subjects] = totalsum
    result_label.config(text=f"{subjects} added: {totalsum}")
    
    get_sub.delete(0,END)
    
    entry2.delete(0,END)
    entry3.delete(0,END)
    entrya.delete(0,END)
    entryb.delete(0,END)
    
    


def submit():
    name = entry1.get()
    if not name:
        result_label.config(text = "Enter student name!")
        return
    
        
    
    total = 0
    for e in subs.values():
        total += e

    dets[name]= total
    result_label.config(text = "subject and marks added!")
    subs.clear()
    entry1.delete(0,END)

def topscore():
    if not dets:
        messagebox.showwarning("warning","no student added yet!")
        return
    scores = list(dets.values())
    top_score = max(scores)
    top_name = []
    for n,s in dets.items():
        if s==top_score:
            top_name.append(n)
    studname = " , ".join(top_name) 
    messagebox.showinfo( f"Top Score",f"{top_score} : {studname} ")


window = Tk()
window.title("Mark Calculator")
window.config(background="white")
window.geometry("800x500")

label = Label(window,
              text="Mark Calculator",
              font=("Comic Sans",40,"bold"),
              bg = "white")
label.pack(pady =20)


Label(window,text = "Name of Student:",font=("Arial",15)).pack()

entry1 = Entry(window,
              font=("Arial",15))
entry1.pack()

sub_name_label = Label(window,font=("Arial",15),text="Enter subject name: ")
sub_name_label.pack()
get_sub = Entry(window,font = ("Arial",15))
get_sub.pack()

Label(window,text = "First Mid Term marks:",font=("Arial",15)).pack()
entrya = Entry(window,
               font = ("Arial",15))
entrya.pack()
Label(window,text = "First Term Marks:",font=("Arial",15)).pack()
entry2 = Entry(window,
              font=("Arial",15))
entry2.pack()
Label(window,text = "Second Mid Term Marks:",font=("Arial",15)).pack()
entryb = Entry(window,
               font = ("Arial",15))
entryb.pack()

Label(window,text = "Second Term Marks:",font=("Arial",15)).pack()
entry3 = Entry(window,
              font=("Arial",15))
entry3.pack()



frame = Frame(window)
frame.pack(side = RIGHT)
submit_button = Button(frame,
       text = "Submit",
       font=("Arial",25),
       command = totsum)
submit_button.pack(side=RIGHT)
add_button = Button(frame,
                    text="Add Student",
                    font = ("Arial",25),
                    command = submit)
add_button.pack(side = RIGHT)

      

topscore_button = Button(frame,
                         text="Find the top scorer",
                         font=("Arial",25),
                         command = topscore)
topscore_button.pack(side=RIGHT)
result_label = Label(window,
                     text = "",
                     font = ("Arial",25),
                     fg = "black",
                     bg = "white")
result_label.pack(pady=10,fill="x") 

window.mainloop()