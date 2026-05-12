python
import pandas as pd
import geopandas as gpd
import folium
from datetime import datetime, timedelta

# Load the dataset
file_path = "DL11-Agriculture_and_Fish_and_Animal_Wealth-Licenses-ADRA-OD-015-LAG.xlsx"
data = pd.read_excel(file_path)

# Parse dates
data['Establishment Date'] = pd.to_datetime(data['Establishment Date'], errors='coerce')
data['Expiry Date'] = pd.to_datetime(data['Expiry Date'], errors='coerce')

# Add a column for days until expiry
data['Days Until Expiry'] = (data['Expiry Date'] - datetime.now()).dt.days

# Filter licenses expiring soon
expiring_soon = data[data['Days Until Expiry'] <= 30]

# Load geographic data for Abu Dhabi
geo_data_path = "abu_dhabi_admin_boundaries.json"
geo_data = gpd.read_file(geo_data_path)

# Merge dataset with geo data (assuming location column exists)
merged_data = geo_data.merge(data, left_on='Location', right_on='Location', how='inner')

# Create a map
m = folium.Map(location=[24.4539, 54.3773], zoom_start=10)

# Add markers for each business
for idx, row in merged_data.iterrows():
    popup = f"Trade Name: {row['Trade Name (English)']}<br>Expiry Date: {row['Expiry Date']}"
    folium.Marker(location=[row.geometry.y, row.geometry.x], popup=popup).add_to(m)

# Save the map
m.save("agriculture_business_map.html")
print("Map saved as agriculture_business_map.html")
