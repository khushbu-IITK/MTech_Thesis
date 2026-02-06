from pathlib import Path
import torch

# General
INPUT_FOLDER = Path("Inputs/")
VALID_EXTS = ('.png', '.jpeg', '.jpg', '.JPG', '.HEIC')

# Segmentation
SEG_MODEL_PATH = Path("Segmentation/checkpoints/best.pt")
SEG_OUTPUT_FOLDER = Path("Outputs/segmentation/")

# Depth
DEPTH_OUTPUT_FOLDER = Path("Outputs/depth/")
SUMMARY_CSV = Path("Outputs/output_time_summary_segDepth.csv")

# Depth model-specific
ENCODER = 'vits'
DATASET = 'vkitti'
MAX_DEPTH = 80
DEPTH_MODEL_PATH = Path(f'depth_model/checkpoints/depth_anything_v2_metric_{DATASET}_{ENCODER}.pth')
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
MODEL_CONFIGS = {
    'vits': {'encoder': 'vits', 'features': 64, 'out_channels': [48, 96, 192, 384]}
}

# Zonal-Result
Zone_OVERLAY_OUTPUT_FOLDER = Path("Outputs/zoning/")