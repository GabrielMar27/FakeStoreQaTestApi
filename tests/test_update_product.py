import requests
import os
import pytest
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

def test_update_product():
    # 1.Create prod
    new_prod = {"title": "Temp Product", "price": 10.5}
    create_response = requests.post(f"{BASE_URL}/products", json=new_prod)
    assert create_response.status_code == 201
    prod_created = create_response.json()
    prod_id = prod_created.get("id")
    assert prod_id is not None

    # 2. Update
    updated_data = {"title": "Updated Product", "price": 30.12}
    update_response = requests.put(f"{BASE_URL}/products/{prod_id}", json=updated_data)
    assert update_response.status_code == 200
    prod_updated = update_response.json()
    assert prod_updated["title"] == "Updated Product"
    assert prod_updated["price"] == 30.12

    # 3. Cleanup
    delete_response = requests.delete(f"{BASE_URL}/products/{prod_id}")
    assert delete_response.status_code in [200, 204]

