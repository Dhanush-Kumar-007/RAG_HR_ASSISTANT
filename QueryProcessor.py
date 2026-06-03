from embedder import embed_User_query
from vectorstore import search_in_pinecone
from llm import query_llm_with_context
import os

def process_user_query(query: str) -> str:
    """Process a user query and return the LLM response.

    This function is used both by the CLI loop and the Flask API.
    """
    # Embed the user's query to create a vector representation
    query_vector = embed_User_query(query)
    # Search the vector DB to find top matching chunks related to the user's question
    matched_chunks = search_in_pinecone(query_vector)
    # Format the context chunks as a single cohesive string
    context_str = "\n\n".join(matched_chunks)
    # Send the user query and the search results (query + context) to the LLM for generating a response
    generated_response = query_llm_with_context(query, context_str)
    return generated_response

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