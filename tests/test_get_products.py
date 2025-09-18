import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv('BASE_URL')

def test_get_products():
    response = requests.get(f"{BASE_URL}/products")
    assert response.status_code == 200
    assert len(response.json()) > 0 


def test_get_one_product():
    response = requests.get(f"{BASE_URL}/products/1")
    assert response.status_code == 200
    product = response.json()
    assert "title" in product
    assert "price" in product
