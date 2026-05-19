import requests

data = {
    "name": "XPPen Pen Display",
    "data": {
        "color": "black",
        "price": 200,
        "size": 13,
        "generation": "2nd"
    }
}

requestUrl = "https://api.restful-api.dev/objects/ff8081818b1b4123018b587983ac59e5"
r = requests.put(requestUrl, json=data)

print(r.json())

