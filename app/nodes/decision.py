def decision_logic(state):
    api_result = state["api_result"]

    if not api_result.get("exists"):
        return {"final_response": "Order not found."}

    if not api_result.get("eligible"):
        return {"final_response": "Product is not eligible for return."}

    return {"final_response": "Return approved. Refund initiated."}