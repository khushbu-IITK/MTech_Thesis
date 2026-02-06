# Stores configuration details
from pathlib import Path
import torch
import os 
ENCODER = 'vits'
DATASET = 'vkitti'        # or 'hypersim'
MAX_DEPTH = 80            # or 20 for indoor

MODEL_CONFIGS = {
    'vits': {'encoder': 'vits', 'features': 64, 'out_channels': [48, 96, 192, 384]}
}

DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'

INPUT_FOLDER = Path('inputs/')
OUTPUT_FOLDER = Path('outputs/')
CHECKPOINT_PATH = os.path.join(os.path.dirname(__file__), f'checkpoints/depth_anything_v2_metric_{DATASET}_{ENCODER}.pth') 

OUTPUT_CSV = Path('inference_times.csv')

VALID_EXTS = ('.png', '.jpeg', '.jpg', '.JPG', '.HEIC')

