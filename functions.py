def filter_by_bbox(states, min_lat, max_lat, min_lon, max_lon):
    """Filter aircraft by bounding box"""
    result = []
    for s in states:
        lat = s[6]
        lon = s[5]
        if lat is None or lon is None:
            continue
        if min_lat <= lat <= max_lat and min_lon <= lon <= max_lon:
            result.append(s)
    return result