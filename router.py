def route_query(metadata):
    if metadata.routing_decision == "simple":
        return "Send to Simple Legal RAG"
    return "Send to Multi-Agent Legal System"