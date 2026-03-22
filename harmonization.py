"""
Spatial Harmonization Module - Zone-based mapping and spatial analysis.
Maps cities to lat/lng zones and handles grid-based spatial harmonization.
"""

# City to coordinates mapping (Indian cities)
CITY_COORDS = {
    'delhi': (28.6139, 77.2090),
    'mumbai': (19.0760, 72.8777),
    'bengaluru': (12.9716, 77.5946),
    'bangalore': (12.9716, 77.5946),
    'ahmedabad': (23.0225, 72.5714),
    'pune': (18.5204, 73.8567),
    'chennai': (13.0827, 80.2707),
    'kolkata': (22.5726, 88.3639),
    'hyderabad': (17.3850, 78.4867),
    'patna': (25.6093, 85.1376),
    'lucknow': (26.8467, 80.9462),
    'chandigarh': (30.7333, 76.7794),
    'gaya': (24.7955, 84.9994),
    'raipur': (21.2514, 81.6296),
    'jaipur': (26.9124, 75.7873),
    'surat': (21.1702, 72.8311),
    'vadodara': (22.3072, 73.1812),
    'indore': (22.7196, 75.8577),
    'nagpur': (21.1458, 79.0882),
    'visakhapatnam': (17.6868, 83.2185),
    'bhopal': (23.2599, 77.4126),
    'guwahati': (26.1445, 91.7362),
    'thiruvananthapuram': (8.5241, 76.9366),
    'faridabad': (28.4089, 77.3178),
    'gurugram': (28.4595, 77.0266),
    'gandhinagar': (23.2156, 72.6369),
    'rajkot': (22.3039, 70.8022),
    'kochi': (9.9312, 76.2673),
    'coimbatore': (11.0168, 76.9558),
    'varanasi': (25.3176, 82.9739),
    'agra': (27.1767, 78.0081),
    'noida': (28.5355, 77.3910),
    'ghaziabad': (28.6692, 77.4538),
    'thane': (19.2183, 72.9781),
    'bhubaneswar': (20.2961, 85.8245),
    'ranchi': (23.3441, 85.3096),
    'dehradun': (30.3165, 78.0322),
    'shimla': (31.1048, 77.1734),
    'srinagar': (34.0837, 74.7973),
    'jammu': (32.7266, 74.8570),
    'amritsar': (31.6340, 74.8723),
    'jodhpur': (26.2389, 73.0243),
    'udaipur': (24.5854, 73.7125),
    'mysuru': (12.2958, 76.6394),
    'mangalore': (12.9141, 74.8560),
    'hubli': (15.3647, 75.1240),
    'nashik': (19.9975, 73.7898),
    'aurangabad': (19.8762, 75.3433),
    'solapur': (17.6599, 75.9064),
    'navi mumbai': (19.0330, 73.0297),
}

# Zone definitions: lat/lng grid-based
ZONE_GRID = {
    'Z1_N': {'lat_min': 28, 'lat_max': 36, 'lng_min': 72, 'lng_max': 82, 'name': 'North India'},
    'Z2_NE': {'lat_min': 22, 'lat_max': 28, 'lng_min': 82, 'lng_max': 97, 'name': 'North-East India'},
    'Z3_W': {'lat_min': 18, 'lat_max': 28, 'lng_min': 68, 'lng_max': 78, 'name': 'Western India'},
    'Z4_C': {'lat_min': 18, 'lat_max': 28, 'lng_min': 78, 'lng_max': 86, 'name': 'Central India'},
    'Z5_S': {'lat_min': 8, 'lat_max': 18, 'lng_min': 72, 'lng_max': 82, 'name': 'South-West India'},
    'Z6_SE': {'lat_min': 8, 'lat_max': 18, 'lng_min': 78, 'lng_max': 88, 'name': 'South-East India'},
}


def assign_zone(lat, lng):
    """Assign a zone based on latitude and longitude."""
    for zone_id, bounds in ZONE_GRID.items():
        if (bounds['lat_min'] <= lat <= bounds['lat_max'] and
                bounds['lng_min'] <= lng <= bounds['lng_max']):
            return zone_id
    return 'Z_UNKNOWN'


def get_zone_name(zone_id):
    """Get the human-readable zone name."""
    if zone_id in ZONE_GRID:
        return ZONE_GRID[zone_id]['name']
    return 'Unknown Region'


def city_to_coords(city_name):
    """Map a city name to approximate latitude/longitude."""
    key = city_name.strip().lower()
    if key in CITY_COORDS:
        return CITY_COORDS[key]
    # Fuzzy match
    for stored_city, coords in CITY_COORDS.items():
        if key in stored_city or stored_city in key:
            return coords
    # Default to Delhi if city not found
    return (28.6139, 77.2090)


def get_city_zone(city_name):
    """Get zone assignment for a city."""
    lat, lng = city_to_coords(city_name)
    zone = assign_zone(lat, lng)
    zone_name = get_zone_name(zone)
    return {
        'city': city_name,
        'latitude': lat,
        'longitude': lng,
        'zone': zone,
        'zone_name': zone_name
    }


def divide_image_zones(image_shape):
    """Divide an image into 4 quadrant zones for analysis."""
    h, w = image_shape[:2]
    mid_h, mid_w = h // 2, w // 2
    zones = {
        'NW': {'y1': 0, 'y2': mid_h, 'x1': 0, 'x2': mid_w},
        'NE': {'y1': 0, 'y2': mid_h, 'x1': mid_w, 'x2': w},
        'SW': {'y1': mid_h, 'y2': h, 'x1': 0, 'x2': mid_w},
        'SE': {'y1': mid_h, 'y2': h, 'x1': mid_w, 'x2': w},
    }
    return zones


def harmonize_data(city_name=None, lat=None, lng=None):
    """Perform spatial harmonization for given input."""
    if city_name:
        coords = city_to_coords(city_name)
        lat, lng = coords

    if lat is None or lng is None:
        lat, lng = 28.6139, 77.2090  # Default to Delhi

    zone = assign_zone(lat, lng)
    zone_name = get_zone_name(zone)

    return {
        'latitude': lat,
        'longitude': lng,
        'zone': zone,
        'zone_name': zone_name,
        'grid_cell': f"{int(lat)}_{int(lng)}",
        'resolution': '1x1_degree'
    }
