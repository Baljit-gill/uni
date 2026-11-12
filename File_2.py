import Work

print('menu')
print("options: ")
choice= ("Do you want to view events? (y/n)")
print("choice")
print("what cataegory of events do you want to view? (Academic,sports,Career,Social,Workshop)")
print("what Organizer of events do you want to view? (Student Union, Sports Union, School of science,Computing Society,Careers team,Computing Department,Photography Club, Film Society,International Office,English Society,Debating Society,Business School,Design Society,Library Services,Volenteering Team,Robotics Society)")
print("what date of events do you want to view? (dd/mm/yyyy)")

if choice.lower() == 'y':
    events = Work.load_events()
    for event_id, event in events.items():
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

def filter_events(events, category=None, organiser=None, date=None):
    filtered = []
    for event in events.values():
        if category and event.category != category:
            continue
        if organiser and event.organiser != organiser:
            continue
        if date and event.date != date:
            continue
        filtered.append(event)
    return filtered

