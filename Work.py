import csv
with open('events.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row['EventID'], row['EventName'], row['Category'], row['Date'],row['Time'], row['Location'], row['Capacity'], row['AvailableSpaces'], row['Fee'], row['Organiser'], row['Description'])

print(row)
