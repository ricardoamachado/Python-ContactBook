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
        self.contacts.append(contact)

    def __str__(self):
        return "\n".join(str(contact) for contact in self.contacts)
    def read_from_txt(self, filename):
        try:
            with open(filename, 'r') as file:
                content = file.readlines()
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
            with open(filename, 'r') as file:
                contacts_data = json.load(file)
                for contact_data in contacts_data:
                    contact = Contact(contact_data['name'], contact_data['email'], contact_data['phone'])
                    self.add_contact(contact)
        except FileNotFoundError:
            print(f"File {filename} not found.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from file {filename}.")
        except Exception as e:
            print(f"An error occurred: {e}")
    def write_to_json(self, filename):
        try:
            with open (filename, 'w') as file:
                json.dump([contact.__dict__ for contact in self.contacts], file, indent=4)
        except Exception as e:
            print(f"An error occurred while writing to JSON: {e}")
    def write_to_txt(self, filename):
        try:
            with open(filename, 'w') as file:
                for contact in self.contacts:
                    file.write(f"{contact.name} {contact.email} {contact.phone}\n")
        except Exception as e:
            print(f"An error occurred while writing to TXT: {e}")



def main():
    contact_book  = ContactBook()
    contact_book.read_from_json("contacts.json")
    contact_book.add_contact(Contact("Luis Silva", "luis.silva@example.com", "123-456-7890"))
    print("Contacts in the contact book:")
    print(contact_book)
    contact_book.write_to_json("contacts.json")
    contact_book.write_to_txt("contacts.txt")
    print("Contacts written to contacts.json")


if __name__ == "__main__":
    main()
