import datetime
import random



#the input for the name
name = input("what is your full name?")


#
receipt_num = random.randint(1000, 9999)
print(f"your reciept number is: {receipt_num}" )

item_name = ["option A", "Option B", "Option C", "Option D"]
print("Please Choose An Item:")
for i, option in enumerate(item_name):
    print(f"{i+1}. {item_name}")
while True:
    try:
        choice = int(input("enter the number of your choice: "))
        if 1 <= choice <= len(item_name):
            selected_item = item_name[choice - 1]
            print(f"You selected: {selected_item}")
            break
        else:
            print("invalid choice. Please enter a number within teh list.")
    except ValueError:
        print("Invalid input. Please enter a number")


date = datetime.date.today()
print(date)




