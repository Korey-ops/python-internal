import tkinter
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime, timedelta
import openpyxl
from openpyxl import load_workbook
import os
import random

def Enter_info():
    First_name = first_name_entry.get()
    Last_name = last_name_entry.get()

    if First_name and Last_name:

        Title = Title_combobox.get()
        item_name = item_name_input.get()
        amount = Amount_spinbox.get()

        if int(amount) < 500:

            reciept = receipt_entry.get()
            if int(reciept):
                raffle = random.randint(1, 1000)
                current_datetime = datetime.now()
                Date_Hired = current_datetime.date()
                time_hired = duration_spinbox.get()
                return_date = Date_Hired + timedelta(weeks=int(time_hired))
                print("Title:", Title, "First Name:", First_name, "Last Name:", Last_name)
                print("has hired:", amount, item_name)
                print("and they will be returned by", return_date )
                print("-------------------------------------------------------------------------------------")


                filepath = "C:/Users/User/Documents/Github/python-internal/data.xlsx"

                if not os.path.exists(filepath):
                    workbook = openpyxl.Workbook()
                    sheet1 = workbook.active
                    heading = ["First Name", "Last Name", "Title", "Item Hired", 
                            "Amount Hired", "Date Hired", "Return Date", "Receipt Number"]
                    sheet1.column_dimensions['A'].width = 25
                    sheet1.column_dimensions['B'].width = 25
                    sheet1.column_dimensions['C'].width = 25
                    sheet1.column_dimensions['D'].width = 25
                    sheet1.column_dimensions['E'].width = 25
                    sheet1.column_dimensions['F'].width = 25
                    sheet1.column_dimensions['G'].width = 25
                    sheet1.column_dimensions['H'].width = 25
                    sheet1.append(heading)

                    ws2 = workbook.create_sheet("Raffle")
                    Raffle_heading = ["First Name", "Last Name", "Raffle number"]
                    ws2.column_dimensions['A'].width = 25
                    ws2.column_dimensions['B'].width = 25
                    ws2.column_dimensions['C'].width = 25
                    ws2.append(Raffle_heading)
                    
                    workbook.save(filepath)
                workbook = openpyxl.load_workbook(filepath)
                sheet1 = workbook.active
                sheet1.append([First_name, Last_name, Title, item_name, 
                            amount, Date_Hired, return_date, reciept  ])
                ws2 = workbook['Raffle']
                ws2.append([First_name, Last_name, raffle])
                workbook.save(filepath)
            else:
                tkinter.messagebox.showwarning(title="error", message="The Reciept Number must be a number")

        else:
            tkinter.messagebox.showwarning(title="error", message="The max number of items is 500")
    else:
        tkinter.messagebox.showwarning(title="error", message="First name and Last name are required")

    


def search():
        wb = load_workbook(filepath)
        sheet = wb.active

        search_Value = delete_button.get()
        for row in sheet.iter_rows():
            for cell in row:
                cell_spot = cell.value
                if cell_spot == search_Value:
                    cell_row = cell.row
                    print(f"found  '{search_Value}', in row: '{cell_row}'")
                    sheet.delete_rows(cell_row)
                    wb.save("data.xlsx")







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


item_name_label = tkinter.Label(item_info_box, text="Item Name")
item_name_label.grid(row=0, column=0)
item_name_input = ttk.Combobox(item_info_box, values=["","Table And Chairs","Signs","Balloons"])
item_name_input.grid(row=1, column=0)

Amount_label = tkinter.Label(item_info_box, text="Amount Hired")
Amount_label.grid(row=0, column=1)
Amount_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=500)
Amount_spinbox.grid(row=1, column=1)


duration_label = tkinter.Label(item_info_box, text="Weeks hired")
duration_label.grid(row=0, column=2)
duration_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=52)
duration_spinbox.grid(row=1, column=2)


reciept_label = tkinter.Label(item_info_box, text="Reciept number")
reciept_label.grid(row=2, column=0)
receipt_entry = ttk.Entry(item_info_box)
receipt_entry.grid(row=3, column=0)

for widget in item_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#Button
Button = tkinter.Button(frame, text="Enter Information", command= Enter_info)
Button.grid(row=3, column=0, sticky="news", padx=10, pady=5)

















filepath = "C:/Users/User/Documents/Github/python-internal/data.xlsx"
Delete_window = tkinter.Toplevel(window)
Delete_window.title("delete window")
frame2 = tkinter.Frame(Delete_window)
frame2.pack()

Delete_box = tkinter.LabelFrame(frame2, text="user Info")
Delete_box.grid(row=0, column=0, padx=20, pady=20)


Delete_label = tkinter.Label(Delete_box, text="receipt number to delete")
Delete_label.grid(row=0, column=0)

delete_button = tkinter.Entry(Delete_box)
delete_button.grid(row=0, column=1)
search_button = tkinter.Button(Delete_box, text="delete", command=search)
search_button.grid(row=0, column=2)


close_button = tkinter.Button(Delete_box, text="close", command=Delete_window.destroy)
close_button.grid(row=1, column=0)


window.mainloop()