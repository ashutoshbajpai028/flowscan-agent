import networkx as nx

def build_flow_graph(enriched_interactions: list) -> nx.DiGraph:
    """
    Builds a directed graph from the enriched interactions.
    Nodes are screens, edges are actions/events.
    """
    G = nx.DiGraph()
    
    for i in range(len(enriched_interactions) - 1):
        current = enriched_interactions[i]
        
        source = current.get('screen')
        target = current.get('result_screen')
        action = current.get('action')
        element = current.get('element')
        mapping = current.get('event_mapping')
        
        # Avoid self-loops for simple scrolling/hovering if it doesn't change state meaningfully
        if source and target and source != target:
            edge_label = f"{action} {element}"
            if mapping:
                edge_label = mapping.get('Event Name', edge_label)
                
            G.add_edge(source, target, label=edge_label, mapping=mapping)
            
    return G

def generate_scenarios(graph: nx.DiGraph) -> list:
    """
    Finds all simple paths from entry nodes to leaf nodes.
    """
    entry_nodes = [node for node, in_degree in graph.in_degree() if in_degree == 0]
    leaf_nodes = [node for node, out_degree in graph.out_degree() if out_degree == 0]
    
    scenarios = []
    
    for start in entry_nodes:
        for end in leaf_nodes:
            # Generate all simple paths
            try:
                paths = list(nx.all_simple_paths(graph, start, end))
                for path in paths:
                    scenarios.append({
                        "start": start,
                        "end": end,
                        "path": path
                    })
            except nx.NetworkXNoPath:
                continue
                
    return scenarios
