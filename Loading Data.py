import csv

def load_data(filename):
    file = open(filename, 'r')
    reader = csv.reader(file)
    for row in reader:
        print(row)
    return "The data has been read."

message = load_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv')
print(message)