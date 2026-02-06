import numpy as np
import cv2

def threshold_depth_map(depth_map, D_Thre):
    """
    Perform thresholding on the corrected depth map. 
    The output is a binary mask where 1 represents areas above the threshold.
    """
    # Threshold the depth map based on the threshold D_Thre
    binary_depth = np.where(depth_map > D_Thre, 0, 1).astype(np.uint8)
    return binary_depth

def generate_intersection_binary_mask(seg_mask, depth_map, D_Thre=10):
    """
    Generate a binary mask that represents the intersection 
    between the segmentation mask and the thresholded depth map.
    """
    binary_depth = threshold_depth_map(depth_map, D_Thre)
    seg_mask = np.array(seg_mask)
    intersection_mask = binary_depth * seg_mask
    return intersection_mask
