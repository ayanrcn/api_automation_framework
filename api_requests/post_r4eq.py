import requests
header = {
    'Accept': 'text/plain',
    'content-type': 'application/json'
}
request_body = {
    "id": 141,
    "title": "Ayan API Testing 3",
  "dueDate": "2026-12-20T17:21:14.85Z",
  "completed": True
}

response = requests.post('https://fakerestapi.azurewebsites.net/api/v1/Activities', headers=header, json=request_body)
print(response.status_code)
print(response.json())
data= response.json()

assert response.status_code ==200
assert data['id']==141