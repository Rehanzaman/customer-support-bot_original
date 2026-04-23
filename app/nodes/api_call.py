from app.services.mock_api import check_order

def call_api(state):
    product_id = state.get("product_id")

    if not product_id:
        return {"api_result": {"exists": False}}

    result = check_order(product_id)

    return {"api_result": result}