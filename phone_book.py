from abc import ABC, abstractmethod  # Importing necessary modules
import pandas as pd

class Contact(ABC):  # Define abstract base class Contact
    def __init__(self, phone_number, email):  # Initialize Contact with phone_number and email
        self.phone_number = phone_number
        self.email = email

    @abstractmethod
    def display_details(self):  # Abstract method for displaying contact details
        pass

class Person(Contact):  # Define Person class inheriting from Contact
    def __init__(self, phone_number, email):  # Initialize Person with phone_number and email
        super().__init__(phone_number, email)  # Call the initializer of the parent class

    def display_details(self):  # Override display_details method
        print("Phone Number:", self.phone_number)
        print("Email:", self.email)

class Phonebook:  # Define Phonebook class
    def __init__(self):  # Initialize Phonebook
        self.contact_list = {}  # Initialize an empty contact list dictionary

    def add_contact(self, name, contact):  # Method to add a contact to the phonebook
        self.contact_list[name] = contact

    def display_all_contacts(self):  # Method to display all contacts in the phonebook
        if not self.contact_list:  # Check if the contact list is empty
            print("No contacts to display.")
        else:
            index = 0
            for name, contact in self.contact_list.items():
                print(f"Contact {index + 1}:")
                print(f'Name: {name}')
                contact.display_details()
                print()
                index += 1

    def update_contact(self, name, new_phone_number=None, email=None):  # Method to update a contact
        if name in self.contact_list:  # Check if the contact exists
            if new_phone_number:  # Update phone number if provided
                self.contact_list[name].phone_number = new_phone_number
            if email:  # Update email if provided
                self.contact_list[name].email = email
            print("Contact updated successfully!")
        else:
            print("Contact not found!")

    def delete_contact(self, name):  # Method to delete a contact
        if name in self.contact_list:  # Check if the contact exists
            del self.contact_list[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    def search_contact(self, name):  # Method to search for a contact
        if name in self.contact_list:  # Check if the contact exists
            print(f'Name: {name}')
            self.contact_list[name].display_details()
            print()
        else:
            print("Contact not found!")

    def save_contacts_to_excel(self, filename):  # Method to save contacts to an Excel file
        data = []
        for name, contact in self.contact_list.items():
            contact_data = {
                'Name': name,
                'Phone Number': contact.phone_number,
                'Email': contact.email
            }
            data.append(contact_data)
        df = pd.DataFrame(data)
        df.to_excel(filename, index=False)
        print("Contacts saved to", filename)

    def load_contacts_from_excel(self, filename):  # Method to load contacts from an Excel file
        try:
            df = pd.read_excel(filename)
            for _, row in df.iterrows():
                name = row['Name']
                phone_number = row['Phone Number']
                email = row['Email']
                person_contact = Person(phone_number, email)
                self.add_contact(name, person_contact)
            print("Contacts loaded from", filename)
        except FileNotFoundError:
            print("File not found. No contacts loaded.")

def menu():  # Main menu function
    phonebook = Phonebook()  # Create an instance of the Phonebook class

    # Load contacts from Excel file (if it exists)
    phonebook.load_contacts_from_excel('contacts.xlsx')
    
    while True:
        print("\n--- Phone Book Menu ---")
        print("1. Add Contact")
        print("2. Display All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Save to Excel")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            email = input("Enter email: ")
            contact = Person(phone, email)
            phonebook.add_contact(name, contact)
            print(f"Contact '{name}' added successfully!")
            
        elif choice == '2':
            phonebook.display_all_contacts()
            
        elif choice == '3':
            name = input("Enter name to search: ")
            phonebook.search_contact(name)
            
        elif choice == '4':
            name = input("Enter name to update: ")
            phone = input("Enter new phone number (or press Enter to skip): ")
            email = input("Enter new email (or press Enter to skip): ")
            new_phone = phone if phone else None
            new_email = email if email else None
            phonebook.update_contact(name, new_phone, new_email)
            
        elif choice == '5':
            name = input("Enter name to delete: ")
            phonebook.delete_contact(name)
            
        elif choice == '6':
            filename = input("Enter filename to save (default: contacts.xlsx): ")
            filename = filename if filename else "contacts.xlsx"
            phonebook.save_contacts_to_excel(filename)
            
        elif choice == '7':
            print("Exiting Phone Book. Goodbye!")
            break
            
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    menu()