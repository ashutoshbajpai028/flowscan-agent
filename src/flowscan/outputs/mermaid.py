import networkx as nx

def generate_mermaid_diagram(graph: nx.DiGraph) -> str:
    """
    Generates a Mermaid.js flow diagram from a NetworkX DiGraph.
    """
    lines = ["graph TD"]
    
    # We need to sanitize node names for mermaid (remove spaces and special chars for IDs)
    def clean_id(name):
        return "".join(c if c.isalnum() else "_" for c in str(name))
        
    for source, target, data in graph.edges(data=True):
        source_id = clean_id(source)
        target_id = clean_id(target)
        label = data.get('label', '')
        
        # Add node definitions with display labels
        lines.append(f"    {source_id}[\"{source}\"]")
        lines.append(f"    {target_id}[\"{target}\"]")
        
        # Add edge
        lines.append(f"    {source_id} -->|\"{label}\"| {target_id}")
        
    return "\n".join(lines)
