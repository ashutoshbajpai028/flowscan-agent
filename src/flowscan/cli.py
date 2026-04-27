import argparse
import os
import sys
from .extractor.frame_sampler import extract_meaningful_frames

def main():
    parser = argparse.ArgumentParser(
        description="FlowScan: Generate user flow cross-combinations from product videos."
    )
    
    parser.add_argument(
        "action", 
        choices=["analyze"], 
        help="Action to perform"
    )
    parser.add_argument(
        "--video", 
        required=True, 
        help="Path to the product video file (.mp4, .mov)"
    )
    parser.add_argument(
        "--events", 
        help="Path to the events/service mapping sheet (.csv)"
    )
    parser.add_argument(
        "--output-dir", 
        default="./flowscan-output", 
        help="Directory to save extracted frames and final reports"
    )

    args = parser.parse_args()

    if args.action == "analyze":
        if not os.path.exists(args.video):
            print(f"Error: Video file '{args.video}' not found.")
            sys.exit(1)
            
        print(f"Starting FlowScan analysis on: {args.video}")
        
        # Ensure output directory exists
        frames_dir = os.path.join(args.output_dir, "frames")
        os.makedirs(frames_dir, exist_ok=True)
        
        print("Phase 2: Extracting meaningful UI transitions locally...")
        saved_frames = extract_meaningful_frames(args.video, frames_dir)
        print(f"Extraction complete. Saved {len(saved_frames)} meaningful frames to {frames_dir}")
        
        # Next up: Phase 3 (Vision Model Extraction) will go here.

if __name__ == "__main__":
    main()
