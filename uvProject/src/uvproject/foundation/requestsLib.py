import requests
import json


response = requests.get("https://www.google.com")
print(json.dumps(response))