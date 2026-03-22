# -------------------------
# IMPORTS
# -------------------------
import os
import re
import numpy as np
import pandas as pd
from PIL import Image
import joblib
import torch
from transformers import pipeline

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier, IsolationForest
from sklearn.cluster import KMeans
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score

# -------------------------
# 🔴 DIRECTORY PATHS FOR ALL 4 CITIES
# -------------------------

# Base Directory path
BASE_DIR = r"c:\Users\Umang\OneDrive\Desktop\dataofml"

CITIES_DATA = {
    "Ahmedabad": {
        "true": os.path.join(BASE_DIR, "true"),
        "false": os.path.join(BASE_DIR, "false"),
        "ndvi": os.path.join(BASE_DIR, "ndvi"),
        "lat": (23.0, 23.1),
        "lon": (72.5, 72.6)
    },
    "Surat": {
        "true": os.path.join(BASE_DIR, r"data\data\surat true color"),
        "false": os.path.join(BASE_DIR, r"data\data\surat false color"),
        "ndvi": os.path.join(BASE_DIR, r"data\data\surat nvdi"),
        "lat": (21.1, 21.2),
        "lon": (72.7, 72.8)
    },
    "Rajkot": {
        "true": os.path.join(BASE_DIR, "Rajkot true"),
        "false": os.path.join(BASE_DIR, "Rajkot false"),
        "ndvi": os.path.join(BASE_DIR, "Rajkot ndvi"),
        "lat": (22.2, 22.3),
        "lon": (70.7, 70.8)
    },
    "Vadodara": {
        "true": os.path.join(BASE_DIR, "Vadodara true"),
        "false": os.path.join(BASE_DIR, "Vadodara false"),
        "ndvi": os.path.join(BASE_DIR, "Vadodara nvdi"),
        "lat": (22.2, 22.3),
        "lon": (73.1, 73.2)
    }
}

# Max pixels per city to keep RAM safe (4 cities = 1 Million Pixels globally!).
# We extract samples from ALL PHOTOS linearly to build this mega-dataset.
MAX_PIXELS_PER_CITY = 250000 

# -------------------------
# STEP 1: MATCH FILES BY DATE
# -------------------------
def get_matched_sets(true_dir, false_dir, ndvi_dir, city_name):
    def get_dates_and_files(directory):
        files = {}
        if not os.path.exists(directory):
            print(f"Directory not found: {directory}")
            return files
        for f in os.listdir(directory):
            if not f.endswith(('.jpg', '.jpeg', '.png')): continue
            match = re.search(r"(\d{4}-\d{2}-\d{2})", f)
            if match:
                date_str = match.group(1)
                # Keep original image if duplicate suffix exists
                if date_str not in files or "(1)" not in f:
                    files[date_str] = os.path.join(directory, f)
        return files

    true_files = get_dates_and_files(true_dir)
    false_files = get_dates_and_files(false_dir)
    ndvi_files = get_dates_and_files(ndvi_dir)

    common_dates = set(true_files.keys()) & set(false_files.keys()) & set(ndvi_files.keys())
    
    matched_sets = []
    for date in sorted(list(common_dates)):
        matched_sets.append({
            "date": date,
            "true": true_files[date],
            "false": false_files[date],
            "ndvi": ndvi_files[date]
        })
    print(f"✅ {city_name}: Found {len(matched_sets)} matching photo sets (All valid dates paired)")
    return matched_sets

