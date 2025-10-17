import tkinter
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime, timedelta
import openpyxl
from openpyxl import load_workbook
import os
import random



#defining submision of the form
def enter_info():
    #pulling values for teh first and last name variables
    first_name = first_name_entry.get()
    last_name = last_name_entry.get()

    #Checking the form for if the boxes for first and last name are filled
    if first_name and last_name:
        
        #Pulling values for teh title of the person
        #the name of the item and finally the amount of said item
        title = title_combobox.get()
        item_name = item_name_input.get()
        amount = amount_spinbox.get()

        #setting a constant variable
        MAX_ITEMS = 500

        #checking the form for if the amount of items hired is less than 500
        if int(amount) < MAX_ITEMS:
            
            #Looking at the form and pulling the value for the receipt number
            reciept = receipt_entry.get()

            #Making sure the values for the receipt number is a number not words
            if int(reciept):

                #Generating a random number for the forms submission as a raffle number
                raffle = random.randint(1, 1000)

                #Getting the current date and assigning it a variable
                current_datetime = datetime.now()
                #Getting only the date from the sate time variable
                date_Hired = current_datetime.date()
                #pulling the value from the duration spinbox and assigning it a variable
                time_hired = duration_spinbox.get()
                #calculating the date of return for that specific order fullfilment
                return_date = date_Hired + timedelta(weeks=int(time_hired))

                # a simple print process for the data and for instant recollection before moving onto the next order
                print("Title:", title, "First Name:", first_name, "Last Name:", last_name)
                print("has hired:", amount, item_name)
                print("and they will be returned by", return_date )
                print("-------------------------------------------------------------------------------------")

                #Setting up the filepath for the programs excel sheet
                filepath = "C:/Users/User/Documents/Github/python-internal/data.xlsx"

                #checking that the data file exists
                if not os.path.exists(filepath):
                    #creating a new workbook to fit the filepath
                    workbook = openpyxl.Workbook()
                    #assigning a variable to the sheet
                    sheet1 = workbook.active
                    #Creating headings for the columns in the excel sheet
                    heading = ["First Name", "Last Name", "Title", "Item Hired", 
                            "Amount Hired", "Date Hired", "Return Date", "Receipt Number"]
                    #setting the width of the columns in the sheet
                    sheet1.column_dimensions['A'].width = 25
                    sheet1.column_dimensions['B'].width = 25
                    sheet1.column_dimensions['C'].width = 25
                    sheet1.column_dimensions['D'].width = 25
                    sheet1.column_dimensions['E'].width = 25
                    sheet1.column_dimensions['F'].width = 25
                    sheet1.column_dimensions['G'].width = 25
                    sheet1.column_dimensions['H'].width = 25
                    #appending all of the dimension changes and the creation of the workboook
                    sheet1.append(heading)

                    #setting up a second sheet
                    ws2 = workbook.create_sheet("Raffle")
                    #headings for the sheet
                    Raffle_heading = ["First Name", "Last Name", "Raffle number"]
                    #setting column dimensions
                    ws2.column_dimensions['A'].width = 25
                    ws2.column_dimensions['B'].width = 25
                    ws2.column_dimensions['C'].width = 25
                    #appending the second sheet
                    ws2.append()

                    #overall save of the excel file
                    workbook.save(filepath)
                
                #if the file exists load the file
                workbook = openpyxl.load_workbook(filepath)
                #setting sheet one to the default sheet
                sheet1 = workbook.active
                #appending values of the multiple variables 
                sheet1.append([first_name, last_name, title, item_name, 
                            amount, date_Hired, return_date, reciept  ])
                #loading the individual sheet by the name
                ws2 = workbook['Raffle']
                #appending the values to the selected sheet
                ws2.append([first_name, last_name, raffle])
                #saving the file
                workbook.save(filepath)
            else:
                #if the receipt number is not a number if not it will shop an error message
                tkinter.messagebox.showwarning(title="error", message="The Reciept Number must be a number")

        else:
            #if the amount of items wanting ot hire is larger than 500 it will shopw an error message
            tkinter.messagebox.showwarning(title="error", message="The max number of items is 500")
    else:
        #if the first and last name values are not filled it will how an error message
        tkinter.messagebox.showwarning(title="error", message="First name and Last name are required")
    
#defining the search command for a button
def search():
        #Loading the workbook then asigning it the sheet variable
        wb = load_workbook(filepath)
        sheet = wb.active
    
        #pulling the delete button value as the search value
        search_Value = delete_button.get()

        #iterating the rows in the file
        for row in sheet.iter_rows():
            #searching cells in the rows of data
            for cell in row:
                #assining a variable to cell value
                cell_spot = cell.value
                # if teh search value is found it will do this
                if cell_spot == search_Value:
                    #assign variable to cell row number
                    cell_row = cell.row
                    #print where it was found
                    print(f"found  '{search_Value}', in row: '{cell_row}'")
                    #delete the row with the search valuie in it
                    sheet.delete_rows(cell_row)
                    #save the file
                    wb.save("data.xlsx")

