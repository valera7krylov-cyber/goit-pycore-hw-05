# Decorator for handling user input errors
def input_error(func):

    # Wrapper function for decorated functions
    def inner(*args, **kwargs):

        try:

            # Execute decorated function
            return func(*args, **kwargs)

        # Handle incorrect number of values
        except ValueError:

            return "Give me name and phone number"

        # Handle missing arguments
        except IndexError:

            return "Enter the argument for the command"

        # Handle missing contact in dictionary
        except KeyError:

            return "Contact not found"

    return inner


# Parse user input into command and arguments
def parse_input(user_input):

    # Split user input into command and arguments
    cmd, *args = user_input.split()

    # Convert command to lowercase
    cmd = cmd.strip().lower()

    # Return command and arguments
    return cmd, *args


# Add decorator for error handling
@input_error
def add_contact(args, contacts):

    # Unpack name and phone number from arguments
    name, phone = args

    # Add contact to dictionary
    contacts[name] = phone

    return "Contact added."


# Add decorator for error handling
@input_error
def show_phone(args, contacts):

    # Get contact name from arguments
    name = args[0]

    # Return contact phone number
    return contacts[name]


# Show all saved contacts
def show_all(contacts):

    # Create empty string for contacts
    result = ""

    # Check if contacts dictionary is empty
    if not contacts:

        return "No contacts found"

    # Iterate through all contacts
    for name, phone in contacts.items():

        # Add formatted contact to result string
        result += f"{name}: {phone}\n"

    return result


# Add decorator for error handling
@input_error
def change(args, contacts):

    # Unpack name and new phone number
    name, phone = args

    # Check if contact exists
    contacts[name]

    # Update phone number
    contacts[name] = phone

    return "Contact updated."


# Main bot function
def main():

    # Dictionary for storing contacts
    contacts = {}

    print("Welcome to the assistant bot")

    # Main program loop
    while True:

        # Get user input and remove extra spaces
        user_input = input("Enter a command: ").strip()

        # Handle empty input
        if not user_input:

            print("Invalid command")

            continue

        # Parse command and arguments
        command, *args = parse_input(user_input)

        # Exit program
        if command in ["close", "exit"]:

            print("Good bye")

            break

        # Add new contact
        elif command == "add":

            print(add_contact(args, contacts))

        # Greeting command
        elif command == "hello":

            print("How can I help you?")

        # Show phone number
        elif command == "phone":

            print(show_phone(args, contacts))

        # Show all contacts
        elif command == "all":

            print(show_all(contacts))

        # Change existing contact
        elif command == "change":

            print(change(args, contacts))

        # Handle invalid commands
        else:

            print("Invalid command.")


# Run program only if file is executed directly
if __name__ == "__main__":

    main()