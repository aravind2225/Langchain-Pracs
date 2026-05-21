from langchain_ollama import OllamaEmbeddings

llm = OllamaEmbeddings(model="llama3.1")

response = llm.embed_documents(
    [
       " I love playing video games",
        "I am going to the movie",
        "I love coding",
        "Hello World!"
    ]
)

print(len(response))
print(len(response[0]))
print(response[0])

