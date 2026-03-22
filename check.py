import json
import joblib
import pandas as pd

df = pd.read_csv('gujarat_environment_dataset.csv')
cities = df['city'].unique().tolist()
cols = df.columns.tolist()

try:
    temp_feats = list(joblib.load('rf_temp_model.pkl').feature_names_in_)
except Exception as e:
    temp_feats = str(e)
    
try:
    risk_feats = list(joblib.load('rf_risk_model.pkl').feature_names_in_)
except Exception as e:
    risk_feats = str(e)
    
try:
    km_feats = list(joblib.load('kmeans_model.pkl').feature_names_in_)
except Exception as e:
    km_feats = str(e)
    
try:
    iso_feats = list(joblib.load('isolation_model.pkl').feature_names_in_)
except Exception as e:
    iso_feats = str(e)

out = {
    'cols': cols,
    'cities': cities,
    'temp_feats': temp_feats,
    'risk_feats': risk_feats,
    'km_feats': km_feats,
    'iso_feats': iso_feats
}
with open('info.json', 'w') as f:
    json.dump(out, f, indent=2)
