# add events
Events=[]
def add_event():
    while True:
        name=input("Enter Event name: ")
        Date=input("Enter Event date: ")
        place=input("Enter Event place: ")
        Event={
            "name":name,
            "Date":Date,
            "place":place

        }
        Events.append(Event)
        another=input("Do you want to add another event? (yes/no): ")
        if another.lower()=="no":
            break

# show events

def show_events():
    for i in Events:
        print(i)

#Delete events
def del_event():
    while True:
        name=input("Enter Event name: ")
        for i in Events:
            if i["name"]==name:
                Events.remove(i)
                print("Event removed")
                break
        another = input("Do you want to delete another event? (yes/no): ")
        if another.lower() == "no":
            break

#Edit Events
def edit_event():
    while True:
        name=input("Enter Event name: ")
        found=False
        for i in Events:
            if i["name"]==name:
                found=True
                print(f"Name: {i['name']}, Date: {i['Date']}, Place: {i['place']}")
                edit=input("What do you want to edit?(name/date/place): ").lower()
                if edit=="name":
                    new_name=input("Enter new name: ")
                    i["name"] = new_name
                elif edit == "date":
                    new_Date = input("Enter new Date: ")
                    i["Date"] = new_Date
                elif edit == "place":
                    new_place = input("Enter new place: ")
                    i["place"] = new_place
                else:
                    print("Enter a valid option.")
                break
        another = input("Do you want to Edit another event? (yes/no): ")
        if another.lower() == "no":
            break
#search for event
def serch_event():
    while True:
        name=input("Enter Event name: ")
        found=False
        for i in Events:
            if i["name"]==name:
                print(i)
                found=True
                break
        if not found:
            print("Event not found.")
        another = input("Do you want to search another event? (yes/no): ")
        if another.lower() == "no":
            break

user_name=input("Enter your name: ")
print("Hello",user_name,"!")
while True:
    choose=input("Please choose number of what do you wan to do: (1-add event"
             " 2-show events"
             " 3-delete event"
             " 4-edit event"
            "5-search event): ")


    if choose=="1":
        add_event()
    elif choose=="2":
        show_events()
    elif choose=="3":
        del_event()
    elif choose=="4":
        edit_event()
    elif choose=="5":
        serch_event()
    else:
        print("Enter a valid option.")
    another=input("Do you want to Do another options? (yes/no): ")
    if another.lower()=="no":
        break
    elif another.lower() == "yes":
        continue
print("Thanks for using our program ",user_name,",\n Have a nice day!")