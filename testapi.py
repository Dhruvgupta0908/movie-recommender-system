import requests

url = "https://api.themoviedb.org/3/movie/550"

params = {
    "api_key": "a8c649fee896a575700a2f2d3e390066"
}

response = requests.get(url, params=params, timeout=20)

print(response.status_code)
print(response.text)