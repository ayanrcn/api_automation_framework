import requests
head = {
    'content-type': 'application/json',
    'Authorization': 'Bearer gorest_VY1zdXQCadoaQXZJfqKpLbQl9LEm6vzOb0NKRhhWoTq3yFcap'
}

request_body = {
    "name": "Ayan Bane",
    "email": "ayanbane19834@example.com",
    "status": "active"
}
response = requests.post('https://gorest.co.in/public/v3/users', headers=head, json=request_body)
print(response.json())
assert response.status_code == 201

getResponse = requests.get('https://gorest.co.in/public/v3/users/'+response.json()['id'],headers=head)
print(getResponse.json())
assert getResponse.status_code == 200

