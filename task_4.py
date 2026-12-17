from collections.abc import Callable
from functools import wraps

MESSAGES = {
    "welcome": "Welcome to the assistant bot!",
    "hello": "How can I help you?",
    "goodbye": "Good bye!",
    "prompt": "Enter a command: ",
    "invalid_command": "Invalid command.",
    "contact_added": "Contact added.",
    "contact_updated": "Contact updated.",
    "contact_exists": "Contact already exists. Use 'change' to update the phone.",
    "contact_not_found": "Contact not found.",
    "no_contacts": "No contacts yet. Use 'add <name> <phone>' to add one.",
    "missing_name_and_phone": "Give me name and phone please.",
    "missing_name": "Enter user name.",
}


def parse_input(user_input: str) -> tuple[str, *tuple[str, ...]]:
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args


def normalize_name(name: str) -> str:
    return name.title()


def input_error(func: Callable) -> Callable:
    @wraps(func)
    def inner(*args, **kwargs) -> str:
        try:
            return func(*args, **kwargs)
        except KeyError:
            return MESSAGES["contact_not_found"]
        except IndexError:
            return MESSAGES["missing_name"]
        except ValueError:
            return MESSAGES["missing_name_and_phone"]

    return inner


def greeting(_args: list[str], _contacts: dict[str, str]) -> str:
    return MESSAGES["hello"]


def invalid_command(_args: list[str], _contacts: dict[str, str]) -> str:
    return MESSAGES["invalid_command"]


@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    name, phone = args
    normalized_name = normalize_name(name)

    if normalized_name in contacts:
        return MESSAGES["contact_exists"]

    contacts[normalized_name] = phone
    return MESSAGES["contact_added"]


@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    name, phone = args
    normalized_name = normalize_name(name)

    if normalized_name not in contacts:
        raise KeyError

    contacts[normalized_name] = phone
    return MESSAGES["contact_updated"]


@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    normalized_name = normalize_name(args[0])
    return contacts[normalized_name]


def show_all(_args: list[str], contacts: dict[str, str]) -> str:
    if not contacts:
        return MESSAGES["no_contacts"]

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


COMMANDS = {
    "hello": greeting,
    "add": add_contact,
    "change": change_contact,
    "phone": show_phone,
    "all": show_all,
}


def main() -> None:
    contacts = {}
    print(MESSAGES["welcome"])
    while True:
        try:
            user_input = input(MESSAGES["prompt"])
        except (KeyboardInterrupt, EOFError):
            print(MESSAGES["goodbye"])
            break

        if not user_input.strip():
            print(MESSAGES["invalid_command"])
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print(MESSAGES["goodbye"])
            break

        handler = COMMANDS.get(command, invalid_command)
        print(handler(args, contacts))


if __name__ == "__main__":
    main()
