from typing import TypedDict, Optional

class State(TypedDict):
    user_input: str
    intent: Optional[str]
    product_id: Optional[str]
    api_result: Optional[dict]
    final_response: Optional[str]