import requests
import os
import json
from dotenv import load_dotenv
import pytest


load_dotenv()

BASE_URL=os.getenv('BASE_URL')

prodsList=[
    {
    },
    {
        'title': 'Cap',
        'price': 29.99,
        'description': 'product with description',
        'category': 'clothes',
    },
    {
        'title': 'New Product',
        'price': 29.99
    },
    {
        'title': 'New Product',
        'price': 29.99,
        'description': 'product with description',
        'category': 12
    },
    {
        'title': 'New Product',
        'price': 29.99,
        'description': 12,
        'category': 'vehicle'
    },
    {
        'title': 'New Product2',
        'price': -29.99
    },
    {
        'title': 12,
        'price': 32
    },
    {
        'title': 'New Product1',
        'price': '29'
    },
    {
        'title': '',
        'price': '',
        'description':'' ,
        'category': ''
    }
]

@pytest.mark.parametrize('prod',prodsList)
def test_prod_post(prod):
        response=requests.post(f'{BASE_URL}/products',json=prod)
        assert response.status_code == 201
        prod_resp = response.json()
        assert prod_resp['id']!= 0
    
