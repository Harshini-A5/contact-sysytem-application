#using classes
class Addcontact:
    contacts = {}  # Shared dict: name -> {'mobile': ..., 'email': ...}
    
    def contact1(self):
        self.name = input("Enter name: ")
        self.mobileno = int(input("Enter mobile number of 10 digits: "))
        self.email = input("Enter email: ")
        # APPEND TO DICT THIS WAY:
        Addcontact.contacts[self.name] = {'mobile': self.mobileno, 'email': self.email}
        print("Contact added!")

class Updatecontact(Addcontact):
    def contact2(self):
        namec = input("Enter name for verification: ")
        if namec in Addcontact.contacts:  # Check in dict
            self.newmobileno = int(input("Enter new mobile number: "))
            Addcontact.contacts[namec]['mobile'] = self.newmobileno  # Update nested
            print("Updated mobile: ", self.newmobileno)
            print("Contact updated!")

class Listofcontact(Addcontact):
    def contact3(self):
        if not Addcontact.contacts:
            print("No contacts.")
            return
        print("Contacts:")
        for name, details in Addcontact.contacts.items():  # Loop dict
            print(f"Name: {name},\n Mobile: {details['mobile']},\n Email: {details['email']}")
class Deletecontact():
    def __init__(self):
        namec = input("Enter name to delete: ")
        if namec in Addcontact.contacts:
            del Addcontact.contacts[namec]
            print("Deleted.")
        else:
            print("Not found.")
        

def main():
    print("      Contact based system          ")
    while True:
        print("1. Add contact\n2. Update contact\n3. List of contacts\n4. Delete contact\n5. Exit")
        ch = int(input("Choose an option: "))
        
        if ch == 1:
            a = Addcontact()
            a.contact1()
            print(a.name, a.mobileno, a.email)
        elif ch == 2:
            b = Updatecontact()
            b.contact2()
        elif ch == 3:
            c = Listofcontact()
            c.contact3()
        elif ch == 4:
            ''' namec = input("Enter name to delete: ")
            if namec in Addcontact.contacts:
                del Addcontact.contacts[namec]
                print("Deleted.")
            else:
                print("Not found.")'''
            Deletecontact()
            
        elif ch == 5:
            break

if __name__ == "__main__":
    main()






#using functions
'''contacts = []
def add_contact():
    name = input("Enter name: ")
    mobile = input("Enter mobile number: ")
    email = input("Enter email: ")
    contacts.append([name, mobile, email])
    print("Contact added successfully!\n")
def update_contact():
    name = input("Enter name to update: ")    
    for contact in contacts:
        if contact[0] == name:
            print("Old mobile number:", contact[1])
            new_mobile = input("Enter new mobile number: ")
            contact[1] = new_mobile
            print("Contact updated!\n")
            return    
    print("Contact not found!\n")
def list_contacts():
    if len(contacts) == 0:
        print("No contacts available!\n")
    else:
        print("\nContact List:")
        for contact in contacts:
            print("Name:", contact[0])
            print("Mobile:", contact[1])
            print("Email:", contact[2])
            print("-" * 20)
def delete_contact():
    name = input("Enter name to delete: ")   
    for contact in contacts:
        if contact[0] == name:
            contacts.remove(contact)
            print("Contact deleted successfully!\n")
            return    
    print("Contact not found!\n")
while True:
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. List Contacts")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        add_contact()
    elif choice == '2':
        update_contact()
    elif choice == '3':
        list_contacts()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")'''
