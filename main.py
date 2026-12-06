
from save_results import save_results

"""
inport all other functions
"""

def main():
    filename = "readable_data.csv"
    data = load_data(filename)
    processed = process_data(data)
    modeled = model_data(processed)
    plot_data(modeled)
    save_results(modeled, "")