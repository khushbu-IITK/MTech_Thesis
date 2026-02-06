# utils/zone_mapper.py

from datetime import datetime

class ZoneMapper:
    def __init__(self, horz_zones, vert_zones):
        self.horz_zones = horz_zones
        self.vert_zones = vert_zones
        self.frames_data = []
        self.timestamps = []

    def assign_zones(self, direction):
        zone_map = []
        if direction == 'left_to_right':
            zone_numbers = list(range(1, self.horz_zones + 1))
        else:
            zone_numbers = list(range(self.horz_zones, 0, -1))

        for v in range(self.vert_zones):
            row = []
            for h in zone_numbers:
                row.append(h)
            zone_map.append(row)
        return zone_map

    def add_frame(self, direction):
        zone_map = self.assign_zones(direction)
        self.frames_data.append(zone_map)
        self.timestamps.append(datetime.now())
        if len(self.frames_data) > 5:
            self.frames_data.pop(0)
            self.timestamps.pop(0)

    def cumulative_zone_sequence(self):
        cumulative_result = {}
        for frame_idx, zone_map in enumerate(self.frames_data):
            num_zones_to_pick = frame_idx + 1
            for v_idx in range(self.vert_zones):
                if v_idx not in cumulative_result:
                    cumulative_result[v_idx] = []
                row = zone_map[v_idx]
                cumulative_result[v_idx].extend(row[:num_zones_to_pick])
        return cumulative_result, self.timestamps[0] if self.timestamps else None

