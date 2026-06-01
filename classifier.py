import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schemas import ClassificationMetadata

load_dotenv()

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    # temperature=0
)

# parser
parser = PydanticOutputParser(
    pydantic_object=ClassificationMetadata
)

prompt = ChatPromptTemplate.from_template("""
You are a legal intent classifier.

Classify the query into:

domain:
- contract
- tort
- criminal
- IP
- family
- tax
- other

intent:
- definition
- comparison
- procedure
- case_lookup
- advice

jurisdiction:
Examples:
["IN"], ["US"], ["UK"], ["EU"]

temporal:
true if recent legal updates are required.

Return ONLY valid JSON.

Query:
{query}

{format_instructions}
""")

chain = prompt | llm | parser

def classify_query(query: str):
    response = chain.invoke({
        "query": query,
        "format_instructions": parser.get_format_instructions()
    })
    return response