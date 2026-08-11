import tkinter as tk
window=tk.Tk()
window.title("To-Do List")
window.geometry("400x500")
window.config(bg="black") 
title=tk.Label(window,text="TO-DO list",bg="black",fg="white",font=("arial",20))
title.pack(pady=10)
entry=tk.Entry(window,font=("arial",14),width=25)
entry.pack(pady=10)
listbox=tk.Listbox(window,width=35,height=10,font=("arial",12)) 
listbox.pack(pady=10)
def add_task():
    task=entry.get()
    if task !="":
        listbox.insert(tk.END,task)
        entry.delete(0,tk.END) 
add_button=tk.Button(window,text="Add Task",command=add_task,bg="green",fg="white",font=("Arial",12)) 
add_button.pack(pady=5) 
window.mainloop()             

