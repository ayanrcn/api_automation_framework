import pytest
import requests

def get_request():
    header = {'content-type': 'application/json'}
    base_url= 'https://reqres.in'
    response = requests.get(base_url+'/api/users?page=2',headers=header)
    assert 200 == response.status_code
    print(response.json())