# It loads and stores YOLO11 seg model

from ultralytics import YOLO

def load_segmentation_model(path):
    return YOLO(path)
