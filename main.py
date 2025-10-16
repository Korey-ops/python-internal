from datetime import datetime, timedelta
import random



#the input for the name
name = input("what is your full name?")


#
receipt_num = random.randint(1000, 9999)
print(f"your reciept number is: {receipt_num}" )

item_name = {"Balloons": 500, "Table and Chairs": 20, "Bubble Machine": 10, "Birthday sign": 30 }
print("Please Choose An Item: ")
for key in item_name:
    print(f"1.{key}")


choice = int(input("enter the number of your choice: "))
if choice == 1:
        print("You have selected balloons")
        
        amount = int(input("How many balloons would you like to purchase:   "))
        item = choice
        Balloon_Value = item_name.get("Balloons")
        print("There are",Balloon_Value - amount,"Balloons remaining")

        date = datetime.now()
        time_hired = int(input("How many weeks would you liek the items for"))
        return_date = date + timedelta(weeks=time_hired)

        print()
        print()
        print()
        print()

        print("as of", date, "you", name)
        print("have hired",amount, "Balloons")
        print("for", time_hired, "weeks and will have to be returned by", return_date)
        

else:
    if choice == 2 :
        print("You selected: Table and Chairs")
        amount = int(input("How many balloons would you like to purchase:   "))
        item = choice
        Balloon_Value = item_name.get("Balloons")
        print("There are",Balloon_Value - amount,"Balloons remaining")

        date = datetime.now()
        time_hired = int(input("How many weeks would you liek the items for"))
        return_date = date + timedelta(weeks=time_hired)

        print()
        print()
        print()
        print()

        print("as of", date, "you", name)
        print("have hired",amount, "Balloons")
        print("for", time_hired, "weeks and will have to be returned by", return_date)
    else:
        if choice == 3:
            print("You have selected Bubble machine")
            amount = int(input("How many balloons would you like to purchase:   "))
            item = choice
            Balloon_Value = item_name.get("Balloons")
            print("There are",Balloon_Value - amount,"Balloons remaining")

            date = datetime.now()
            time_hired = int(input("How many weeks would you liek the items for"))
            return_date = date + timedelta(weeks=time_hired)

            print()
            print()
            print()
            print()

            print("as of", date, "you", name)
            print("have hired",amount, "Balloons")
            print("for", time_hired, "weeks and will have to be returned by", return_date)
        else:
            if choice == 4:
                print("You have selected Birthday Sign")
                amount = int(input("How many Birthday Signs would you like to Hire: "))
                item = choice
                Sign_Value = item_name.get("Birthday sign")
                if amount > 30:
                    print("Sorry There are only 30 signs for hire")
                else:
                    print("There are",Sign_Value - amount,"signs remaining")

                    date = datetime.now()
                    time_hired = int(input("How many weeks would you like the items for"))
                    return_date = date + timedelta(weeks=time_hired)

                    print()
                    print()
                    print()
                    print()

                    print("as of", date, "you", name)
                    print("have hired",amount, "Signs")
                    print("for", time_hired, "weeks and will have to be returned by", return_date)
            else:
                if choice > 4:
                    print("Invalid input. Please enter a number")
                else:
                    print("invalid choice. Please enter a number within the list.")
                    






