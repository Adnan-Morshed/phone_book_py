# Phone Book Application

A Python-based phone book application that allows users to manage their contacts efficiently. The application supports adding, searching, updating, and deleting contacts, with the ability to save and load contacts from Excel files.

## Features

- **Add Contact**: Add new contacts with name, phone number, and email
- **Display All Contacts**: View all stored contacts in the phonebook
- **Search Contact**: Search for a specific contact by name
- **Update Contact**: Modify phone number and/or email of existing contacts
- **Delete Contact**: Remove contacts from the phonebook
- **Save to Excel**: Export all contacts to an Excel file (.xlsx format)
- **Load from Excel**: Automatically load contacts from an Excel file on startup
- **Interactive Menu**: User-friendly command-line menu interface

## Requirements

- Python 3.7+
- pandas
- openpyxl

## Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```
   cd phone_book_py
   ```
3. Install required dependencies:
   ```
   pip install pandas openpyxl
   ```

## Usage

Run the application:
```
python phone_book.py
```

### Menu Options

```
--- Phone Book Menu ---
1. Add Contact          - Add a new contact to the phonebook
2. Display All Contacts - View all contacts
3. Search Contact       - Search for a specific contact
4. Update Contact       - Modify existing contact details
5. Delete Contact       - Remove a contact
6. Save to Excel        - Export contacts to an Excel file
7. Exit                 - Close the application
```

### Example Workflow

1. **Adding a Contact:**
   - Select option 1
   - Enter name, phone number, and email
   - Contact is saved to memory

2. **Saving Contacts:**
   - Select option 6
   - Enter filename (default: `contacts.xlsx`)
   - Contacts are exported to Excel

3. **Loading Contacts:**
   - When the app starts, it automatically loads from `contacts.xlsx` if it exists
   - Previously saved contacts are available immediately

## File Structure

```
phone_book_py/
├── phone_book.py       # Main application file
├── README.md           # This file
└── contacts.xlsx       # Contacts database (created after first save)
```

## Architecture

### Classes

**Contact (Abstract Base Class)**
- Base class for all contact types
- Attributes: phone_number, email
- Abstract method: display_details()

**Person (Inherits from Contact)**
- Concrete implementation of Contact
- Implements display_details() method
- Stores phone number and email

**Phonebook**
- Main class managing contact operations
- Methods:
  - `add_contact(name, contact)`: Add a new contact
  - `display_all_contacts()`: Show all contacts
  - `search_contact(name)`: Find a contact by name
  - `update_contact(name, new_phone_number, email)`: Update contact info
  - `delete_contact(name)`: Remove a contact
  - `save_contacts_to_excel(filename)`: Export to Excel
  - `load_contacts_from_excel(filename)`: Import from Excel

## Data Storage

Contacts are stored in memory as a dictionary during runtime. When saved to Excel, the data is formatted as:

| Name | Phone Number | Email |
|------|--------------|-------|
| John Doe | 555-1234 | john@example.com |
| Jane Smith | 555-5678 | jane@example.com |

## Notes

- Contacts are stored in memory and will be lost if not saved to Excel
- The application automatically attempts to load `contacts.xlsx` on startup
- Empty fields are not required when updating contacts (press Enter to skip)
- Contact names are case-sensitive in searches

## License

This project is open source and available for personal and educational use.

## Support

For issues or suggestions, please refer to the source code or modify as needed for your use case.
