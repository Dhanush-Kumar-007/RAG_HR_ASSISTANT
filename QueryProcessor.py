import logging
import os
from time import perf_counter

UNKNOWN = "I cannot answer from the available policy excerpts."

def retrieve(query):
    from embedder import embed_User_query
    from vectorstore import search_in_pinecone
    return search_in_pinecone(embed_User_query(query))

def generate(query, context):
    from llm import query_llm_with_context
    return query_llm_with_context(query, context)

def process_user_query(query: str, search=retrieve, answer=generate) -> str:
    start = perf_counter()
    passages = []
    status = "error"
    try:
        passages = [s.strip() for s in search(query) if s and s.strip()][:4]
        if not passages:
            status = "empty"
            return UNKNOWN
        context = "\n\n".join(f"[{i}] {s}" for i, s in enumerate(passages, 1))
        response = answer(query, context)
        if not response or not response.strip():
            status = "empty_answer"
            return UNKNOWN
        status = "ok"
        return response
    finally:
        logging.getLogger(__name__).info("rag status=%s chunks=%d latency_ms=%.2f",
            status, len(passages), (perf_counter()-start)*1000)

if __name__ == "__main__":
    if os.getenv("ENABLE_CLI", "true").lower() == "true":
        print("==================================================")
        print("   HR Policy RAG Chatbot (Powered by Gemini)   ")
        print("==================================================")
        print("Type your questions below. Type 'exit' or 'quit' to exit.\n")
        
        while True:
            try:
                user_query = input("You: ").strip()
                if not user_query:
                    continue
                if user_query.lower() in ["exit", "quit"]:
                    print("Goodbye!")
                    break
                    
                print("\n[Thinking...]")
                response = process_user_query(user_query)
                print(response)
                print("\n" + "-"*50 + "\n")
            except (KeyboardInterrupt, EOFError):
                print("\nGoodbye!")
                break