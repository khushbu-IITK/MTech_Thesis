import os
import cv2
import pandas as pd
from pathlib import Path
import numpy as np

from Segmentation.inference import run_segmentation
from depth_model.model_loader import load_model as load_depth_model
from depth_model.inference import run_depth_estimation
from Utils.image_io import load_image, save_image
from Utils.timer import Timer
from Utils.thresholding import threshold_depth_map, generate_intersection_binary_mask
from Utils.depth_stats import calculate_depth_statistics
from Utils.DepthVis import visualize_and_save_depth_map
from Utils.zoning import run_zoning_from_array


from config import (
    SEG_MODEL_PATH, DEPTH_MODEL_PATH,
    INPUT_FOLDER, SEG_OUTPUT_FOLDER,
    DEPTH_OUTPUT_FOLDER, SUMMARY_CSV,
    VALID_EXTS, Zone_OVERLAY_OUTPUT_FOLDER
)

def main():
    # Load both models
    depth_model = load_depth_model()
    print("\nDepth model loaded.")
    
    print("Segmentation model will be loaded during inference.")

    SEG_OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    DEPTH_OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    Zone_OVERLAY_OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    results = []

    for img_path in INPUT_FOLDER.iterdir():
        if img_path.suffix.lower() not in VALID_EXTS:
            continue

        image = cv2.imread(str(img_path))
        if image is None:
            print(f" Couldn't read image: {img_path.name}")
            continue
        with Timer(f"\nTotal Time for {img_path.name}") as total_timer:
            # --- Run Segmentation ---
            with Timer(f"\nSegmentation: {img_path.name}") as seg_timer:
                seg_mask = run_segmentation(image, SEG_MODEL_PATH)

            seg_out_path = SEG_OUTPUT_FOLDER / f"{img_path.stem}_Segmentation.png"
            save_image(seg_mask,str(seg_out_path))
            print(f"\n\nSaved segmentation: {seg_out_path.name}")

            # --- Run Depth ---
            with Timer(f"\nDepth Estimation: {img_path.name}") as depth_timer:
                depth_map = run_depth_estimation(depth_model, image)
                calculate_depth_statistics(depth_map)

            #depth_out_path = DEPTH_OUTPUT_FOLDER / f"{img_path.stem}_Depth.png"
            #visualize_and_save_depth_map(depth_map,str(depth_out_path))
            #print(f"\n\nSaved depth: {depth_out_path.name}")
            
            # --- Thresholding Depth Map ---
            D_Thre = 5
            # --- Generate Intersection Binary Mask ---
            intersection_mask = generate_intersection_binary_mask(seg_mask, depth_map,D_Thre)
            #final_mask_out_path = f"{img_path.stem}_thresholding.png"            
            final_mask_out_path = SEG_OUTPUT_FOLDER /f"{img_path.stem}_After_Thresholding.png"
            save_image(intersection_mask,final_mask_out_path)
            
            # --- Zonning the Intersection Mask ---
            zone_matrix, saved_overlay_path = run_zoning_from_array(
        				binary_image=intersection_mask,
        			horz_zones=20,vert_zones=4,threshold=3.0,  save_path=f"{Zone_OVERLAY_OUTPUT_FOLDER}/{img_path.stem}_zoning_overlay.jpg"    )
        
        results.append([
            img_path.name,
            f"{seg_timer.elapsed:.4f}",
            f"{depth_timer.elapsed:.4f}",
            f"{total_timer.elapsed:.4f}"
        ])
        

    # --- Save Summary ---
    if results:
        df = pd.DataFrame(results, columns=["Image", "Segmentation Time (s)", "Depth Time (s)", "Total Time (s)"])
        df.to_csv(SUMMARY_CSV, index=False)
        print(f"\n✅ Output summary saved: {SUMMARY_CSV}")
    else:
        print("\n⚠️ No valid images were processed.")

if __name__ == "__main__":

    main()

