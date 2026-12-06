
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import seaborn as sns
import pandas as pd

def model_data(data):
    # Apply a linear regression and a polynomial regression.

    # Linear regression: Temperature vs. Salinity
    X = data[["Salinity(ppt)"]]
    y = data["Temp (°C)"]

    if len(X) != len(y):
        print("Error: Mismatched dimensions.")
        return None

    linear_model = LinearRegression()
    linear_model.fit(X, y)

    linear_score = linear_model.score(X, y)

    # Polynomial regression: Temperature vs. Depth
    X = data[["Depth(m)"]]

    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X)

    if len(X_poly) != len(y):
        print("Error: Mismatched dimensions.")
        return None

    poly_model = LinearRegression()
    poly_model.fit(X_poly, y)

    poly_score = poly_model.score(X_poly, y)

    print("Linear Regression Model Score:", round(linear_score, 3))
    print("Polynomial Regression Model Score:", round(poly_score, 3))

    # Predict the temperature at a specific salinity value
    salinity_input = pd.DataFrame({"Salinity(ppt)": [27.5]})
    linear_prediction = linear_model.predict(salinity_input)

    # Predict the temperature at a specific depth value
    depth_input = pd.DataFrame({"Depth(m)": [520]})
    depth_input_poly = poly.transform(depth_input)
    poly_prediction = poly_model.predict(depth_input_poly)

    print("Predicted temperature at 27.5 ppt salinity:",
          round(linear_prediction[0], 2), "°C")

    print("Predicted temperature at 520 m depth:",
          round(poly_prediction[0], 2), "°C")

    return linear_model, poly_model, poly


def plot_data(data, linear_model, poly_model, poly_features):
    # Create the required figures(graphs)

    # Debugging checks
    if data.empty:
        print("Error: No data available for plotting.")
        return

    if data[["Salinity(ppt)", "Depth(m)", "Temp (°C)"]].isnull().any().any():
        print("Error: Missing values found.")
        return

    # Scatter plot: Temperature vs. Salinity
    salinity_sorted = data.sort_values("Salinity(ppt)")
    X = salinity_sorted[["Salinity(ppt)"]]
    predictions = linear_model.predict(X)

    if len(X) != len(predictions):
        print("Error: Mismatched dimensions in scatter plot.")
        return

    plt.figure(figsize=(10, 10))
    plt.scatter(data["Salinity(ppt)"], data["Temp (°C)"])

    plt.plot(X, predictions, color="pink", label="Linear Regression")

    plt.xlabel("Salinity (ppt)")
    plt.ylabel("Temperature (°C)")
    plt.title("Temperature vs Salinity")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Line plot: Temperature vs. Depth
    data_sorted = data.sort_values("Depth(m)")
    X = data_sorted[["Depth(m)"]]
    X_poly = poly_features.transform(X)
    predictions = poly_model.predict(X_poly)

    if len(X_poly) != len(predictions):
        print("Error: Mismatched dimensions in line plot.")
        return

    plt.figure(figsize=(10, 10))

    plt.plot(data_sorted["Depth(m)"], data_sorted["Temp (°C)"],
             label="Actual Data")

    plt.plot(data_sorted["Depth(m)"], predictions,
             color="pink", label="Polynomial Regression")

    plt.xlabel("Depth (m)")
    plt.ylabel("Temperature (°C)")
    plt.title("Temperature vs Depth")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Density plot: Temperature distribution
    plt.figure(figsize=(10, 10))

    sns.kdeplot(data=data, x="Temp (°C)", fill=True)

    plt.xlabel("Temperature (°C)")
    plt.ylabel("Density")
    plt.title("Temperature Distribution")
    plt.grid(True)
    plt.show()









