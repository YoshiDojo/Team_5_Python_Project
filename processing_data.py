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
                list_1.append(row[1]) # For each row, adds each data point to the appropriate list
                list_2.append(row[2])
                list_3.append(row[3])
            for i in range(len(list_1)): # Converts all data into float
                try:
                    list_1[i] = float(list_1[i])
                    list_2[i] = float(list_2[i])
                    list_3[i] = float(list_3[i])
                except ValueError:
                    list_1.pop(i) # Deletes all associated points if data can't be converted
                    list_2.pop(i)
                    list_3.pop(i)
            sorted_list_1, sorted_list_2, sorted_list_3 = zip(*sorted(zip(list_1, list_2, list_3))) # Properly sorts the lists and returns them
            list_1, list_2, list_3 = list(sorted_list_1), list(sorted_list_2), list(sorted_list_3)
            return list_1, list_2, list_3
    except FileNotFoundError:
        return "The file", "does not", "exist."

depth, temp, salinity = process_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv') # Assigns proper variable names to list and prints them
print(depth, temp, salinity)