import csv
#Saving modified data
def save_results(model, filename):
    with open(filename, 'w') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Sample","Depth(m)","Temp(°C)","Salinity(ppt)"]) #adding headers
        writer.writerows(model)

