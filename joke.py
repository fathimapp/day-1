import requests

url = "https://official-joke-api.appspot.com/random_joke"

response = requests.get(url)

if response.status_code == 200:
    joke = response.json()
    print("Setup:", joke["setup"])
    print("Punchline:", joke["punchline"])
else:
    print("Failed to fetch joke")
    import requests

url = "https://official-joke-api.appspot.com/random_joke"

for i in range(5):
    response = requests.get(url)

    if response.status_code == 200:
        joke = response.json()
        print(f"\nJoke {i+1}")
        print("Setup:", joke["setup"])
        print("Punchline:", joke["punchline"])
    else:
        print("Failed to fetch joke")