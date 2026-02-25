
from dotenv import load_dotenv
import os
import requests

load_dotenv()

TOKEN = os.getenv("MONDAY_KEY")

if not TOKEN:
    print("MONDAY_KEY not found in .env file")
    exit()

url = "https://api.monday.com/v2"

headers = {
    "Authorization": TOKEN,
    "Content-Type": "application/json"
}

query = """
{
  me {
    name
    email
  }
}
"""

res = requests.post(
    url,
    json={"query": query},
    headers=headers
)

print("Response:")
print(res.json())