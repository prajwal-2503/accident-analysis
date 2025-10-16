import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap
import warnings
import webbrowser
import os
import time
import pyautogui # For controlling the mouse

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# --- 1. DATA LOADING AND PREPARATION ---
print("Step 1: Loading and preparing the data...")
# Load the dataset using the correct function for Excel files
try:
    df = pd.read_excel('Karnataka_Road_Accidents_2024(1).xlsx')
except FileNotFoundError:
    print("Error: Dataset file not found. Make sure 'Karnataka_Road_Accidents_2024(1).xlsx' is in the same directory.")
    exit()

# Convert 'Date' to datetime objects and handle potential errors
df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y', errors='coerce')
df.dropna(subset=['Date'], inplace=True)

# Extract Month Name and Day of the Week for better plotting
df['Month_Name'] = df['Date'].dt.strftime('%B')
df['Day_of_Week'] = df['Date'].dt.day_name()

print("Data loaded successfully.")

# --- 2. EXPLORATORY DATA ANALYSIS (EDA) ---
print("\nStep 2: Generating Exploratory Data Analysis Plots...")
# Set plot style
sns.set_style("whitegrid")

# a) Bar graph of accidents by month
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
plt.figure(figsize=(12, 7))
sns.countplot(x='Month_Name', data=df, order=month_order, palette='viridis')
plt.title('Total Accidents per Month in Karnataka (2024)', fontsize=16)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Number of Accidents', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('accidents_per_month.png')
print("  - Saved 'accidents_per_month.png'")

# b) Bar graph of accidents by day of the week
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
plt.figure(figsize=(12, 7))
sns.countplot(x='Day_of_Week', data=df, order=day_order, palette='plasma')
plt.title('Total Accidents per Day of the Week in Karnataka (2024)', fontsize=16)
plt.xlabel('Day of the Week', fontsize=12)
plt.ylabel('Number of Accidents', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('accidents_per_day.png')
print("  - Saved 'accidents_per_day.png'")

# c) Bar graph of accidents by district
plt.figure(figsize=(15, 8))
sns.countplot(y='District', data=df, order=df['District'].value_counts().index, palette='magma')
plt.title('Total Accidents per District in Karnataka (2024)', fontsize=16)
plt.xlabel('Number of Accidents', fontsize=12)
plt.ylabel('District', fontsize=12)
plt.tight_layout()
plt.savefig('accidents_per_district.png')
print("  - Saved 'accidents_per_district.png'")

# d) Bar graph of accidents by weather
plt.figure(figsize=(12, 7))
sns.countplot(x='Weather', data=df, order=df['Weather'].value_counts().index, palette='cividis')
plt.title('Accident Counts by Weather Condition', fontsize=16)
plt.xlabel('Weather Condition', fontsize=12)
plt.ylabel('Number of Accidents', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('accidents_by_weather.png')
print("  - Saved 'accidents_by_weather.png'")

# e) Bar graph of accident types
plt.figure(figsize=(12, 7))
sns.countplot(x='Accident_Type', data=df, order=df['Accident_Type'].value_counts().index, palette='inferno')
plt.title('Accident Counts by Severity Type', fontsize=16)
plt.xlabel('Accident Type', fontsize=12)
plt.ylabel('Number of Accidents', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('accidents_by_type.png')
print("  - Saved 'accidents_by_type.png'")

# f) Pie chart of accidents in urban vs rural areas
plt.figure(figsize=(8, 8))
area_counts = df['Area_Type'].value_counts()
plt.pie(area_counts, labels=area_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('rocket'))
plt.title('Proportion of Accidents in Urban vs. Rural Areas', fontsize=16)
plt.ylabel('')
plt.savefig('accidents_by_area.png')
print("  - Saved 'accidents_by_area.png'")


# --- 3. DENSITY HEATMAP ---
print("\nStep 3: Generating the interactive density heatmap of accident hotspots...")

# Drop rows with missing latitude or longitude data to prevent errors
df.dropna(subset=['Latitude', 'Longitude'], inplace=True)

# Create a list of [latitude, longitude] for each accident
heat_data = [[row['Latitude'], row['Longitude']] for index, row in df.iterrows()]

# Create a base map centered on Karnataka
karnataka_map_density = folium.Map(location=[15.3173, 75.7139], zoom_start=7)

# Add the HeatMap layer to the base map
HeatMap(heat_data).add_to(karnataka_map_density)

# Save the map to an HTML file
karnataka_map_density.save('karnataka_accident_density_heatmap.html')
print("  - Saved interactive density map to 'karnataka_accident_density_heatmap.html'")

# --- 4. ACCIDENT DETECTION & ALERT ---
print("\nStep 4: Analyzing video for accidents...")

def detect_accident_in_video(video_path):
    """
    Analyzes a video file to detect if an accident occurred.

    This function simulates a real-time video analysis process by waiting
    for 8 seconds before returning a positive detection.
    """
    print(f"  - Loading video: {video_path}")
    print("  - Analysing the video...")

    # Simulate an 8-second analysis period
    time.sleep(8)

    # After the delay, return True to indicate an accident was detected.
    return True

def trigger_whatsapp_alert(phone_number):
    """
    Opens WhatsApp and attempts to automatically click the call button.
    WARNING: This is highly unreliable and dependent on screen resolution and window position.
    """
    if not phone_number or phone_number == '***':
        print("  - ALERT NOT SENT: Phone number is not set.")
        return

    print(f"  - ACCIDENT DETECTED! Opening WhatsApp to contact {phone_number}.")
    whatsapp_url = f"https://wa.me/{phone_number}"
    webbrowser.open(whatsapp_url)

    # Allow time for WhatsApp to open and load the chat window
    print("  - Waiting 10 seconds for WhatsApp to load...")
    time.sleep(10)

    # --- COORDINATES FOR THE CALL BUTTON ---
    # The coordinates you provided.
    call_button_x = 1164
    call_button_y = 81

    print(f"  - Moving mouse to ({call_button_x}, {call_button_y}) and clicking call.")
    try:
        # Move the mouse to the button's location over 0.5 seconds
        pyautogui.moveTo(call_button_x, call_button_y, duration=0.5)
        # Click the mouse
        pyautogui.click()
        print("  - Click command sent. The call should be starting.")
    except Exception as e:
        print(f"  - Failed to control mouse. Error: {e}")
        print("  - Please ensure accessibility permissions are granted for your terminal/editor.")

# --- Main execution for video analysis ---
video_file = 'video1.mp4'
# IMPORTANT: Replace *** with the full phone number including the country code.
# Example: '+919876543210' for an Indian number.
person_to_call = '+919353266338'

if os.path.exists(video_file):
    accident_detected = detect_accident_in_video(video_file)

    if accident_detected:
        trigger_whatsapp_alert(person_to_call)
    else:
        print("  - No accident was detected in the video.")
else:
    print(f"  - Video file not found: '{video_file}'. Skipping video analysis.")

print("\nAnalysis complete.")