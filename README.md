<div align="center">
  
# 🌍 Environmental Analytics 
### Satellite Environmental Intelligence Platform for Smart Cities

*A cutting-edge environmental monitoring system that processes satellite imagery, leverages Machine Learning for predictive analytics, and generates AI-driven action plans for urban sustainability.*

# Project title : SUSTAINABLE ENVIRONMENT

# Problem statement : Satellite Environmental Intelligence Platform for Smart Cities

# Tech stack : (Python, Flask, Scikit-Learn, SQLite, Vanilla CSS, JS/Leaflet)

# Team Name: Crazy Coders

## Setup & Installation Instructions

**1. Clone the project and open the folder**
\`\`\`bash
git clone https://github.com/Zeelpanchal2007/Satellite-Environmental-Intelligence-Platform.git
cd final_project
\`\`\`

**2. Open your terminal and install the dependencies**
\`\`\`bash
pip install Flask scikit-learn pandas numpy Pillow opencv-python
\`\`\`

**3. Run the Application**
\`\`\`bash
python app.py
\`\`\`

**4. View the project**
Open your browser and navigate to:
\`\`\`
http://127.0.0.1:5000
\`\`\`

---

</div>

## 📖 Problem Statement
**Satellite Environmental Intelligence Platform for Smart Cities**  
Modern cities face unprecedented environmental challenges including extreme urban heat islands, rising pollution levels, and severe risk zones. Traditional ground-level sensors often fail to provide a complete geographic overview. **Environmental Analytics** solves this by analyzing multi-band satellite imagery (True Color, False Color, NDVI) to dynamically evaluate the health of an entire city—providing urban planners with accurate machine learning predictions and actionable, AI-generated reports.

## 🚀 Key Features
*   🛰️ **Image Processing:** Extracts critical environmental indices (NDVI, Vegetation Health, Soil Moisture) from raw satellite imagery.
*   🤖 **Machine Learning Predictions:** Employs trained classification and regression local `.pkl` models to predict Temperature Trends, identify Hotspots, and calculate overall Environmental Risk.
*   🗺️ **Interactive Data Visualization:** Features a dynamic UI with intuitive charts and an interactive full-color satellite Leaflet map showing color-coded Risk Zones, Hotspots, Vegetation clusters, and Pollution levels.
*   🧠 **LLM-Powered Action Plans:** Auto-generates comprehensive, city-specific reports and actionable recommendations using an integrated LLM logic.
*   💾 **Persistent Database:** Tracks historical data and comparisons using SQLite.

## 💻 Tech Stack
This project is built using a powerful full-stack architecture, fully capable of running locally without heavy reliance on external cloud APIs.

### Backend & Machine Learning
*   **Python 3.x:** Core backend language.
*   **Flask:** Lightweight WSGI web application framework serving REST endpoints.
*   **Scikit-Learn:** Core ML framework managing our predictive models (RandomForestRegressor, KMeans, IsolationForest).
*   **SQLite:** Local, lightweight relational database for storing analytics history.
*   **OpenCV & Pillow:** Advanced image processing for raw satellite data. 

### Frontend & Visualizations
*   **HTML5 & Vanilla CSS3:** Completely custom, modern Web UI with glassmorphism and animated interfaces.
*   **JavaScript (ES6):** Handles async API calls, dynamic UI rendering, and session management.
*   **Leaflet.js:** Powers the interactive, multilayered geographical map visualizations.
*   **Chart.js:** Renders beautiful, responsive data analytics trends.

## ⚙️ Setup & Installation Instructions

Follow these steps to run the application perfectly on your local machine.

**1. Clone the repository**
```bash
git clone https://github.com/your-username/environmental-analytics.git
cd environmental-analytics
```

**2. Set up a Virtual Environment (Recommended)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

**3. Install Dependencies**
Ensure you install all required packages to run the ML models and Flask framework.
```bash
pip install Flask scikit-learn pandas numpy Pillow opencv-python
```
*(If a `requirements.txt` is present, you can simply run `pip install -r requirements.txt`)*

**4. Run the Application**
```bash
python app.py
```

**5. View the Dashboard**
Open your favorite browser and navigate to the local server, typically:
```
http://127.0.0.1:5000
```

## 👥 The Team
Built with Passion by **Crazy Coders** for the future of sustainable urban development.

---
<div align="center">
  <i>"Innovating for a Greener Tomorrow."</i>
</div>
