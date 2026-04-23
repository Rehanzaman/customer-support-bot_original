import re

def extract_info(state):
    text = state["user_input"]

    match = re.search(r'\d+', text)

    if match:
        return {"product_id": match.group()}

    return {"product_id": None}