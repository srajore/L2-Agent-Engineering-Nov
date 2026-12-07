from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"

llm = ChatOllama(
    model=MODEL,
)


response = llm.invoke("Hey model ,My name is Sharad and I work with Zensar Technologies") # req1

print(response.content) #resp1


response = llm.invoke("Hey model, what is my name?") #req2

print(response.content) #resp2