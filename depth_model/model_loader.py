# loads and stored depth model
import torch
from depth_model.config import ENCODER, MAX_DEPTH, MODEL_CONFIGS, CHECKPOINT_PATH, DEVICE
from depth_model.depth_anything_v2.dpt import DepthAnythingV2

def load_model():
    model = DepthAnythingV2(**{**MODEL_CONFIGS[ENCODER], 'max_depth': MAX_DEPTH})
    model.load_state_dict(torch.load(CHECKPOINT_PATH, map_location=DEVICE), strict=False)
    model.to(DEVICE)
    model.eval()
    return model


