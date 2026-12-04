import csv

def process_data(filename):
    with open(filename, 'r') as file:
        list_1 = []
        list_2 = []
        list_3 = []
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            list_1.append(row[1])
            list_2.append(row[2])
            list_3.append(row[3])
        for i in range(len(list_1)):
            try:
                list_1[i] = float(list_1[i])
                list_2[i] = float(list_2[i])
                list_3[i] = float(list_3[i])
            except ValueError:
                list_1.pop(i)
                list_2.pop(i)
                list_3.pop(i)
        sorted_list_1, sorted_list_2, sorted_list_3 = zip(*sorted(zip(list_1, list_2, list_3)))
        list_1, list_2, list_3 = list(sorted_list_1), list(sorted_list_2), list(sorted_list_3)
        return list_1, list_2, list_3

depth, temp, salinity = process_data('C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv')