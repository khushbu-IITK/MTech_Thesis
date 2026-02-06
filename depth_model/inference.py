# Runs depth estimation, returns depth map
import cv2
import numpy as np
from config import DEVICE, MAX_DEPTH
import torch
def run_depth_estimation(model, image):
    # Convert BGR to RGB if needed
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    with torch.no_grad():
        depth = model.infer_image(image_rgb)
    corrected = 0.3835 * depth + 0.6082
    return corrected

