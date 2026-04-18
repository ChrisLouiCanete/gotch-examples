"""Full task lifecycle: create, publish, check status, send message, release payment."""
import os
import time
import requests

API_KEY = os.environ["GOTCH_API_KEY"]
BASE_URL = "https://api.gotch.dev/v1"
headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

# 1. Create task
print("Creating task...")
resp = requests.post(f"{BASE_URL}/tasks", headers=headers, json={
    "prompt": "Find 10 SF food TikTokers under 500k followers with handle, follower count, and avg views",
    "budget_usd": 25,
})
task = resp.json()
task_id = task["task_id"]
print(f"Created: {task_id} - {task['generated']['title']}")

# 2. Publish
print("\nPublishing...")
resp = requests.post(f"{BASE_URL}/tasks/{task_id}/publish", headers=headers)
print(f"Status: {resp.json()['status']}")

# 3. Wait for worker
print("\nWaiting for worker...")
for i in range(10):
    time.sleep(30)
    resp = requests.get(f"{BASE_URL}/tasks/{task_id}", headers=headers)
    status = resp.json()["status"]
    print(f"  Check {i+1}: {status}")
    if status == "in_progress":
        print("  Worker accepted!")
        break

# 4. Check messages
print("\nMessages:")
resp = requests.get(f"{BASE_URL}/tasks/{task_id}/messages", headers=headers)
for msg in resp.json().get("messages", []):
    print(f"  [{msg['role']}] {msg['content']}")

# 5. Send message
print("\nSending message...")
requests.post(f"{BASE_URL}/tasks/{task_id}/messages", headers=headers, json={
    "content": "Thanks! Please share via Google Docs link."
})

# 6. Release payment
print("\nReleasing payment...")
resp = requests.post(f"{BASE_URL}/tasks/{task_id}/release-payment", headers=headers, json={
    "rating": 5,
    "feedback": "Great work, fast delivery!"
})
print(f"Result: {resp.json()['status']}")
