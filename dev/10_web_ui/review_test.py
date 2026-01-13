import web_server
import requests
import threading
import time
import json

print("Testing Web UI...")

# 1. Start server in thread
t = threading.Thread(target=web_server.start_server, daemon=True)
t.start()
time.sleep(2) # Wait for server to start

# 2. Test POST /update
print("Sending test update...")
data = {
    'index': 1, 'successes': 1, 'failures': 0, 'total_bonuses': 10,
    'site_url': 'test.com', 'status_message': '✅ DONE', 'N': 10,
    'site_bonuses_gt_zero': 5, 'elapsed': 0.5
}
try:
    r = requests.post('http://localhost:8000/update', json=data)
    print(f"Update response: {r.status_code}")
    assert r.status_code == 200
except Exception as e:
    print(f"Error: {e}")
    exit(1)

# 3. Test GET /
print("Testing root endpoint...")
r2 = requests.get('http://localhost:8000/')
assert r2.status_code == 200
assert "Scraper Command Center" in r2.text

print("All Web UI tests passed!")
