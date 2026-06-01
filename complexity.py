def calculate_complexity(metadata):
    score = 0
    # multiple jurisdictions
    if len(metadata.jurisdiction) >= 2:
        score += 1

    # multiple intents
    if len(metadata.intent) >= 2:
        score += 1

    # temporal query
    if metadata.temporal:
        score += 1

    # final decision
    if score > 0:
        metadata.complexity = "complex"
        metadata.routing_decision = "complex"
    else:
        metadata.complexity = "simple"
        metadata.routing_decision = "simple"
    return metadata