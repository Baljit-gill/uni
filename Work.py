import csv, json

class Event:
    def __init__(self, row):
        self.event_id = row["EventID"]
        self.name = row["EventName"]
        self.category = row["Category"]
        self.date = row["Date"]
        self.time = row["Time"]
        self.location = row["Location"]
        self.capacity = int(row["Capacity"])
        self.available = int(row["AvailableSpaces"])
        self.fee = float(row["Fee"])
        self.organiser = row["Organiser"]
        self.description = row["Description"]

    def is_full(self):
        return self.available <= 0

    def reserve(self):
        if self.is_full():
            raise ValueError("Event is full")
        self.available -= 1

def load_events(path="events.csv"):
    events = {}
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                events[row["EventID"]] = Event(row)
    except FileNotFoundError:
        print("events.csv not found.")
    return events


with open('events.csv','r') as file:
    content = file.read()
    print(content)


with open('events.csv','r') as file:
    content = file.read()
    print(content)