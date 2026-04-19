import requests
import json

my_req = requests.get('https://swapi.dev/api/people/3/')

data = json.loads(my_req.text)


data['name'] = 'Vitalea'

with open('json_test.json', 'w') as file:
    json.dump(data, file, indent=4)

my_req_2 = requests.get('https://swapi.dev/api/planets/8/')

data = json.loads(my_req_2.text)

with open('json_test_2.json', 'w') as file:
    json.dump(data, file, indent=4)