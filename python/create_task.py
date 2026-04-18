"""Create a task on Gotch API."""
import os
import requests

API_KEY = os.environ["GOTCH_API_KEY"]
BASE_URL = "https://api.gotch.dev/v1"

resp = requests.post(
    f"{BASE_URL}/tasks",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "prompt": "Pick up my dry cleaning from Van Ness Ave, SF",
        "budget_usd": 30,
    },
)

task = resp.json()
print(f"Task created: {task['task_id']}")
print(f"Title: {task['generated']['title']}")
print(f"Marketplace: {task.get('marketplace', 'serbiz')}")
print(f"Status: {task['status']}")
