from datetime import datetime




def add():
    addd=input("PLease add you journal entry:")
    with open("journal.txt","a")as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        file.write(f"\n{date}{addd}")
    print("entry saved")

def view():
    with open("journal.txt","r")as file:
        print("your journal entries")
        index=0
        for i in file:
            print(f"{index}.{i}")
            index+=1

while True:
    print("Welcome To the Journal App \n 1. Add Entries \n 2. View Entries \n 3. Exit")

    choice=int(input("What Option Do You Choose?"))

    if choice==1:
        add()

    if choice==2:
        view()

    if choice==3:
        print("goodbye")
        break