#define the raffle pull command
def raffle_pull():
    #loading the workbook and also loading specific sheet by name
    workbook = openpyxl.load_workbook(filepath)
    ws2 = workbook['Raffle']

    #iterating the rows in the file
    for row in ws2.iter_rows():
        #searching cells in the rows of data
        for cell in row:
            #printing the values for data in that row
            print(cell.value, end="\t")
        #break in the lines
        print()
        print()



#set up the window variable
window = tkinter.Tk()
window.title("Party Hire")

#setting up the parent frame
frame = tkinter.Frame(window)
frame.pack()

#user/customer info box of the window
user_info_box = tkinter.LabelFrame(frame, text="user Info")
user_info_box.grid(row=0, column=0, padx=20, pady=20)

#Labels for first and last name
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
title_label = tkinter.Label(user_info_box, text="Title")
title_label.grid(row=0, column=2)
title_combobox = ttk.Combobox(user_info_box, values=["","Mr", "Ms", "Mrs"])
title_combobox.grid(row=1, column=2)

#all widgets inside this child frame will abide by this spacing
for widget in user_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#item info child frame
item_info_box = tkinter.LabelFrame(frame, text="Item Info")
item_info_box.grid(row=1, column=0, padx=20, pady=20)

#The labels and input for the item name using a combobox dropdown
item_name_label = tkinter.Label(item_info_box, text="Item Name")
item_name_label.grid(row=0, column=0)
item_name_input = ttk.Combobox(item_info_box, values=["","Table And Chairs","Signs","Balloons"])
item_name_input.grid(row=1, column=0)

#The labels and input for the amount of items using a spinbox for ease of choice
amount_label = tkinter.Label(item_info_box, text="Amount Hired")
amount_label.grid(row=0, column=1)
amount_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=500)
amount_spinbox.grid(row=1, column=1)

#The labels and input for the duration of weeks using a spinbox
duration_label = tkinter.Label(item_info_box, text="Weeks hired")
duration_label.grid(row=0, column=2)
duration_spinbox = tkinter.Spinbox(item_info_box, from_=1, to=52)
duration_spinbox.grid(row=1, column=2)

#The labels and input for the Receipt number using a entry box
reciept_label = tkinter.Label(item_info_box, text="Reciept number")
reciept_label.grid(row=2, column=0)
receipt_entry = ttk.Entry(item_info_box)
receipt_entry.grid(row=3, column=0)

#all widgets inside this child frame will abide by this spacing
for widget in item_info_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#Button for the data submission
button = tkinter.Button(frame, text="Enter Information", command= enter_info)
button.grid(row=3, column=0, sticky="news", padx=10, pady=5)



#identifying the filepath outside a variable definition because of use in open code
filepath = "C:/Users/User/Documents/Github/python-internal/data.xlsx"

#creating an admin window
delete_window = tkinter.Toplevel(window)
delete_window.title("delete window")

#creating a parent frame for the window
frame2 = tkinter.Frame(delete_window)
frame2.pack()

#creating a childframe for the admin window
delete_box = tkinter.LabelFrame(frame2, text="user Info")
delete_box.grid(row=0, column=0, padx=20, pady=20)

#label for the delete child frame and its entries
delete_label = tkinter.Label(delete_box, text="receipt number to delete")
delete_label.grid(row=0, column=0)

#entry for the delete value traced by receipt number
delete_button = tkinter.Entry(delete_box)
delete_button.grid(row=0, column=1)

#Buttone to execute the search and delete definition
search_button = tkinter.Button(delete_box, text="delete", command=search)
search_button.grid(row=0, column=2)

#all widgets inside this child frame will abide by this spacing
for widget in delete_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#Raffle admin childframe    
raffle_box = tkinter.LabelFrame(frame2, text="user Info")
raffle_box.grid(row=1, column=0, padx=20, pady=20)

#label and button for pulling the raffle numbers and attached names
raffle_label = tkinter.Label(raffle_box, text="Pull raffle list")
raffle_label.grid(row=0, column=0)
raffle_button = tkinter.Button(raffle_box, text="pull list", command= raffle_pull)
raffle_button.grid(row=0, column=1)

#all widgets inside this child frame will abide by this spacing
for widget in raffle_box.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#button to execute the close window command
close_button = tkinter.Button(frame2, text="close", command=delete_window.destroy)
close_button.grid(row=2, column=0, padx=10, pady=5)



#window is put inro a loop at the start this signifies the completion of the code in this line
window.mainloop()