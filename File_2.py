import difflib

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

def is_match(user_value, event_value, cutoff=0.7):
    """True if the two strings are the same, one contains the other, or they're very similar."""
    user_value = user_value.lower().strip()
    event_value = event_value.lower().strip()
    if user_value in event_value:  # partial typing, e.g. "acad" or "union"
        return True
    return difflib.SequenceMatcher(None, user_value, event_value).ratio() >= cutoff

def filter_events(events, category=None, organiser=None, date=None): #filtres the events by comparing the user imput to the data
    filtered = []
    for event in events.values():
        if category and not is_match(category, event.category):
            continue
        if organiser and not is_match(organiser, event.organiser):
            continue
        if date and event.date != date:
            continue
        filtered.append(event)
    return filtered


def ask_yes_no(prompt):  # keeps asking until the user types y or n
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "n"}:
            return answer == "y"
        print("Please enter 'y' or 'n'.")


def choose_event(events): #asks user to enter event ID
    while True:
        event_id = input("Enter the Event ID you want to book: ").strip().lower()
        for event in events:
            if event.event_id.lower() == event_id:
                return event
        print("Please enter an Event ID from the list.")


def ask_booking_quantity(event): #asks how many books the user wants
    while True:
        try:
            quantity = int(input(
                f"How many spaces do you want to book for '{event.name}'? "
            ).strip())
        except ValueError:
            print("Please enter a whole number.")
            continue

        if quantity <= 0:
            print("Please enter a number greater than 0.")
        elif quantity > event.available:
            print(f"Only {event.available} spaces are available.")
        else:
            return quantity


def get_filtered_events(events):  #asks questions to filtre the data
    if ask_yes_no("Do you know the Event ID? (y/n): "):
        return [choose_event(events.values())]

    category = input(
        "What category of events do you want to view? "
        "(Academic, Sports, Career, Social, Workshop) or press Enter for all: "
    ).strip()
    filtered_events = filter_events(events, category=category or None)
    if not filtered_events:
        print("No matching events found.")
        return []
    print("Matching events:")
    for event in filtered_events:
        display_event(event)

    organiser = input(
        "What organiser do you want to view? or press Enter for all: "
    ).strip()
    filtered_events = filter_events(
        events,
        category=category or None,
        organiser=organiser or None,
    )
    if not filtered_events:
        print("No matching events found.")
        return []
    print("Matching events:")
    for event in filtered_events:
        display_event(event)

    date = input("What date do you want to view? (dd/mm/yyyy) or press Enter for all: ").strip()
    filtered_events = filter_events(
        events,
        category=category or None,
        organiser=organiser or None,
        date=date or None,
    )
    if not filtered_events:
        print("No matching events found.")
    return filtered_events


def main():  # uses the user inputs to filter the events, display them and book them
    print("=== Event Menu ===")

    if not ask_yes_no("Do you want to view events? (y/n): "):
        print("No events displayed.")
        return

    import Work  # importing the work module that reads the events file

    events = Work.load_events()
    filtered_events = get_filtered_events(events)
    if not filtered_events:
        return

    while True:
        available_events = [
            event for event in filtered_events if event.available > 0
        ]
        if not available_events:
            print("No matching events have spaces available.")
            break

        print("Events available to book:")
        for event in available_events:
            display_event(event)

        event = (
            available_events[0]
            if len(available_events) == 1
            else choose_event(available_events)
        )
        quantity = ask_booking_quantity(event)
        event.available -= quantity
        print(f"Booking successful for {quantity} space(s) at {event.name}.")
        print(f"Spaces left: {event.available}")

        if not ask_yes_no("Do you want to book another event? (y/n): "):
            print("Thank you for booking!")
            break

        filtered_events = get_filtered_events(events)
        if not filtered_events:
            break


if __name__ == "__main__":
    main()
