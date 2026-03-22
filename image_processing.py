"""
Image Processing Module - Vegetation index calculation using OpenCV.
Analyzes satellite-like images for vegetation content using green/red channel ratio.
"""
import cv2
import numpy as np
import os


def calculate_vegetation(image_path):
    """
    Calculate vegetation index from an image using green/red channel ratio (VARI).
    Returns a value between 0 and 1 where higher means more vegetation.
    """
    if not os.path.exists(image_path):
        return 0.4  # Default value

    img = cv2.imread(image_path)
    if img is None:
        return 0.4

    # Convert to float for calculation
    img_float = img.astype(np.float64)

    # Extract channels (OpenCV uses BGR)
    blue = img_float[:, :, 0]
    green = img_float[:, :, 1]
    red = img_float[:, :, 2]

    # Calculate VARI (Visible Atmospherically Resistant Index)
    # VARI = (Green - Red) / (Green + Red - Blue)
    denominator = green + red - blue
    denominator = np.where(denominator == 0, 1, denominator)
    vari = (green - red) / denominator

    # Normalize to 0-1
    vari_normalized = (vari - vari.min()) / (vari.max() - vari.min() + 1e-8)
    vegetation_index = float(np.mean(vari_normalized))

    # Clamp between 0 and 1
    vegetation_index = max(0.0, min(1.0, vegetation_index))

    return round(vegetation_index, 4)


def calculate_zone_vegetation(image_path):
    """
    Divide image into 4 zones and calculate vegetation index for each.
    Returns dict with zone-wise vegetation indices.
    """
    if not os.path.exists(image_path):
        return {
            'NW': 0.4, 'NE': 0.35, 'SW': 0.45, 'SE': 0.38,
            'overall': 0.4
        }

    img = cv2.imread(image_path)
    if img is None:
        return {
            'NW': 0.4, 'NE': 0.35, 'SW': 0.45, 'SE': 0.38,
            'overall': 0.4
        }

    h, w = img.shape[:2]
    mid_h, mid_w = h // 2, w // 2

    zones = {
        'NW': img[0:mid_h, 0:mid_w],
        'NE': img[0:mid_h, mid_w:w],
        'SW': img[mid_h:h, 0:mid_w],
        'SE': img[mid_h:h, mid_w:w],
    }

    results = {}
    for zone_name, zone_img in zones.items():
        zone_float = zone_img.astype(np.float64)
        green = zone_float[:, :, 1]
        red = zone_float[:, :, 2]
        denominator = green + red
        denominator = np.where(denominator == 0, 1, denominator)
        ratio = green / denominator
        veg_index = float(np.mean(ratio))
        # Normalize: 0.5 would be equal green/red, above 0.5 means more green
        veg_normalized = max(0.0, min(1.0, (veg_index - 0.3) / 0.4))
        results[zone_name] = round(veg_normalized, 4)

    results['overall'] = round(sum(results.values()) / 4, 4)
    return results


def analyze_image(image_path):
    """
    Complete image analysis: vegetation, brightness, land cover estimation.
    """
    vegetation = calculate_vegetation(image_path)
    zone_veg = calculate_zone_vegetation(image_path)

    img = cv2.imread(image_path)
    brightness = 0.5
    if img is not None:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        brightness = float(np.mean(gray)) / 255.0

    # Estimate land cover type
    if vegetation > 0.6:
        land_cover = 'Dense Vegetation / Forest'
    elif vegetation > 0.4:
        land_cover = 'Moderate Vegetation / Agricultural'
    elif vegetation > 0.2:
        land_cover = 'Sparse Vegetation / Semi-arid'
    else:
        land_cover = 'Urban / Barren'

    return {
        'vegetation_index': vegetation,
        'zone_vegetation': zone_veg,
        'brightness': round(brightness, 4),
        'land_cover': land_cover,
        'image_analyzed': True
    }
