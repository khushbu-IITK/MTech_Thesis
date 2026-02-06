def assign_zones_to_frames(rows, cols, direction, num_frames=5):
    frames_zone_mappings = []

    for frame_idx in range(num_frames):
        zone_numbers = []
        zone_id = 1

        for r in range(rows):
            row_zones = []
            if direction == 'L2R':
                for c in range(cols):
                    row_zones.append(zone_id)
                    zone_id += 1
            elif direction == 'R2L':
                for c in range(cols):
                    row_zones.insert(0, zone_id)  # Prepend instead of append
                    zone_id += 1
            else:
                raise ValueError("Direction must be 'L2R' or 'R2L'")
            
            zone_numbers.append(row_zones)
        
        frames_zone_mappings.append(zone_numbers)

    return frames_zone_mappings

