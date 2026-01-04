
#функція для створення інформації про контактні дані користувача
def add_contact(args, contacts):
    try:
        name, phone = args
        contacts[name] = phone
        return "Contact added."
    except ValueError:
        return "Usage: add [name] [phone]"

#функція для внесення змін в дані користувача

def change_contact(args, contacts):
    try:
        name, phone = args
        if name not in contacts:
            return "Contact not found."
        contacts[name] = phone
        return "Contact updated."
    except ValueError:
        return "Usage: change [name] [new phone]"

#функція для відображення номер телефону користувача

def show_phone(args, contacts):
    try:
        name = args[0]
        return contacts[name]
    except (IndexError, KeyError):
        return "Contact not found."

#функція для відображення всієї інформації про користувача

def show_all(contacts):
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())

#функція для парсингу

def main():
    contacts = {}

    while True:
        user_input = input()
        command, *args = user_input.split()
        command = command.lower()
        if command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        elif command in ("close", "exit"):
            print("Good bye!")
            break
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()