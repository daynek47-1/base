import main
import ui
import io_manager
import models
import os
import threading
import time

# Mocking modules
class MockConfig:
    MIN_DELAY = 0.1
    MAX_DELAY = 0.2
    def parse(self):
        return (["https://a.com", "https://b.com", "https://c.com"], [("user", "pass")])

main.c = MockConfig()
ui.c = MockConfig()

# Mocking network/api/auth to avoid real requests
class MockNetwork:
    def S(self): return self
    def G(self, s, u): return "mock_html"
    def cookies(self): return {}
main.n = MockNetwork()
main.a = type('obj', (object,), {'login': lambda *a: {'token':'t','id':'1'}})
main.p = type('obj', (object,), {'get_merchant_details': lambda *a: ('1', 'MockMerchant')})
main.api = type('obj', (object,), {'get_api_url': lambda *a: 'url', 'fetch_data': lambda *a: {'data':{'bonus':[{'id':'1','amount':10}]}}})
main.io = type('obj', (object,), {'CSV_INIT': lambda *a: None, 'CSV_APPEND': lambda *a: None, 'L': lambda *a: None, 'S': lambda *a: None})
main.db = type('obj', (object,), {'Q': lambda *a: []})

print("Testing Multi-Threaded Workers...")
main.num_workers = 3
if __name__ == "__main__":
    # Simulate the main block
    us, ax = main.c.parse()
    all_tasks = [(u, l, pw) for l, pw in ax for u in us]
    N = len(all_tasks)
    stats = {'idx': 0, 'suc': 0, 'fail': 0, 'tot': 0}
    locks = {'idx': threading.Lock(), 'stats': threading.Lock()}
    chunks = [all_tasks[i::3] for i in range(3)]
    
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(main.worker, chunks[i], i, stats, locks, N) for i in range(3)]
        concurrent.futures.wait(futures)

print(f"Final Stats: {stats}")
assert stats['suc'] == 3
print("All tests passed!")
