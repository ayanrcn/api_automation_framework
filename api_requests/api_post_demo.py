import requests
import json
header ={
    'content-type': 'application/json'
}

baseurl = 'https://reqres.in/api/users'

json_file = open('C:\\Users\\Ayan Banerjee\\OneDrive\\Documents\\GitHub\\api_automation_framework\\api_requests\\users.json')
request_body = json.load(json_file)

response = requests.post(url=baseurl,headers=header,json=request_body)

print(response.status_code)
print(response.json())