import csv

with open("scenario_dimensions-v2.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter = ' ')
    for row in data:
        print(' '.join(row))