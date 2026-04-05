from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Load DB
db = FAISS.load_local(
    "cv_index",
    OpenAIEmbeddings(),
    allow_dangerous_deserialization=True
)

# LLM
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0,
    max_tokens=300
)
llm = ChatOpenAI(temperature=0)

print("🤖 CV Assistant Ready! (type 'exit' to quit)\n")

while True:
    query = input("You: ")
    if query.lower() == "exit":
        break

    # Retrieve relevant parts
    docs = db.max_marginal_relevance_search(query, k=6, fetch_k=10)
    context = "\n".join([d.page_content for d in docs])

    # Strict prompt
    prompt = f"""
You are a CV assistant.

Answer based on the CV context below.

Important rules:
- The answer MAY require combining multiple parts of the CV
- If a company is mentioned in the question, prioritize finding that company in the CV
- Be flexible in matching wording (e.g., "what does he do" = responsibilities)

If the information truly does not exist, say: "Not mentioned in CV".

CV Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)

    print("\nBot:", response.content, "\n")