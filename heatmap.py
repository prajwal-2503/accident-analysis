import pandas as pd
import folium
from folium.plugins import HeatMap

# Load the dataset (adjust path as needed)
df = pd.read_excel('Karnataka_Road_Accidents_2024.xlsx')

# Sample latitude and longitude columns (replace if named differently)
# If your dataset doesn't have lat/lon columns, this example assumes you add them
latitudes = df['Latitude'] if 'Latitude' in df.columns else None
longitudes = df['Longitude'] if 'Longitude' in df.columns else None

# Prepare data as list of [lat, lon, weight] (weight can be accident severity or count)
# Here, simply use weight=1 for each accident
heat_data = [[row['Latitude'], row['Longitude'], 1] for idx, row in df.iterrows() if pd.notnull(row['Latitude']) and pd.notnull(row['Longitude'])]

# Create base map centered on Karnataka roughly
m = folium.Map(location=[15.3173, 75.7139], zoom_start=7)

# Add heatmap overlay
HeatMap(heat_data, radius=10).add_to(m)

# Save to an HTML file and view in browser
m.save('karnataka_accident_heatmap.html')
print("Heatmap saved to karnataka_accident_heatmap.html. Open this file in a browser to view.")