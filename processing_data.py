import csv # Imports CSV library

def process_data(filename): # Defines data processing function with filename variable
    try:
        with open(filename, 'r') as file: # Opens the file
            list_1 = [] # Creates 3 lists for each variable
            list_2 = []
            list_3 = []
            reader = csv.reader(file)
            next(reader, None) # Skips header
            for row in reader:
                try:
                    list_1.append(float(row[1])) # For each row, adds each data point to the appropriate list and converts to float
                    list_2.append(float(row[2]))
                    list_3.append(float(row[3]))
                except ValueError: # Skips whole row if data cannot be converted
                    pass
            sorted_list_1, sorted_list_2, sorted_list_3 = zip(*sorted(zip(list_1, list_2, list_3))) # Properly sorts the lists and returns them
            list_1, list_2, list_3 = list(sorted_list_1), list(sorted_list_2), list(sorted_list_3)
            return list_1, list_2, list_3
    except FileNotFoundError:
        return "The file", "does not", "exist."

depth, temp, salinity = process_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv') # Assigns proper variable names to list and prints them