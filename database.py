"""
Database Module — SQLite operations for Environmental Intelligence System.
Handles pixels table (preprocessed features + ML outputs), analysis results,
and environment data from CSV.
"""
import sqlite3
import os
import pandas as pd
import json

DB_PATH = os.path.join(os.path.dirname(__file__), 'environment.db')


def get_connection():
    """Get a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database and create all tables."""
    conn = get_connection()
    cursor = conn.cursor()

    # ── Original environment_data table ──
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS environment_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            state TEXT,
            zone TEXT,
            time TEXT,
            temperature REAL,
            soil_moisture REAL,
            pollution REAL,
            vegetation_index REAL,
            latitude REAL,
            longitude REAL,
            pm25 REAL,
            pm10 REAL,
            no2 REAL,
            so2 REAL,
            co REAL,
            ozone REAL,
            risk_level TEXT
        )
    ''')

    # ── Analysis results table ──
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            analysis_date TEXT,
            temperature REAL,
            soil_moisture REAL,
            pollution_index REAL,
            vegetation_index REAL,
            risk_level TEXT,
            risk_score REAL,
            action_plan TEXT,
            zone TEXT,
            latitude REAL,
            longitude REAL
        )
    ''')

    # ── Pixels table for image preprocessed features + ML outputs ──
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pixels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            date DATE,
            latitude FLOAT,
            longitude FLOAT,
            ndvi FLOAT,
            ndwi FLOAT,
            veg_flag INT,
            water_flag INT,
            soil_moisture FLOAT,
            pollution FLOAT,
            vegetation FLOAT,
            heat_index FLOAT,
            env_score FLOAT,
            risk INT,
            hotspot_cluster INT,
            anomaly_flag INT
        )
    ''')

    conn.commit()
    conn.close()


def load_csv_data():
    """Load data from CSV files into the database."""
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    conn = get_connection()
    cursor = conn.cursor()

    # Check if data already loaded
    cursor.execute("SELECT COUNT(*) FROM environment_data")
    if cursor.fetchone()[0] > 0:
        conn.close()
        return

    # Load pollution data
    pollution_path = os.path.join(data_dir, 'pollution.csv')
    if os.path.exists(pollution_path):
        df = pd.read_csv(pollution_path)
        for _, row in df.iterrows():
            pm25 = float(row.get('PM2.5', 0) or 0)
            pm10 = float(row.get('PM10', 0) or 0)
            no2 = float(row.get('NO2', 0) or 0)
            so2 = float(row.get('SO2', 0) or 0)
            co = float(row.get('CO', 0) or 0)
            pollution_index = (pm25 * 0.3 + pm10 * 0.25 + no2 * 0.2 + so2 * 0.15 + co * 0.1)

            cursor.execute('''
                INSERT INTO environment_data
                (city, state, zone, time, temperature, soil_moisture, pollution,
                 vegetation_index, latitude, longitude, pm25, pm10, no2, so2, co, ozone)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                row['city'], row.get('state', ''), 'Z1', '2026-03-15',
                35.0, 0.3, pollution_index, 0.4,
                float(row.get('latitude', 0)), float(row.get('longitude', 0)),
                pm25, pm10, no2, so2, co, float(row.get('OZONE', 0) or 0)
            ))

    conn.commit()
    conn.close()


def save_pixel_data(city, date, pixel_list, ml_results=None):
    """
    Save preprocessed pixel data with ML predictions to the pixels table.
    
    Args:
        city: City name
        date: Date string
        pixel_list: List of dicts from preprocessing
        ml_results: Optional dict with risk, hotspot_cluster, anomaly_flag
    """
    conn = get_connection()
    cursor = conn.cursor()

    risk = ml_results.get('risk', 0) if ml_results else 0
    hotspot = ml_results.get('hotspot_cluster', 0) if ml_results else 0
    anomaly = ml_results.get('anomaly_flag', 0) if ml_results else 0

    for px in pixel_list:
        cursor.execute('''
            INSERT INTO pixels 
            (city, date, latitude, longitude, ndvi, ndwi, veg_flag, water_flag,
             soil_moisture, pollution, vegetation, heat_index, env_score,
             risk, hotspot_cluster, anomaly_flag)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            city, date,
            px.get('latitude', 0), px.get('longitude', 0),
            px.get('ndvi', 0), px.get('ndwi', 0),
            px.get('veg_flag', 0), px.get('water_flag', 0),
            px.get('soil_moisture', 0), px.get('pollution', 0),
            px.get('ndvi', 0),  # vegetation = ndvi
            px.get('heat_index', 0), px.get('env_score', 0),
            risk, hotspot, anomaly
        ))

    conn.commit()
    conn.close()


def get_pixels_by_city(city):
    """Get all pixel records for a city."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM pixels WHERE LOWER(city) = ? ORDER BY date DESC LIMIT 500",
        (city.lower(),)
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def query_by_city(city):
    """Query environment data by city name."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM environment_data WHERE LOWER(city) LIKE ? ORDER BY time DESC",
        (f'%{city.lower()}%',)
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def save_analysis(data):
    """Save analysis results to database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO analysis_results
        (city, analysis_date, temperature, soil_moisture, pollution_index,
         vegetation_index, risk_level, risk_score, action_plan, zone, latitude, longitude)
        VALUES (?, datetime('now'), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get('city', 'Unknown'),
        data.get('temperature', 0),
        data.get('soil_moisture', 0),
        data.get('pollution_index', 0),
        data.get('vegetation_index', 0),
        data.get('risk_level', 'MEDIUM'),
        data.get('risk_score', 50),
        str(data.get('action_plan', '')),
        data.get('zone', 'Z1'),
        data.get('latitude', 0),
        data.get('longitude', 0)
    ))
    conn.commit()
    result_id = cursor.lastrowid
    conn.close()
    return result_id


def get_all_cities():
    """Get list of all unique cities in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT city FROM environment_data ORDER BY city")
    cities = [row[0] for row in cursor.fetchall()]
    conn.close()
    return cities


def get_recent_analyses(limit=10):
    """Get recent analysis results."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM analysis_results ORDER BY analysis_date DESC LIMIT ?",
        (limit,)
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def get_city_stats():
    """Get aggregate stats for dashboard."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(DISTINCT city) FROM analysis_results")
    cities_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM pixels WHERE anomaly_flag = 1")
    anomalies = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(DISTINCT hotspot_cluster) FROM pixels WHERE hotspot_cluster > 0")
    hotspots = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM pixels")
    total_pixels = cursor.fetchone()[0]
    
    conn.close()
    
    return {
        'cities_processed': cities_count,
        'total_hotspots': hotspots,
        'total_anomalies': anomalies,
        'total_pixels': total_pixels,
    }


# Initialize on import
init_db()
load_csv_data()
