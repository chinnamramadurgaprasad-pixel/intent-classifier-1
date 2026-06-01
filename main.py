from fastapi import FastAPI
from pydantic import BaseModel
from preprocess import preprocess_query
from legal_detector import detect_legal_query
from classifier import classify_query
from complexity import calculate_complexity
from router import route_query

app = FastAPI()

class QueryInput(BaseModel):
    query: str


@app.get("/")
def home():
    return {
        "message": "Legal Query Classification API is running"
    }


@app.get("/classify")
def classify_get(query: str):
    cleaned_query = preprocess_query(query)
    legal_status = detect_legal_query(cleaned_query)
    
    if legal_status == "UNKNOWN":
        return {
            "status": "unknown",
            "message": "Query does not belong to legal domain"
        }
    metadata = classify_query(cleaned_query)
    metadata = calculate_complexity(metadata)
    route = route_query(metadata)

    return {
        "status": "success",
        "metadata": metadata.dict(),
        "route": route
    }

@app.post("/classify")
def classify(input_data: QueryInput):
    # Step 1: preprocess
    cleaned_query = preprocess_query(input_data.query)

    # Step 2: detect legal query
    legal_status = detect_legal_query(cleaned_query)

    # Step 3: reject non-legal queries
    if legal_status == "UNKNOWN":
        return {
            "status": "unknown",
            "message": "Query does not belong to legal domain"
        }

    # Step 4: classify query
    metadata = classify_query(cleaned_query)

    # Step 5: calculate complexity
    metadata = calculate_complexity(metadata)

    # Step 6: routing
    route = route_query(metadata)

    # Step 7: final response
    return {
        "status": "success",
        "metadata": metadata.dict(),
        "route": route
    }