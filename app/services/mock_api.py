import requests
import os

API_KEY = os.getenv("69de4d14410caa3d47bafa5c")

def check_order(product_id):
    # fake API (replace with real later)
    mock_db = {
        "101": {"exists": True, "eligible": True},
        "102": {"exists": True, "eligible": False},
    }

    return mock_db.get(product_id, {"exists": False})