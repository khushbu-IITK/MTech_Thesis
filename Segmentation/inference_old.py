# It runs segmentation and return masks

import cv2
import numpy as np
from Segmentation.model import load_segmentation_model

model = None

def run_segmentation(image, model_path):
    global model
    if model is None:
        model = load_segmentation_model(model_path)

    h, w = image.shape[:2]
    results = model.predict(source=image, imgsz=max(h, w), verbose=False)
    mask = np.zeros((h, w), dtype=np.uint8)

    for r in results:
        for seg in r.masks.xy if r.masks else []:
            seg_np = np.array(seg, dtype=np.int32).reshape((-1, 1, 2))
            cv2.fillPoly(mask, [seg_np], color=255)

    return cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

