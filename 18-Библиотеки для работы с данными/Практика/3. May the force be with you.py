import requests
import json

ship_response = requests.get('https://swapi.dev/api/starships/10/')

data = json.loads(ship_response.text)
# data = ship_response.json() #Можно и так

my_pilots = []
for i_pilot in data['pilots']:
    pilot_response = requests.get(i_pilot)
    pilot_data = pilot_response.json()

    planet_response = requests.get(pilot_data['homeworld'])
    planet_name = planet_response.json()['name']

    my_pilots.append({
        'name': pilot_data['name'],
        'height': pilot_data['height'],
        'mass': pilot_data['mass'],
        'homeworld': planet_name,
        'homeworld_url': pilot_data['homeworld']

    })


info_ship_pilots = {
    'ship_name': data['name'],
    'starship_class': data['starship_class'],
    'max_atmosphering_speed': data['max_atmosphering_speed'],
    'pilots': my_pilots
}

print(json.dumps(info_ship_pilots, indent=4))

with open('info_ship_pilots.json', 'w') as file:
    json.dump(info_ship_pilots, file, indent=4)