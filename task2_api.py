import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. Load environment variables
load_dotenv()
api_key = os.getenv("API_KEY")
debug_mode = os.getenv("DEBUG", "False")

# 2. Read CSV and write JSON + High Earners CSV
employees = []
high_earners = []

with open("data/employees.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = float(row["salary"])
        employees.append(row)
        if row["salary"] > 50000:
            high_earners.append(row)

with open("data/employees.json", mode="w", encoding="utf-8") as f:
    json.dump(employees, f, indent=4)
    
with open("data/high_earners.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "department", "salary", "city"])
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)}  High earners: {len(high_earners)}")

# 3. API Request & Nested JSON Parsing
base_url = "https://jsonplaceholder.typicode.com/users"
headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

try:
    response = requests.get(base_url, headers=headers, timeout=5)
    response.raise_for_status()
    users = response.json()

    parsed_users = []
    for user in users[:3]:
        print(f"{user.get('id')} {user.get('name')} {user.get('email')}")
        
    for user in users:
        # Safely extract nested company name and geo lat using .get()
        company_name = user.get("company", {}).get("name", "N/A")
        city = user.get("address", {}).get("city", "N/A")
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": city,
            "company": company_name
        })

    with open("data/users.json", mode="w", encoding="utf-8") as f:
        json.dump(parsed_users, f, indent=4)

except requests.exceptions.Timeout:
    print("Error: Request timed out.")
except requests.exceptions.ConnectionError:
    print("Error: Network connection failed.")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# 4. Handle 404 on /users/9999
try:
    r_404 = requests.get(f"{base_url}/9999", timeout=5)
    if r_404.status_code == 404:
        print("/users/9999 -> 404 Not found")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")