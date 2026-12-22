def current(events):
    state = {}
    for event in events:
        entity = event.get("entity_id","")
        if "." not in entity:
            raise ValueError("invalid entity id")
        state[entity] = event["state"]
    return state