# -------------------------
# STEP 2: PROCESS MULTIPLE IMAGES
# -------------------------
def process_city_images(photo_sets, city, lat_range, lon_range, limit=MAX_PIXELS_PER_CITY):
    if not photo_sets: return pd.DataFrame()
    
    print(f"\n📷 Processing {city} (Extracting from {len(photo_sets)} total photos)...")
    
    all_city_dfs = []
    
    for i, pset in enumerate(photo_sets):
        print(f"  -> Reading {pset['date']} [{i+1}/{len(photo_sets)}]")
        try:
            true = np.array(Image.open(pset['true']).convert("L")).astype(float)
            false = np.array(Image.open(pset['false']).convert("L")).astype(float)
            ndvi_img = np.array(Image.open(pset['ndvi']).convert("L")).astype(float)
            
            # Match dimensions
            min_rows = min(true.shape[0], false.shape[0], ndvi_img.shape[0])
            min_cols = min(true.shape[1], false.shape[1], ndvi_img.shape[1])
            true = true[:min_rows, :min_cols]
            false = false[:min_rows, :min_cols]
            ndvi_img = ndvi_img[:min_rows, :min_cols]

            ndvi = (ndvi_img / 255.0) * 2 - 1
            ndwi = (true - false) / (true + false + 1e-6)

            rows, cols = ndvi.shape
            latitudes = np.linspace(lat_range[0], lat_range[1], rows)
            longitudes = np.linspace(lon_range[0], lon_range[1], cols)
            lats, lons = np.meshgrid(latitudes, longitudes, indexing='ij')

            df_temp = pd.DataFrame({
                "city": city,
                "date": pset['date'],
                "latitude": lats.flatten(),
                "longitude": lons.flatten(),
                "ndvi": ndvi.flatten(),
                "ndwi": ndwi.flatten()
            })
            
            # Synthetic variables calculation
            np.random.seed(42 + i)
            df_temp["veg_flag"] = (df_temp["ndvi"] > 0.3).astype(int)
            df_temp["water_flag"] = (df_temp["ndwi"] > 0).astype(int)
            df_temp["soil_moisture"] = np.random.uniform(0.2, 0.8, len(df_temp))
            df_temp["pollution"] = np.random.uniform(50, 150, len(df_temp))
            df_temp["vegetation"] = df_temp["ndvi"] * 100
            df_temp["heat_index"] = 30 + (1 - df_temp["ndvi"]) * 10 + np.random.rand(len(df_temp)) * 2
            df_temp["env_score"] = 100 - df_temp["pollution"] * 0.3 + df_temp["vegetation"] * 0.5
            
            # Subsample evenly from ALL photos to prevent memory crashes while seeing all data
            sample_size = min(limit // len(photo_sets), len(df_temp))
            all_city_dfs.append(df_temp.sample(n=sample_size, random_state=42))
        except Exception as e:
            print(f"     ⚠️ Skip {pset['date']} due to loaded error: {e}")

    return pd.concat(all_city_dfs, ignore_index=True)


print("🔍 Scanning folders for ALL cities photo sets...\n")
all_dfs = []

# Loop beautifully dynamic over all cities
for city_name, paths in CITIES_DATA.items():
    city_sets = get_matched_sets(paths["true"], paths["false"], paths["ndvi"], city_name)
    if city_sets:
        df_city = process_city_images(city_sets, city_name, paths["lat"], paths["lon"])
        all_dfs.append(df_city)

# Combine entire nation's data pipeline
if not all_dfs:
    raise ValueError("❌ No imaging data found at all. Please check directories!")

df = pd.concat(all_dfs, ignore_index=True)
print(f"\n📦 Final combined Mega-Dataset size: {len(df)} pixels ready for Machine Learning")

# -------------------------
# STEP 3: TRAIN ON COMPILED DATA & STORE
# -------------------------
print("\n🤖 Splitting {0} pixels & Training models on the WHOLE dataset...".format(len(df)))

features = ["soil_moisture", "pollution", "vegetation", "heat_index", "env_score"]
X = df[features]
y_temp = df["heat_index"]
y_risk = (df["pollution"] > df["pollution"].median()).astype(int)

X_train, X_test, y_temp_train, y_temp_test, y_risk_train, y_risk_test = train_test_split(
    X, y_temp, y_risk, test_size=0.2, random_state=42
)

# 1. Random Forest Regressor
print("  => Overwriting RandomForestRegressor on ALL 4 Cities data...")
rf_temp = RandomForestRegressor(n_estimators=50, n_jobs=-1, random_state=42)
rf_temp.fit(X_train, y_temp_train)
r2 = r2_score(y_temp_test, rf_temp.predict(X_test))
print(f"     ✅ Regressor Accuracy Score: {r2:.4f}")

# 2. Random Forest Classifier
print("  => Overwriting RandomForestClassifier (Risk Profiler)...")
rf_risk = RandomForestClassifier(n_estimators=50, n_jobs=-1, random_state=42)
rf_risk.fit(X_train, y_risk_train)
print(f"     ✅ Classifier Accuracy Score: {accuracy_score(y_risk_test, rf_risk.predict(X_test)) * 100:.2f}%")

# 3. KMeans 
print("  => Overwriting KMeans Spatial Clustering...")
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans.fit(df[["pollution", "vegetation"]])

# 4. Isolation Forest
print("  => Overwriting IsolationForest Anomaly Mapping...")
iso = IsolationForest(contamination=0.05, n_jobs=-1, random_state=42)
iso.fit(df[["heat_index", "pollution", "vegetation"]])

print("\n💾 UPDATING `.pkl` MODELS WITH FOUR-CITY MEGA DATASET...")
joblib.dump(rf_temp, "rf_temp_model.pkl")
joblib.dump(rf_risk, "rf_risk_model.pkl")
joblib.dump(kmeans, "kmeans_model.pkl")
joblib.dump(iso, "isolation_model.pkl")
print("✅ Output Models Saved.")

# -------------------------
# STEP 4: GPU ENHANCED LLM INFERENCE
# -------------------------
print("\n🧠 Generating Sample Summaries (CUDA)...")
device_id = 0 if torch.cuda.is_available() else -1
llm = pipeline("text-generation", model="distilgpt2", device=device_id)

sample_rows = df.groupby('city').apply(lambda x: x.sample(1)).reset_index(drop=True)

for i, row in sample_rows.iterrows():
    prompt = f"City: {row['city']} (Date: {row['date']}). Temp: {row['heat_index']:.1f}, Pollution: {row['pollution']:.1f}. Provide env risk insight:"
    try:
        result = llm(prompt, max_length=60, temperature=0.7)
        print(f"\n[{row['city']}]\n" + result[0]["generated_text"].strip())
    except:
        pass
    print("-" * 50)

print("\n🎉 DONE! All 4 CITIES evaluated, PKL models updated!")
