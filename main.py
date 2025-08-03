import json


class Contact:
    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.email} - {self.phone}"


class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact: Contact):
        """Adds a contact to the contact book."""
        if not isinstance(contact, Contact):
            raise ValueError("contact must be an instance of Contact")
        if any(
            c.name == contact.name
            and c.email == contact.email
            and c.phone == contact.phone
            for c in self.contacts
        ):
            print(f"Contact {contact.name} already exists in the contact book.")
            return
        self.contacts.append(contact)

    def __str__(self):
        return "\n".join(str(contact) for contact in self.contacts)

    def read_from_txt(self, filename):
        """Reads contacts from a text file and adds them to the contact book.
        Each line in the file follows the format: FirstName LastName Email PhoneNumber"""
        try:
            with open(filename, "r") as file:
                content: list[str] = file.readlines()
                for line in content:
                    parts = line.strip().split()
                    if len(parts) == 4:
                        first_name, last_name, email, phone = parts
                        contact = Contact(first_name + " " + last_name, email, phone)
                        self.add_contact(contact)
                    else:
                        print(f"Skipping malformed line: {line.strip()}")
        except FileNotFoundError:
            print(f"File {filename} not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def read_from_json(self, filename):
        try:
            with open(filename, "r") as file:
                contacts_data: list[dict] = json.load(file)
                for contact_data in contacts_data:
                    contact = Contact(
                        contact_data["name"],
                        contact_data["email"],
                        contact_data["phone"],
                    )
                    self.add_contact(contact)
        except FileNotFoundError:
            print(f"File {filename} not found.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from file {filename}.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def write_to_json(self, filename):
        try:
            with open(filename, "w") as file:
                json.dump(
                    [contact.__dict__ for contact in self.contacts], file, indent=4
                )
        except Exception as e:
            print(f"An error occurred while writing to JSON: {e}")

    def write_to_txt(self, filename):
        try:
            with open(filename, "w") as file:
                for contact in self.contacts:
                    file.write(f"{contact.name} {contact.email} {contact.phone}\n")
        except Exception as e:
            print(f"An error occurred while writing to TXT: {e}")

    def remove_contact(self, name):
        """Removes a contact by name from the contact book."""
        for contact in self.contacts:
            if contact.name == name:
                self.contacts.remove(contact)
                break
        else:
            print(f"Contact {name} not found in the contact book.")
            return


# TODO: Implement a main function to demonstrate the functionality of the ContactBook class.
def main():
    contact_book = ContactBook()
    contact_book.read_from_json("contacts.json")
    while True:
        print("Contact Book Menu:")
        print("1. Add Contact")
        print("2. Remove Contact")
        print("3. View Contacts")
        print("4. Save and Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter name in format 'FirstName LastName': ")
            if name == "":
                print("Name cannot be empty.")
                continue
            if len(name.split()) != 2:
                print("Please enter a valid name with first and last name.")
                continue
            email = input("Enter email: ")
            if email == "":
                print("Email cannot be empty.")
                continue
            if "@" not in email:
                print("Please enter a valid email address.")
                continue
            phone = input("Enter phone: ")
            if phone == "":
                print("Phone cannot be empty.")
                continue
            contact = Contact(name, email, phone)
            contact_book.add_contact(contact)
        elif choice == "2":
            name = input("Enter name of the contact to remove: ")
            if name == "":
                print("Name cannot be empty.")
                continue
            if len(name.split()) != 2:
                print("Please enter a valid name with first and last name.")
                continue
            contact_book.remove_contact(name)
        elif choice == "3":
            print("Contacts in the contact book:")
            print(contact_book)
        elif choice == "4":
            contact_book.write_to_json("contacts.json")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
