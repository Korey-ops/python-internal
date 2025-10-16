import tkinter
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime, timedelta


def Enter_info():
    First_name = first_name_entry.get()
    Last_name = last_name_entry.get()

    if First_name and Last_name:
        Title = Title_combobox.get()
        Sign = Sign_spinbox.get()


        if int(Sign) < int(My_dict["Sign"]):
            Fog = Fog_spinbox.get()


            if int(Fog) < int(My_dict["fog"]):
                Table = Table_spinbox.get()

                if int(Table) < int(My_dict["Table"]):
                    current_datetime = datetime.now()
                    date = current_datetime.date()
                    time_hired = duration_spinbox.get()
                    return_date = date + timedelta(weeks=int(time_hired))
                    print("Title:", Title, "First Name:", First_name, "Last Name:", Last_name)
                    print("has hired:", Sign,"signs,", Fog, "fog machines,", Table,"Table and chairs,")
                    print("and they will be returned by", return_date )
                    print("-------------------------------------------------------------------------------------")
                else:
                    tkinter.messagebox.showwarning(title="error", message=("The max number of Table and Chairs is",My_dict["Table"]))
            else:
                tkinter.messagebox.showwarning(title="error", message=("The max number of Fog machines is",My_dict["Fog"]))
        else:
            tkinter.messagebox.showwarning(title="error", message=("The max number of signs is",My_dict["Sign"]))
    else:
        tkinter.messagebox.showwarning(title="error", message="First name and Last name are required")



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


for widget in user_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#item info
item_info_box = tkinter.LabelFrame(frame, text="Item Info")
item_info_box.grid(row=1, column=0, padx=20, pady=20)

My_dict = {"Sign":10, "fog":15, "Table":20}
Max_sign_value = My_dict["Sign"]
Max_fog_value = My_dict["fog"]
Max_Table_value = My_dict["Table"]


Sign_label = tkinter.Label(item_info_box, text="Signs Hired")
Sign_label.grid(row=0, column=0)
Sign_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=Max_sign_value)
Sign_spinbox.grid(row=1, column=0)


Fog_label = tkinter.Label(item_info_box, text="Fog Machines Hired")
Fog_label.grid(row=0, column=1)
Fog_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=Max_fog_value)
Fog_spinbox.grid(row=1, column=1)



Table_label = tkinter.Label(item_info_box, text="Table And Chairs Hired")
Table_label.grid(row=0, column=2)
Table_spinbox = tkinter.Spinbox(item_info_box, from_=1, to_=Max_Table_value)
Table_spinbox.grid(row=1, column=2)



duration_label = tkinter.Label(item_info_box, text="Weeks hired")
duration_label.grid(row=2, column=0)
duration_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=10)
duration_spinbox.grid(row=3, column=0)

for widget in item_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#Button
Button = tkinter.Button(frame, text="Enter Information", command= Enter_info)
Button.grid(row=3, column=0, sticky="news", padx=10, pady=5)




window.mainloop()