import requests

requestUrl = "https://api.restful-api.dev/objects/ff8081818b1b4123018b587983ac59e5"
r = requests.delete(requestUrl)

print(r.json())