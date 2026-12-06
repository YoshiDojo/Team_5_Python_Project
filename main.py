
from save_results import save_results
from loading_data import load_data
from processing_data import process_data
from linear_and_polynomial_regression import model_data
from linear_and_polynomial_regression import plot_data

def main():
    filename = 'C:\\Users\\antho\\PycharmProjects\\final_project_data\\readable_data.csv'
    load_data(filename)
    depth, temp, salinity = process_data(filename)
    data = [depth, temp, salinity]
    linear_model, poly_model, poly = model_data(data)
    plot_data(data, linear_model, poly_model, poly)
    save_results(data, "saved_results.csv")

main()