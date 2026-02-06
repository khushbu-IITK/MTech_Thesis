import cv2
import numpy as np
import os

def zoning_with_overlay(frame, horz_zones, vert_zones, threshold_percent):
    height, width = frame.shape
    zone_height = height // vert_zones
    zone_width = width // horz_zones
    binary_result = np.zeros((horz_zones, vert_zones), dtype=int)

    base_frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    overlay = np.zeros_like(base_frame)

    for hz in range(horz_zones):
        for vz in range(vert_zones):
            y1 = vz * zone_height
            y2 = (vz + 1) * zone_height
            x1 = hz * zone_width
            x2 = (hz + 1) * zone_width

            subzone = frame[y1:y2, x1:x2]
            percent_white = np.sum(subzone == 255) * 100 / subzone.size
            percent_white = round(percent_white, 2)

            if percent_white > threshold_percent:
                binary_result[hz, vz] = 1
                color = (0, 255, 0)  # Green
            else:
                binary_result[hz, vz] = 0
                color = (0, 255, 255)  # Yellow

            overlay[y1:y2, x1:x2] = color
            cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 0, 0), 1)

            text = f"{percent_white:.2f}%"
            text_x = x1 + zone_width // 4
            text_y = y1 + zone_height // 2
            cv2.putText(
                overlay, text, (text_x, text_y),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                (0, 0, 0), 1, cv2.LINE_AA
            )

    alpha = 0.4
    blended = cv2.addWeighted(base_frame, 1.0, overlay, alpha, 0)
    return binary_result, blended

def run_zoning_from_array(binary_image, horz_zones=3, vert_zones=3, threshold=5.0, save_path="zoning_output.jpg"):
    """
    binary_image: input binary mask (2D NumPy array)
    """
    binary_result, overlay = zoning_with_overlay(binary_image, horz_zones, vert_zones, threshold)
    print("\n\n Binary zoning result:\n", binary_result)

    cv2.imwrite(save_path, overlay)
    print(f"\n\n Saved overlay image to: {save_path}")
    return binary_result, save_path

