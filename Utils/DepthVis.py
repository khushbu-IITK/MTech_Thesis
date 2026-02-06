import cv2
import numpy as np
import matplotlib.pyplot as plt

def visualize_and_save_depth_map(depth_map, output_path):
    """
    Visualizes the corrected depth map using a colormap and saves it as an image with a color bar.
    The depth values are floating-point and are mapped to a colormap for visualization.

    Args:
    - depth_map (np.array): The corrected depth map (2D numpy array with float values).
    - output_path (str): Path to save the visualized depth map.
    """
    # Normalize the depth map to the range [0, 255] for visualization.
    # Use min-max normalization to scale depth values to 0-1
    min_depth = np.min(depth_map)
    max_depth = np.max(depth_map)
    
    # Normalize to range [0, 255] for visualization purposes
    normalized_depth = (depth_map - min_depth) / (max_depth - min_depth)
    normalized_depth = np.uint8(normalized_depth)  # Convert to uint8 for visualization

    # Apply a colormap to the depth map for better visualization
    colored_depth = cv2.applyColorMap(normalized_depth, cv2.COLORMAP_JET)

    # Create a figure with a color bar
    plt.figure(figsize=(8, 6))
    plt.imshow(colored_depth)
    
    # Add a color bar to indicate depth values
    cbar = plt.colorbar()
    cbar.set_label('Depth Value')

    # Save the visualized depth map with the color bar
    plt.savefig(output_path, bbox_inches='tight', pad_inches=0.1, dpi=300)
    plt.close()
    
    print(f"✅ Saved visualized depth map with color bar at {output_path}")

