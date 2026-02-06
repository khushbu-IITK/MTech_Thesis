import numpy as np

def calculate_depth_statistics(depth_map):
    """
    Calculate the minimum, maximum, and average depth values from the depth map 
    and print them.

    Args:
    - depth_map (np.array): The depth map (2D numpy array).
    """
    min_depth = np.min(depth_map)
    max_depth = np.max(depth_map)
    avg_depth = np.mean(depth_map)
    
    # Print the depth statistics
    print(f"Depth Map Statistics:")
    print(f"  Min Depth: {min_depth:.4f}")
    print(f"  Max Depth: {max_depth:.4f}")
    print(f"  Avg Depth: {avg_depth:.4f}")

