from preprocess import preprocess_query
from legal_detector import detect_legal_query
from classifier import classify_query
from complexity import calculate_complexity
from test_cases import test_queries

for test in test_queries:
    print("=" * 50)
    query = test["query"]
    print("QUERY:")
    print(query)
    cleaned = preprocess_query(query)
    legal_status = detect_legal_query(cleaned)

    # UNKNOWN CASE
    if legal_status == "UNKNOWN":
        print("\nRESULT:")
        print("UNKNOWN QUERY")
        continue
    metadata = classify_query(cleaned)
    metadata = calculate_complexity(metadata)
    print("\nRESULT:")
    print(metadata)
    print("\nEXPECTED:")
    print(test["expected"])