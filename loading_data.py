import csv

def load_data(filename): # Function for data loading
    rows = []
    try:
        with open(filename, 'r', encoding="cp1252") as file: # Opens and reads csv file
            reader = csv.reader(file)

            for row in reader: # Prints every row in the file
                rows.append(row)
    except FileNotFoundError:
        print("The file does not exist.")

    return []

message = load_data('readable_data.csv')
print(message) # Shares message