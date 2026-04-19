import requests
import json

my_req = requests.get('https://swapi.dev/api/films/1/')
data = json.loads(my_req.text)
print(data['opening_crawl'])