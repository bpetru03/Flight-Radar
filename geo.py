class GeoComponent:
    def get_bbox(self):
        raise NotImplementedError

    def get_sectors(self):
        return {}

    def add_child(self, component):
        raise NotImplementedError

    def get_children(self):
        return []


class Sector(GeoComponent):
    def __init__(self, name, polygon):
        self.name = name
        self.polygon = polygon

    def get_bbox(self):
        lats = [p[0] for p in self.polygon]
        lons = [p[1] for p in self.polygon]
        return {
            "min_lat": min(lats),
            "max_lat": max(lats),
            "min_lon": min(lons),
            "max_lon": max(lons),
        }

    def add_child(self, component):
        raise TypeError("Sector cannot have children")

    def get_children(self):
        return []


class Continent(GeoComponent):
    def __init__(self, name):
        self.name = name
        self.sectors = {}

    def add_sector(self, sector):
        self.sectors[sector.name] = sector

    def add_child(self, component):
        self.sectors[component.name] = component

    def get_children(self):
        return list(self.sectors.values())

    def get_sectors(self):
        return self.sectors

    def get_bbox(self):
        lats, lons = [], []
        for s in self.sectors.values():
            b = s.get_bbox()
            lats += [b["min_lat"], b["max_lat"]]
            lons += [b["min_lon"], b["max_lon"]]
        return {
            "min_lat": min(lats),
            "max_lat": max(lats),
            "min_lon": min(lons),
            "max_lon": max(lons),
        }