def fuzzy_match_action(ui_label: str, events: list):
    """
    Given a UI action label (e.g. 'Upload Image') and a list of event dictionaries,
    find the best match based on simple text matching.
    """
    if not ui_label:
        return None
        
    best_match = None
    ui_lower = ui_label.lower()
    
    for event in events:
        label = str(event.get('UI Label', '')).lower()
        name = str(event.get('Event Name', '')).lower()
        
        # Simple substring matching logic
        if (label and (ui_lower in label or label in ui_lower)) or \
           (name and (ui_lower in name or name in ui_lower)):
            best_match = event
            break
            
    return best_match

def enrich_interactions(interactions: list, events_map: list) -> dict:
    """
    Takes the raw interactions and the events map, and returns mapped flows + gaps.
    """
    mapped_flows = []
    unmapped_actions = []
    
    for interaction in interactions:
        action_type = interaction.get('action', '')
        element = interaction.get('element', '')
        
        search_term = element if element else action_type
        match = fuzzy_match_action(search_term, events_map)
        
        enriched = interaction.copy()
        if match:
            enriched['event_mapping'] = match
            mapped_flows.append(enriched)
        else:
            enriched['event_mapping'] = None
            unmapped_actions.append(enriched)
            mapped_flows.append(enriched)
            
    return {
        "enriched_interactions": mapped_flows,
        "gaps": unmapped_actions
    }
