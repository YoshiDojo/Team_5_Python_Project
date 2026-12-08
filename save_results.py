import csv
#Saving modified data
def save_results(model, filename):
    with open(filename, 'w', newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Sample","Depth(m)","Temp(°C)","Salinity(ppt)"]) #adding headers
        num_rows = len(model[0])
        for x in range(num_rows):# converting rows to colums
            writer.writerow([x+1, model[0][x], model[1][x], model[2][x]])

