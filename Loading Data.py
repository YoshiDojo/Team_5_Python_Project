import csv

row = -1

def load_data(filename):
    global row
    file = open(filename, 'r')
    reader = list(csv.reader(file))
    row += 1
    return reader[row]

for i in range(63):
    data = load_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv')
    print(data)