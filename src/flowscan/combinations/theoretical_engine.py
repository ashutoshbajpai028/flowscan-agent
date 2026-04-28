import networkx as nx

def build_theoretical_graph(events_map):
    """
    Builds a massive permutations graph mapping services to all their theoretical action combinations.
    """
    G = nx.DiGraph()
    
    # Group by service
    services = {}
    for data in events_map:
        srv = data.get("Service Slug")
        event_slug = data.get("Event Name")
        if not srv or not event_slug:
            continue
            
        if srv not in services:
            services[srv] = []
        # Add the full data block to the list
        data['slug'] = event_slug
        services[srv].append(data)
        
    for service, actions in services.items():
        # Identify entry nodes (any action with 'view' in it)
        entries = [a for a in actions if 'view' in a['slug'].lower()]
        
        # If no view action exists, we create a virtual entry or just use the first action
        if not entries and actions:
            entries = [actions[0]]
            
        non_entries = [a for a in actions if a not in entries]
        
        # Build graph for this service subgraph
        # Node format: ServiceName::EventSlug
        for entry in entries:
            entry_node = f"{service}::{entry['slug']}"
            # Connect the overarching Service category to the entry point
            G.add_edge(service, entry_node)
            
            for action in non_entries:
                action_node = f"{service}::{action['slug']}"
                # Add path from entry to action (e.g. view -> delete)
                G.add_edge(entry_node, action_node)
                
                # To create cross-combinations (deeper paths), let's connect
                # state-modifying actions (create/edit) to concluding actions (delete/download/share)
                is_modifier = any(x in action['slug'].lower() for x in ['create', 'edit', 'add', 'generate'])
                if is_modifier:
                    for later_action in non_entries:
                        is_concluder = any(x in later_action['slug'].lower() for x in ['delete', 'download', 'share'])
                        if is_concluder:
                            later_node = f"{service}::{later_action['slug']}"
                            G.add_edge(action_node, later_node)
                            
    return G, list(services.keys())

def generate_theoretical_scenarios(G, service_list):
    """
    Finds all logical paths from the Service root down to the leaf actions.
    """
    scenarios = []
    
    for srv in service_list:
        if srv in G:
            # Find all leaves in this service's subgraph
            descendants = nx.descendants(G, srv)
            leaves = [n for n in descendants if G.out_degree(n) == 0]
            
            for leaf in leaves:
                # Get every unique combination of getting to that leaf
                paths = list(nx.all_simple_paths(G, srv, leaf))
                for path in paths:
                    scenarios.append({
                        "service": srv,
                        "scenario_length": len(path) - 1, # minus root
                        "flow": path
                    })
                    
    return scenarios
