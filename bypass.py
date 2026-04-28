import json
import os
from src.flowscan.mapping.sheet_parser import parse_events_sheet
from src.flowscan.mapping.event_matcher import enrich_interactions
from src.flowscan.combinations.engine import build_flow_graph, generate_scenarios
from src.flowscan.outputs.mermaid import generate_mermaid_diagram

def main():
    output_dir = "./flowscan-output"
    raw_output_path = os.path.join(output_dir, "raw_interactions.json")
    
    print("Skipping Vision Extraction. Loading existing raw_interactions.json...")
    with open(raw_output_path, "r") as f:
        interactions = json.load(f)

    print("Phase 4: Enriching interactions with Events Map...")
    events_map = parse_events_sheet("./real_events.csv")
    
    enrichment_results = enrich_interactions(interactions, events_map)
    
    with open(os.path.join(output_dir, "mapped_flows.json"), "w") as f:
        json.dump(enrichment_results["enriched_interactions"], f, indent=2)
        
    with open(os.path.join(output_dir, "gaps.json"), "w") as f:
        json.dump(enrichment_results["gaps"], f, indent=2)
        
    print("Phase 5: Generating cross-combinations...")
    graph = build_flow_graph(enrichment_results["enriched_interactions"])
    scenarios = generate_scenarios(graph)
    
    with open(os.path.join(output_dir, "scenarios.json"), "w") as f:
        json.dump(scenarios, f, indent=2)
        
    print("Phase 6: Generating output artifacts...")
    mermaid_md = generate_mermaid_diagram(graph)
    
    with open(os.path.join(output_dir, "flow_diagram.md"), "w") as f:
        f.write(mermaid_md)
        
    print(f"✅ FlowScan Complete. All artifacts saved to {output_dir}")

if __name__ == "__main__":
    main()
