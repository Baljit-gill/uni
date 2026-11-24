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

def filter_events(events, category=None, organiser=None, date=None):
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


def main():  # uses the user inputs to filter the events, display them and book them
    print("=== Event Menu ===")

    if not ask_yes_no("Do you want to view events? (y/n): "):
        print("No events displayed.")
        return

    import Work  # importing the work module that reads the events file

    category = input(
        "What category of events do you want to view? "
        "(Academic, Sports, Career, Social, Workshop) or press Enter for all: "
    ).strip()
    organiser = input(
        "What organiser do you want to view? or press Enter for all: "
    ).strip()
    date = input("What date do you want to view? (dd/mm/yyyy) or press Enter for all: ").strip()

    events = Work.load_events()
    filtered_events = filter_events(
        events,
        category=category or None,
        organiser=organiser or None,
        date=date or None,
    )

    if not filtered_events:
        print("No matching events found.")
        return

    for event in filtered_events:
        display_event(event)

        if ask_yes_no(f"Do you want to book '{event.name}'? (y/n): "):
            if event.available > 0:
                event.available -= 1
                print(f"Booking successful for {event.name}.")
                print(f"Spaces left: {event.available}")

                if not ask_yes_no("Do you want to book another event? (y/n): "):
                    print("Thank you for booking!")
                    break
            else:
                print(f"Sorry, {event.name} is fully booked.")


if __name__ == "__main__":
    main()

