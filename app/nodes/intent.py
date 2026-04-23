from langchain_openai import ChatOpenAI

llm = ChatOpenAI(temperature=0)

def detect_intent(state):
    user_input = state["user_input"]

    if "return" in user_input.lower():
        return {"intent": "return_request"}

    return {"intent": "unknown"}
