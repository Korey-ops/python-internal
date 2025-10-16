import tkinter
from tkinter import ttk

#set up the window variable
window = tkinter.Tk()
window.title("Party Hire")



frame = tkinter.Frame(window)
frame.pack()


#user/customer info
user_info_box = tkinter.LabelFrame(frame, text="user Info")
user_info_box.grid(row=0, column=0, padx=20, pady=20)

first_name_label = tkinter.Label(user_info_box, text="First Name")
first_name_label.grid(row=0, column=0)
last_name_label = tkinter.Label(user_info_box, text="Last name")
last_name_label.grid(row=0, column=1)



#the entries for first and last name
first_name_entry = tkinter.Entry(user_info_box)
first_name_entry.grid(row=1, column=0)
last_name_entry = tkinter.Entry(user_info_box)
last_name_entry.grid(row=1, column=1)



#title of the person and teh inputs in regards to it
Title_label = tkinter.Label(user_info_box, text="Title")
Title_label.grid(row=0, column=2)
Title_combobox = ttk.Combobox(user_info_box, values=["","Mr", "Ms", "Mrs"])
Title_combobox.grid(row=1, column=2)

duration_label = tkinter.Label(user_info_box, text="Weeks hired")
duration_label.grid(row=2, column=0)
duration_spinbox = tkinter.Spinbox(user_info_box, from_=1, to=10)
duration_spinbox.grid(row=3, column=0)

for widget in user_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)



item_info_box = tkinter.LabelFrame(frame, text="user Info")
item_info_box.grid(row=0, column=0, padx=20, pady=20)




window.mainloop()