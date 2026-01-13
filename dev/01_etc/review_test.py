import ui
import time

# Mocking config for the test
class MockConfig:
    MIN_DELAY = 1
    MAX_DELAY = 3
ui.c = MockConfig

print("Testing ETC Display...")
N = 5
for i in range(1, N + 1):
    start = time.perf_counter()
    time.sleep(0.5) # Simulate work
    elapsed = time.perf_counter() - start
    
    data = {
        'index': i,
        'successes': i,
        'failures': 0,
        'total_bonuses': i * 10,
        'site_url': f'https://test-site-{i}.com',
        'status_message': '✅',
        'site_bonuses_gt_zero': 10,
        'N': N,
        'elapsed': elapsed
    }
    ui.update(data)
