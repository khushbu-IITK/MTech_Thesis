import numpy as np
import cv2

def threshold_depth_map(depth_map, D_Thre):
    """
    Perform thresholding on the corrected depth map. 
    The output is a binary mask where 1 represents areas above the threshold.
    """
    # Threshold the depth map based on the threshold D_Thre
    binary_depth = np.where(depth_map > D_Thre, 0, 1).astype(np.uint8)
    cv2.imwrite('../binary_depth_map.png',binary_depth*255)
    return binary_depth

def generate_intersection_binary_mask(seg_mask, depth_map, D_Thre=10):
    """
    Generate a binary mask that represents the intersection 
    between the segmentation mask and the thresholded depth map.
    """
    binary_depth = threshold_depth_map(depth_map, D_Thre)
    print("Original Seg mask range")
    seg_mask = np.array(seg_mask)
    print("Min: ", np.min(seg_mask))
    print("Max: ", np.max(seg_mask))
    print("Avg: ", np.mean(seg_mask))
    seg_mask_ = seg_mask*255
    print("After multiplying to 255 Seg mask range: ")
    print("Min: ", np.min(seg_mask_))
    print("Max: ", np.max(seg_mask_))     
    print("Avg: ", np.mean(seg_mask_))
    # Perform the intersection of both binary masks    
    print("\nmask range for Binary Depth Map: ")
    print("Min: ", np.min(binary_depth))
    print("Max: ", np.max(binary_depth))     
    print("Avg: ", np.mean(binary_depth))   
    intersection_mask_ = binary_depth * seg_mask
    bitwise = cv2.bitwise_and(seg_mask, binary_depth)
    print("\nRANGE FOR bitwise : ")
    print("Min: ", np.min(bitwise))
    print("Max: ", np.max(bitwise))     
    print("Avg: ", np.mean(bitwise))
    print("\nRANGE FOR INTERSECTION_mask : ")
    print("Min: ", np.min(intersection_mask_))
    print("Max: ", np.max(intersection_mask_))    
    print("Avg: ", np.mean(intersection_mask_))
    return intersection_mask_ , bitwise*255

