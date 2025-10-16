import pandas as pd
import numpy as np
import folium
from folium.plugins import HeatMap
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
import warnings

warnings.filterwarnings('ignore')

print("Step 1: Loading and preparing the 2024 accident data...")

# --- DATA LOADING ---
try:
    df = pd.read_excel('Karnataka_Road_Accidents_2024(1).xlsx')
except FileNotFoundError:
    print("Error: Dataset file not found. Make sure 'Karnataka_Road_Accidents_2024(1).xlsx' is in the same directory.")
    exit()

df.dropna(subset=['Latitude', 'Longitude'], inplace=True)
print("Data loaded successfully.")


# --- GRID CREATION & FEATURE ENGINEERING ---
print("\nStep 2: Creating a geographical grid and analyzing 2024 accident locations...")

grid_size = 0.01
lat_min, lat_max = df['Latitude'].min(), df['Latitude'].max()
lon_min, lon_max = df['Longitude'].min(), df['Longitude'].max()
lat_bins = np.arange(lat_min, lat_max + grid_size, grid_size)
lon_bins = np.arange(lon_min, lon_max + grid_size, grid_size)

df['lat_bin'] = pd.cut(df['Latitude'], bins=lat_bins, labels=lat_bins[:-1])
df['lon_bin'] = pd.cut(df['Longitude'], bins=lon_bins, labels=lon_bins[:-1])

grid_counts = df.groupby(['lat_bin', 'lon_bin']).size().reset_index(name='accident_count')
grid_counts.dropna(inplace=True)

X = grid_counts[['lat_bin', 'lon_bin']].astype(float)
y = grid_counts['accident_count']

print(f"Analyzed {len(grid_counts)} unique accident hotspots from 2024.")


# --- MODEL TRAINING & EVALUATION ---
print("\nStep 3: Training a model and evaluating its accuracy...")

# Split the data into a training set (80%) and a testing set (20%)
# This allows us to test the model on data it hasn't seen before.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize and train the model ONLY on the training data
model = RandomForestRegressor(n_estimators=100, random_state=42, min_samples_leaf=2)
model.fit(X_train, y_train)

# Make predictions on the unseen test data
y_pred = model.predict(X_test)

# Calculate the accuracy metrics
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print("--- Model Performance ---")
print(f"R-squared (R²) Score: {r2:.2f}")
print(f"Mean Absolute Error (MAE): {mae:.2f} accidents")
print("-------------------------")


# --- PREDICTION FOR 2025 ---
print("\nStep 4: Retraining the model on all data and predicting for 2025...")

# Retrain the model on the ENTIRE 2024 dataset to make the best possible prediction for 2025
model.fit(X, y)

# Predict the risk for every grid cell for 2025
predicted_risk = model.predict(X)
prediction_df = X.copy()
prediction_df['predicted_risk_2025'] = predicted_risk
print("Prediction complete.")


# --- VISUALIZATION ---
print("\nStep 5: Generating the predictive heatmap for 2025...")

heat_data_2025 = [
    [row['lat_bin'], row['lon_bin'], row['predicted_risk_2025']]
    for index, row in prediction_df.iterrows()
]

m = folium.Map(location=[15.3173, 75.7139], zoom_start=7, tiles="CartoDB positron")

HeatMap(
    heat_data_2025,
    radius=15,
    blur=10,
    gradient={0.2: 'blue', 0.4: 'green', 0.6: 'yellow', 1: 'red'}
).add_to(m)

output_filename = 'karnataka_predicted_heatmap_2025.html'
m.save(output_filename)

print(f"\nSuccess! Predictive heatmap saved to '{output_filename}'.")