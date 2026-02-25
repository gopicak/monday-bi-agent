
from dotenv import load_dotenv
import os
import requests
import pandas as pd

# Load env
load_dotenv()

# Get keys
TOKEN = os.getenv("MONDAY_KEY")
WORK_ORDERS_ID = os.getenv("WORK_ORDERS_ID")
DEALS_ID = os.getenv("DEALS_ID")

# Debug
print("DEBUG TOKEN:", "Loaded" if TOKEN else "Missing")
print("DEBUG IDS:", WORK_ORDERS_ID, DEALS_ID)

if not TOKEN:
    print(" MONDAY_KEY missing")
    exit()

if not WORK_ORDERS_ID or not DEALS_ID:
    print(" Board IDs missing")
    exit()

# API setup
URL = "https://api.monday.com/v2"

HEADERS = {
    "Authorization": TOKEN,
    "Content-Type": "application/json"
}


# -----------------------------
# Fetch board items
# -----------------------------
def get_board_items(board_id):

    query = f"""
    {{
      boards(ids: [{board_id}]) {{
        name
        items_page(limit: 500) {{
          items {{
            name
            column_values {{
              id
              text
            }}
          }}
        }}
      }}
    }}
    """

    res = requests.post(
        URL,
        json={"query": query},
        headers=HEADERS
    )

    data = res.json()

    return data


# -----------------------------
# Convert to DataFrame
# -----------------------------
def board_to_df(board_id):

    data = get_board_items(board_id)

    boards = data.get("data", {}).get("boards", [])

    if not boards:
        print(f"No board access: {board_id}")
        return pd.DataFrame()

    items = boards[0]["items_page"]["items"]

    if not items:
        print(f" Board empty: {board_id}")
        return pd.DataFrame()

    rows = []

    for item in items:

        row = {
            "item_name": item["name"]
        }

        for col in item["column_values"]:
            row[col["id"]] = col["text"]

        rows.append(row)

    return pd.DataFrame(rows)


# -----------------------------
# MAIN
# -----------------------------

print("\nFetching Work Orders...")
work_orders_df = board_to_df(WORK_ORDERS_ID)

print("Fetching Deals...")
deals_df = board_to_df(DEALS_ID)

# Save CSV
work_orders_df.to_csv("work_orders.csv", index=False)
deals_df.to_csv("deals.csv", index=False)

print("\n DONE!")
print("Saved: work_orders.csv")
print("Saved: deals.csv")