"""
Preprocessing Module — Satellite Image Feature Extraction
Computes NDVI, NDWI, vegetation & water flags from uploaded satellite images.
Handles True Color, False Color (Red Band), and NDVI images.
"""
import os
import numpy as np
from PIL import Image
import json

# ─── Constants ───
TARGET_SIZE = (256, 256)  # Standard processing resolution
NDVI_VEG_THRESHOLD = 0.3   # NDVI above this = vegetation
NDWI_WATER_THRESHOLD = 0.2  # NDWI above this = water body


def load_and_resize(image_path, size=TARGET_SIZE):
    """Load an image with PIL and resize to standard dimensions."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    img = Image.open(image_path).convert("RGB")
    img = img.resize(size, Image.LANCZOS)
    return np.array(img, dtype=np.float64)


def compute_ndvi(red_band, nir_band):
    """
    Compute Normalized Difference Vegetation Index.
    NDVI = (NIR - Red) / (NIR + Red)
    Values range from -1 to 1. Higher values = more vegetation.
    """
    denom = nir_band + red_band
    denom = np.where(denom == 0, 1e-8, denom)
    ndvi = (nir_band - red_band) / denom
    return np.clip(ndvi, -1.0, 1.0)


def compute_ndwi(green_band, nir_band):
    """
    Compute Normalized Difference Water Index.
    NDWI = (Green - NIR) / (Green + NIR)
    Values range from -1 to 1. Higher values = water bodies.
    """
    denom = green_band + nir_band
    denom = np.where(denom == 0, 1e-8, denom)
    ndwi = (green_band - nir_band) / denom
    return np.clip(ndwi, -1.0, 1.0)


def compute_flags(ndvi, ndwi):
    """Compute vegetation and water flags from indices."""
    veg_flag = (ndvi > NDVI_VEG_THRESHOLD).astype(int)
    water_flag = (ndwi > NDWI_WATER_THRESHOLD).astype(int)
    return veg_flag, water_flag


def estimate_soil_moisture(ndvi, ndwi):
    """
    Estimate soil moisture from satellite indices.
    Uses a simple regression-based approach combining NDVI and NDWI.
    """
    # Empirical formula: moisture correlates with both water & vegetation
    moisture = 0.3 * np.clip(ndwi, 0, 1) + 0.2 * np.clip(ndvi, 0, 1) + 0.1
    return np.clip(moisture, 0.0, 1.0)


def compute_heat_index(temperature, ndvi):
    """
    Estimate heat index based on surface temperature proxy and vegetation.
    Less vegetation = higher heat absorption.
    """
    # Vegetation reduces heat island effect
    heat = temperature * (1.0 - 0.3 * np.clip(ndvi, 0, 1))
    return heat


def compute_env_score(ndvi, pollution, soil_moisture):
    """
    Compute composite environmental score.
    Higher = worse conditions (more pollution, less vegetation).
    """
    veg_penalty = 1.0 - np.clip(ndvi, 0, 1)
    moisture_penalty = 1.0 - soil_moisture
    score = (pollution * 0.4) + (veg_penalty * 30) + (moisture_penalty * 15)
    return score


def preprocess_images(true_color_path, false_color_path=None, ndvi_image_path=None):
    """
    Full preprocessing pipeline for satellite images.
    
    Args:
        true_color_path: Path to true color RGB image
        false_color_path: Path to false color (near-infrared) image
        ndvi_image_path: Path to pre-computed NDVI image
    
    Returns:
        dict with all computed features and statistics
    """
    # Load true color image
    tc_img = load_and_resize(true_color_path)
    red = tc_img[:, :, 0]    # Red channel
    green = tc_img[:, :, 1]  # Green channel
    blue = tc_img[:, :, 2]   # Blue channel
    
    # If false color (NIR) image provided, use its red channel as NIR
    if false_color_path and os.path.exists(false_color_path):
        fc_img = load_and_resize(false_color_path)
        nir = fc_img[:, :, 0]  # First channel of false color = NIR
    else:
        # Approximate NIR from true color using green channel shifted
        nir = green * 1.2 + red * 0.1
    
    # If pre-computed NDVI image provided, extract values
    if ndvi_image_path and os.path.exists(ndvi_image_path):
        ndvi_img = load_and_resize(ndvi_image_path)
        # NDVI images are typically green-red gradient; extract mean of green channel
        ndvi_raw = ndvi_img[:, :, 1] / 255.0  # Normalize
        ndvi = ndvi_raw * 2 - 1  # Scale to [-1, 1]
    else:
        # Compute NDVI from bands
        ndvi = compute_ndvi(red, nir)
    
    # Compute NDWI
    ndwi = compute_ndwi(green, nir)
    
    # Compute flags
    veg_flag, water_flag = compute_flags(ndvi, ndwi)
    
    # Estimate soil moisture
    soil_moisture = estimate_soil_moisture(ndvi, ndwi)
    
    # Brightness as temperature proxy (higher brightness ≈ higher surface temp)
    brightness = (0.299 * red + 0.587 * green + 0.114 * blue) / 255.0
    surface_temp_proxy = 25 + brightness * 20  # Scale to 25-45°C range
    
    # Pollution proxy from blue channel haze
    haze_index = blue / (green + 1e-8)
    pollution_proxy = np.clip(haze_index * 80, 30, 200)
    
    # Heat index
    heat_index = compute_heat_index(surface_temp_proxy, ndvi)
    
    # Environmental score
    env_score = compute_env_score(ndvi, pollution_proxy, soil_moisture)
    
    # === Compile statistics ===
    stats = {
        'ndvi': {
            'min': float(np.min(ndvi)),
            'max': float(np.max(ndvi)),
            'mean': float(np.mean(ndvi)),
            'std': float(np.std(ndvi)),
        },
        'ndwi': {
            'min': float(np.min(ndwi)),
            'max': float(np.max(ndwi)),
            'mean': float(np.mean(ndwi)),
            'std': float(np.std(ndwi)),
        },
        'vegetation_coverage': float(np.mean(veg_flag) * 100),
        'water_coverage': float(np.mean(water_flag) * 100),
        'soil_moisture': {
            'min': float(np.min(soil_moisture)),
            'max': float(np.max(soil_moisture)),
            'mean': float(np.mean(soil_moisture)),
        },
        'heat_index': {
            'min': float(np.min(heat_index)),
            'max': float(np.max(heat_index)),
            'mean': float(np.mean(heat_index)),
        },
        'pollution_proxy': {
            'min': float(np.min(pollution_proxy)),
            'max': float(np.max(pollution_proxy)),
            'mean': float(np.mean(pollution_proxy)),
        },
        'env_score': {
            'min': float(np.min(env_score)),
            'max': float(np.max(env_score)),
            'mean': float(np.mean(env_score)),
        },
        'resolution': f"{TARGET_SIZE[0]}x{TARGET_SIZE[1]}",
        'total_pixels': TARGET_SIZE[0] * TARGET_SIZE[1],
    }
    
    # === Generate pixel-level data (sampled grid for performance) ===
    step = 16  # Sample every 16th pixel → 16x16 = 256 sample points
    pixel_data = []
    base_lat, base_lng = 23.0, 72.5  # Gujarat center
    
    for i in range(0, TARGET_SIZE[0], step):
        for j in range(0, TARGET_SIZE[1], step):
            pixel_data.append({
                'row': int(i),
                'col': int(j),
                'latitude': round(base_lat + (i - 128) * 0.001, 4),
                'longitude': round(base_lng + (j - 128) * 0.001, 4),
                'ndvi': round(float(ndvi[i, j]), 4),
                'ndwi': round(float(ndwi[i, j]), 4),
                'veg_flag': int(veg_flag[i, j]),
                'water_flag': int(water_flag[i, j]),
                'soil_moisture': round(float(soil_moisture[i, j]), 4),
                'pollution': round(float(pollution_proxy[i, j]), 2),
                'heat_index': round(float(heat_index[i, j]), 2),
                'env_score': round(float(env_score[i, j]), 2),
            })
    
    # === Generate NDVI overlay as base64 for frontend ===
    ndvi_colored = ndvi_to_colormap(ndvi)
    ndwi_colored = ndwi_to_colormap(ndwi)
    
    return {
        'stats': stats,
        'pixel_data': pixel_data,
        'ndvi_overlay': array_to_base64(ndvi_colored),
        'ndwi_overlay': array_to_base64(ndwi_colored),
        'veg_overlay': array_to_base64(flag_to_colormap(veg_flag, 'green')),
        'water_overlay': array_to_base64(flag_to_colormap(water_flag, 'blue')),
    }


def ndvi_to_colormap(ndvi_array):
    """Convert NDVI array to RGB color map (red → yellow → green)."""
    h, w = ndvi_array.shape
    rgb = np.zeros((h, w, 3), dtype=np.uint8)
    
    # Normalize to 0-1
    norm = (ndvi_array + 1) / 2.0
    
    # Red channel: high when low NDVI
    rgb[:, :, 0] = np.clip((1.0 - norm) * 255, 0, 255).astype(np.uint8)
    # Green channel: high when high NDVI
    rgb[:, :, 1] = np.clip(norm * 255, 0, 255).astype(np.uint8)
    # Blue channel: low
    rgb[:, :, 2] = 30
    
    return rgb


def ndwi_to_colormap(ndwi_array):
    """Convert NDWI array to RGB color map (brown → cyan → blue)."""
    h, w = ndwi_array.shape
    rgb = np.zeros((h, w, 3), dtype=np.uint8)
    
    norm = (ndwi_array + 1) / 2.0
    
    rgb[:, :, 0] = np.clip((1.0 - norm) * 180, 0, 255).astype(np.uint8)
    rgb[:, :, 1] = np.clip(norm * 200, 0, 255).astype(np.uint8)
    rgb[:, :, 2] = np.clip(norm * 255, 0, 255).astype(np.uint8)
    
    return rgb


def flag_to_colormap(flag_array, color='green'):
    """Convert binary flag array to colored overlay."""
    h, w = flag_array.shape
    rgb = np.zeros((h, w, 3), dtype=np.uint8)
    
    if color == 'green':
        rgb[flag_array == 1, 1] = 200  # Green for vegetation
        rgb[flag_array == 1, 0] = 40
    elif color == 'blue':
        rgb[flag_array == 1, 2] = 220  # Blue for water
        rgb[flag_array == 1, 1] = 100
    
    # Background: dark gray
    rgb[flag_array == 0] = [40, 40, 40]
    
    return rgb


def array_to_base64(img_array):
    """Convert numpy array to base64 PNG string."""
    import io
    import base64
    
    img = Image.fromarray(img_array.astype(np.uint8))
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    b64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    return f"data:image/png;base64,{b64}"


def get_image_thumbnail(image_path, size=(200, 200)):
    """Generate a thumbnail base64 string from an image path."""
    if not os.path.exists(image_path):
        return None
    
    img = Image.open(image_path).convert("RGB")
    img.thumbnail(size, Image.LANCZOS)
    
    import io
    import base64
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    b64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    return f"data:image/png;base64,{b64}"
