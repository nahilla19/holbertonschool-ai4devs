"""Display a short greeting for each guest."""


def greet_guests(guests):
    greeting = "Hello"
    for guest in guests:
        message = f"{greeting}, {guest}!"
        print(message)


def main():
    guests = []
    guests.append("Maya")
    guests.append("Leo")
    if guests:
        greet_guests(guests)


if __name__ == "__main__":
    main()
