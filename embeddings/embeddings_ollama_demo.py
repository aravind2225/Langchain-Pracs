from langchain_ollama import OllamaEmbeddings

llm = OllamaEmbeddings(model="llama3.1")

text = input("Enter the text")
response = llm.embed_query(text)
print(response)

