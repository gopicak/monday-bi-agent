
from dotenv import load_dotenv
import os
import requests

load_dotenv()

TOKEN = os.getenv("MONDAY_KEY")

url = "https://api.monday.com/v2"

headers = {
    "Authorization": TOKEN,
    "Content-Type": "application/json"
}

query = """
{
  boards {
    id
    name
  }
}
"""

res = requests.post(
    url,
    json={"query": query},
    headers=headers
)

data = res.json()

print("" \
"Your Boards:")

for board in data["data"]["boards"]:
    print(f"ID: {board['id']} | Name: {board['name']}")