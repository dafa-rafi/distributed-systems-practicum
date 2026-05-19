import requests

data = {
    "name": "XPPen Pen Display",
    "data": {
        "color": "black",
        "price": 200,
        "size": 13
    }
}

requestUrl = "https://api.restful-api.dev/objects"
r = requests.post(requestUrl, json=data)

print(r.json())

