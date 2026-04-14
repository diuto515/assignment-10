import requests

def get_chuck_norris_joke():
    response = requests.get("https://api.chucknorris.io/jokes/random")
    data = response.json()
    print(data["value"])

get_chuck_norris_joke()