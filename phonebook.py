from os import name
import sys
def init_phonebook():
    rows, cols=int(input("Please enter initial number of contacts: ")),int(input("Please enter initial number of contacts: "))
    phone_book = []
    print(phone_book)
    for i in range(rows):
       print("\nEnter contact %d details in the following order (only):" % (i+1))
       print("NOTE:* indicates mandatory field")
       print("...........................................................")
       temp = []
       for j in range(cols):
           if j == 0:
               temp.append(str(input("Enter Name*: ")))
               if temp[j] == '' or temp[j] == ' ':
                   sys.exit("Name is a mandatory field. Exiting due to blank field...")
                   if j == 1:
                       temp.append(int(input("Enter  Number*: ")))
               if j == 2:
                     temp.append(str(input("Enter Email ID: ")))
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None
               if j == 3:
                     temp.append(str(input("Enter date of birth(dd/mm/yy): "))) 
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None
               if j == 4:
                     temp.append(str(input("Enter category(family/ friends/work/others): ")))
                     if temp[j] == '' or temp[j] == ' ':
                         temp[j] = None
    phone_book.append(temp)
    return phone_book

def menu():
    print("******************************************************************")
    print("\t\t\tSMARTPHONE  DIRECTORY", flush=False) ,

    print("******************************************************************")
    print("\tYou can perform the following operations:")
    print("1. Add new contacts")
    print("2.Remove existing contacts")
    print("3.Delete all contacts")
    print("4. Display all contacts")
    print("5.Search for a contact")
    print("6.exit phonebook")
    choice = int(input("Enter your choice: "))
    return choice
def add_contact(phone_book):
  dip = []
  for i in range(len(phone_book)):
      dip.append(phone_book[0])
      if i==0:
          dip.append(str(input("Enter Name*: ")))
      if i==1:
            dip.append(int(input("Enter  Number*: ")))
      if i==2:
            dip.append(str(input("Enter Email ID: ")))
      if i==3:
            dip.append(str(input("Enter date of birth(dd/mm/yy): "))) 
      if i==4:
            dip.append(str(input("Enter category(family/ friends/work/others): ")))
            phone_book.append(dip)
      return phone_book   
def remove_existing(phone_book):
    query = str(input("Enter the name of the contact to be removed: "))
    temp = 0
    for i in range(len(phone_book)):
        if phone_book[i][0] == query:
            temp += 1
            print(phone_book.pop(i))
            print("Contact", query, "removed successfully.")
            return phone_book
    print("Sorry you have entered an invalid  query.\nPlease recheck and try again later.")
    return phone_book
def delete_all(phone_book):
    return phone_book.clear()
def search_existing(phone_book):
    choice =int(input("Enter the name of the contact to be searched: "))
   