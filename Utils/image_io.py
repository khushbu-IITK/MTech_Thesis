# Handles image read/write

import cv2

def load_image(path):
    return cv2.imread(path)

def save_image(img, path):
    cv2.imwrite(path, img)
