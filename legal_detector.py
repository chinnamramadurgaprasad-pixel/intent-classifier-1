import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    # temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are a legal query detector.

Determine whether the user query belongs to legal domain.

Legal topics include:
- IPC sections
- Constitution articles
- FIR
- Divorce
- Tax law
- Criminal law
- Contracts
- Copyright
- Trademark
- Legal rights
- Court cases
- Government acts

Return ONLY one word:

LEGAL

or

UNKNOWN

Query:
{query}
""")

chain = prompt | llm

def detect_legal_query(query: str):
    response = chain.invoke({
    "query": query
    })

    print("Response:", response)
    print("Content:", response.content)
    print("Content Type:", type(response.content))

    content = response.content

    if isinstance(content, str):
        result = content.strip()

    elif isinstance(content, list):
        result = " ".join(str(item) for item in content).strip()

    else:
        result = str(content).strip()