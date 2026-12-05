# import os

from langchain_chroma import Chroma

# from langchain_core.messages import HumanMessage, SystemMessage
# from langchain_openai import ChatOpenAI
from embedding_model import create_embedding_model

persistent_directory = "db/chroma_db"

# Load embeddings and vector store
embedding_model = create_embedding_model()

db = Chroma(
    persist_directory=persistent_directory,
    embedding_function=embedding_model,
    collection_metadata={"hnsw:space": "cosine"},
)

# Search for relevant documents
query = "How much did Microsoft pay to acquire GitHub?"

# retriever = db.as_retriever(search_kwargs={"k": 3})

retriever = db.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "k": 5,
        "score_threshold": 0.3,  # Only return chunks with cosine similarity ≥ 0.3
    },
)

relevant_docs = retriever.invoke(query)

print(f"User Query: {query}")
# Display results
print("--- Context ---")
for i, doc in enumerate(relevant_docs, 1):
    print(f"Document {i}:\n{doc.page_content}\n")


# # Combine the query and the relevant documents contents
# combined_input = f"""Based on the following documents, please answer this question: {query}

# Documents:
# {chr(10).join([doc.page_content for doc in relevant_docs])}

# Please provide a clear, helpful answer using only the information from these documents. If you can't find the answer in the documents, say "I don't have enough information to answer that question."
# """

# # create openrouter model
# model = ChatOpenAI(
#     model="openai/gpt-4o-mini",
#     temperature=0,
#     api_key=os.environ["OPENROUTER_API_KEY"],
#     base_url=os.getenv("OPENAI_URL", "https://openrouter.ai/api/v1"),
# )

# # define messages for the model
# messages = [
#     SystemMessage(content="You are a helpful assistant."),
#     HumanMessage(content=combined_input),
# ]

# # invoke the model with the combined input
# result = model.invoke(messages)

# # print the result
# print("\n--- Generated Response ---")
# # print ("Full result:")
# # print(result)
# print("Content only:")
# print(result.content)


# Synthetic Questions:

# 1. "What was NVIDIA's first graphics accelerator called?"
# 2. "Which company did NVIDIA acquire to enter the mobile processor market?"
# 3. "What was Microsoft's first hardware product release?"
# 4. "How much did Microsoft pay to acquire GitHub?"
# 5. "In what year did Tesla begin production of the Roadster?"
# 6. "Who succeeded Ze'ev Drori as CEO in October 2008?"
# 7. "What was the name of the autonomous spaceport drone ship that achieved the first successful sea landing?"
# 8. "What was the original name of Microsoft before it became Microsoft?"
