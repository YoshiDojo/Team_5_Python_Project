#Importing functions from other files
from save_results import save_results
from loading_data import load_data
from processing_data import process_data
from linear_and_polynomial_regression import model_data
from linear_and_polynomial_regression import plot_data

#Executing all function
def main():
    filename = 'readable_data.csv'
    load_data(filename)
    depth, temp, salinity = process_data(filename)
    data = [depth, temp, salinity]
    linear_model, poly_model, poly = model_data(data)
    save_results(data, "saved_results.csv")
    plot_data(data, linear_model, poly_model, poly)


main()