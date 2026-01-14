import sys
import os
import time
import random
import string

# Add root to path
sys.path.append(os.getcwd())

import filter as f

def generate_random_name():
    return "".join(random.choices(string.ascii_letters + " ", k=20))

def run_performance_test():
    print("Generating dataset...")
    # Simulate a merchant with 1000 existing bonuses
    existing_names = [generate_random_name() for _ in range(1000)]
    # Add some "near duplicates"
    base_name = "Welcome Bonus 100%"
    existing_names.append(base_name)
    existing_names.append("Friday Reload 50%")
    
    print(f"Dataset size: {len(existing_names)} existing names.")
    
    test_cases = [
        ("Welcome Bonus 100%", True), # Exact
        ("Welcome Bonus 100 %", True), # Fuzzy
        ("Welcome Bonus!", True), # Fuzzy
        ("Friday Reload", True), # Fuzzy (maybe)
        ("New Unique Bonus", False), # No match
        ("Random " + generate_random_name(), False)
    ]
    
    print("\n--- Correctness Check ---")
    for name, should_match in test_cases:
        start = time.perf_counter()
        match = f.is_fuzzy_duplicate(name, existing_names)
        dur = (time.perf_counter() - start) * 1000
        
        found = match is not None
        status = "PASS" if found == should_match else "FAIL"
        print(f"Name: '{name}' | Expected: {should_match} | Got: {found} (Match: {match}) | Time: {dur:.4f}ms | [{status}]")

    print("\n--- Performance Stress Test ---")
    iterations = 100
    start_total = time.perf_counter()
    for _ in range(iterations):
        # Test with a non-matching string (worst case, checks all)
        f.is_fuzzy_duplicate("Completely Unique String " + str(_), existing_names)
    end_total = time.perf_counter()
    
    avg_time = (end_total - start_total) / iterations * 1000
    print(f"Average time per check (Worst Case) over {iterations} runs: {avg_time:.4f} ms")
    
    if avg_time > 100: # Threshold: 100ms
        print("WARNING: Performance is slow!")
    else:
        print("Performance is acceptable.")

if __name__ == "__main__":
    run_performance_test()
