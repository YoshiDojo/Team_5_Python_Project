import csv

def load_data(filename):
    file = open(filename, 'r')
    reader = csv.reader(file)
    return reader