from fastapi import FastAPI
from app.graph import build_graph

app = FastAPI()

graph = build_graph()

@app.get("/")
def root():
    return {"message": "Customer Support Bot Running"}

@app.post("/chat")
def chat(user_input: str):
    result = graph.invoke({
        "user_input": user_input
    })

    return {"response": result["final_response"]}