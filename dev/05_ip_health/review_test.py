import network_health as nh
import ui
import time

# Mocking config
class MockConfig:
    MIN_DELAY = 1
    MAX_DELAY = 3
ui.c = MockConfig

print("Testing IP Health UI Integration...")

test_cases = [
    (0, "Green/Clean"),
    (20, "Yellow/Clean"),
    (50, "Orange/Warning"),
    (90, "Red/Blocked"),
    (-1, "White/Unknown")
]

for score, label in test_cases:
    print(f"\nScenario: {label} (Score: {score})")
    data = {
        'index': 1,
        'successes': 1,
        'failures': 0,
        'total_bonuses': 10,
        'site_url': 'https://health-test.com',
        'status_message': '✅',
        'site_bonuses_gt_zero': 5,
        'N': 10,
        'elapsed': 0.5,
        'ip_score': score
    }
    ui.update(data)

