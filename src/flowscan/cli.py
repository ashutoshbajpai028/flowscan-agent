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
        choices=["analyze", "generate-theoretical"], 
        help="Action to perform"
    )
    parser.add_argument(
        "--video", 
        help="Path to the product video file (.mp4, .mov) (Required for analyze)"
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
        if not args.video or not os.path.exists(args.video):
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
        print("Phase 3: Multimodal Vision Extraction...")
        from .extractor.vision_agent import analyze_frames
        interactions = analyze_frames(saved_frames)
        
        import json
        raw_output_path = os.path.join(args.output_dir, "raw_interactions.json")
        with open(raw_output_path, "w") as f:
            json.dump(interactions, f, indent=2)
        print(f"Vision extraction complete. Saved to {raw_output_path}")

        # Phase 4: Enrichment & Mapping Engine
        print("Phase 4: Enriching interactions with Events Map...")
        from .mapping.sheet_parser import parse_events_sheet
        from .mapping.event_matcher import enrich_interactions
        
        events_map = []
        if args.events and os.path.exists(args.events):
            events_map = parse_events_sheet(args.events)
        
        enrichment_results = enrich_interactions(interactions, events_map)
        
        with open(os.path.join(args.output_dir, "mapped_flows.json"), "w") as f:
            json.dump(enrichment_results["enriched_interactions"], f, indent=2)
            
        with open(os.path.join(args.output_dir, "gaps.json"), "w") as f:
            json.dump(enrichment_results["gaps"], f, indent=2)
            
        # Phase 5: Combinations Engine
        print("Phase 5: Generating cross-combinations...")
        from .combinations.engine import build_flow_graph, generate_scenarios
        graph = build_flow_graph(enrichment_results["enriched_interactions"])
        scenarios = generate_scenarios(graph)
        
        with open(os.path.join(args.output_dir, "scenarios.json"), "w") as f:
            json.dump(scenarios, f, indent=2)
            
        # Phase 6: Output Generation
        print("Phase 6: Generating output artifacts...")
        from .outputs.mermaid import generate_mermaid_diagram
        mermaid_md = generate_mermaid_diagram(graph)
        
        with open(os.path.join(args.output_dir, "flow_diagram.md"), "w") as f:
            f.write(mermaid_md)
            
        print(f"✅ FlowScan Complete. All artifacts saved to {args.output_dir}")

    elif args.action == "generate-theoretical":
        if not args.events or not os.path.exists(args.events):
            print(f"Error: Events CSV file '{args.events}' not found.")
            sys.exit(1)
            
        print(f"Starting Theoretical Flow Generation from: {args.events}")
        os.makedirs(args.output_dir, exist_ok=True)
        
        from .mapping.sheet_parser import parse_events_sheet
        from .combinations.theoretical_engine import build_theoretical_graph, generate_theoretical_scenarios
        from .outputs.mermaid import generate_mermaid_diagram
        
        events_map = parse_events_sheet(args.events)
        graph, services = build_theoretical_graph(events_map)
        scenarios = generate_theoretical_scenarios(graph, services)
        
        import json
        with open(os.path.join(args.output_dir, "theoretical_scenarios.json"), "w") as f:
            json.dump(scenarios, f, indent=2)
            
        mermaid_md = generate_mermaid_diagram(graph)
        with open(os.path.join(args.output_dir, "theoretical_diagram.md"), "w") as f:
            f.write(mermaid_md)
            
        print(f"✅ Theoretical scenarios generated. Saved to {args.output_dir}")

if __name__ == "__main__":
    main()
