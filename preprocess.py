import re

def preprocess_query(query: str):
    # remove spaces
    query = query.strip()
    # normalize spaces
    query = re.sub(r"\s+", " ", query)
    return query