import requests
import json
import time

WEBHOOK_URL = 'http://localhost:5000/webhook/receiver'
HEADERS = {'Content-Type': 'application/json'}

def send_webhook(event_type, payload):
    headers = HEADERS.copy()
    headers['X-GitHub-Event'] = event_type
    try:
        response = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(payload))
        print(f"Sent {event_type}: Status {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Failed to send {event_type}: {e}")

def simulate_push():
    payload = {
        "ref": "refs/heads/staging",
        "after": "a1b2c3d4e5f6g7h8i9j0",
        "pusher": {
            "name": "Travis"
        }
    }
    send_webhook('push', payload)

def simulate_pr_open():
    payload = {
        "action": "opened",
        "pull_request": {
            "id": 101,
            "user": {
                "login": "Travis"
            },
            "head": {
                "ref": "staging"
            },
            "base": {
                "ref": "master"
            }
        }
    }
    send_webhook('pull_request', payload)

def simulate_merge():
    payload = {
        "action": "closed",
        "pull_request": {
            "id": 101,
            "merged": True,
            "user": {
                "login": "Travis"
            },
            "head": {
                "ref": "dev"
            },
            "base": {
                "ref": "master"
            }
        }
    }
    send_webhook('pull_request', payload)

if __name__ == "__main__":
    print("Simulating Github Events...")
    simulate_push()
    time.sleep(1)
    simulate_pr_open()
    time.sleep(1)
    simulate_merge()
    print("Simulation Complete.")
