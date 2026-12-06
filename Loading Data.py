import csv # CSV Library import

def load_data(filename): # Function for data loading
    try:
        with open(filename, 'r') as file: # Opens and reads csv file
            reader = csv.reader(file)
            for row in reader: # Prints every row in the file
                print(row)
            return "The data has been read." # Returns message of completed function
    except FileNotFoundError:
        return "The file does not exist." # Returns error message if file doesn't exist

message = load_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv')
print(message)