import Work  # importing the work module that reads and prints the exel file

def display_event(event):
    print(f"Event ID: {event.event_id}")
    print(f"Name: {event.name}")
    print(f"Category: {event.category}")
    print(f"Date: {event.date}")
    print(f"Time: {event.time}")
    print(f"Location: {event.location}")
    print(f"Capacity: {event.capacity}")
    print(f"Available Spaces: {event.available}")
    print(f"Fee: ${event.fee:.2f}")
    print(f"Organiser: {event.organiser}")
    print(f"Description: {event.description}")
    print("-" * 40)


def filter_events(events, category=None, organiser=None, date=None):  #filters by the category, organiser and date of the event
    filtered = []
    for event in events.values():
        if category and event.category.lower() != category.lower():
            continue
        if organiser and event.organiser.lower() != organiser.lower():
            continue
        if date and event.date != date:
            continue
        filtered.append(event)
    return filtered


def main():  #uses the user imputs to filter the events and display them, also allows the user to book an event if they want to
    print("=== Event Menu ===")
    while True:
        choice = input("Do you want to view events? (y/n): ").strip().lower()
        if choice in {"y", "n"}:
            break
        print("Please enter 'y' or 'n'.")

    if choice != "y":
        print("No events displayed.")
        return

    category = input(
        "What category of events do you want to view? "
        "(Academic, Sports, Career, Social, Workshop) or press Enter for all: "
    ).strip()
    organiser = input(
        "What organiser do you want to view? or press Enter for all: "
    ).strip()
    date = input("What date do you want to view? (dd/mm/yyyy) or press Enter for all: ").strip()

    events = Work.load_events()
    filtered_events = filter_events(events, category=category or None, organiser=organiser or None, date=date or None)

    if not filtered_events:
        print("No matching events found.")
        return

    for event in filtered_events:
        display_event(event)

        while True: #asks user if they are sure and displays how many spaces left in event
            book_choice = input(f"Do you want to book '{event.name}'? (y/n): ").strip().lower()
            if book_choice in {"y", "n"}:
                break
            print("Please enter 'y' or 'n'.")

        if book_choice == "y":
            if event.available > 0:
                print(f"Booking successful for {event.name}.")
                event.available -= 1
                print(f"Spaces left: {event.available}")
            else:
                print(f"Sorry, {event.name} is fully booked.")


if __name__ == "__main__":
    main()

