import time
import random
import sys
import threading
from datetime import datetime

# ANSI colors for TUI
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'

def print_slow(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def simulate_startup():
    # Clear screen
    print("\033[2J\033[H", end="")
    
    # ASCII Art Logo
    logo = f"""
{Colors.CYAN}{Colors.BOLD}
   ______           _               
  / ____/___ ______(_)___  ____     
 / /   / __ `/ ___/ / __ \\/ __ \\    
/ /___/ /_/ (__  ) / / / / /_/ /    
\\____/\\__,_/____/_/_/ /_/\\____/     
    {Colors.YELLOW}BONUS INTELLIGENCE ENGINE {Colors.RED}v2.1.0{Colors.ENDC}
    """
    print(logo)
    time.sleep(0.5)

    print(f"{Colors.BOLD}System Initialization{Colors.ENDC}")
    print(f"{Colors.DIM}============================================================{Colors.ENDC}")
    
    steps = [
        ("Loading configuration...", 0.3),
        ("Initializing database connection (sqlite:///data/base.db)...", 0.4),
        (f"Loading V14 PV Algorithm parameters... {Colors.GREEN}[OK]{Colors.ENDC}", 0.2),
        ("Verifying proxy pool connectivity...", 0.8),
        ("Checking IP health status...", 0.5),
        ("Syncing session cache...", 0.3),
        ("Starting internal web server on port 8000...", 0.4)
    ]

    for msg, delay in steps:
        print(f"[{Colors.BLUE}INIT{Colors.ENDC}] {msg}", end="\r")
        time.sleep(delay)
        if "..." in msg and "[OK]" not in msg:
             print(f"[{Colors.BLUE}INIT{Colors.ENDC}] {msg} {Colors.GREEN}[OK]{Colors.ENDC}")
        elif "[OK]" in msg:
            print(f"[{Colors.BLUE}INIT{Colors.ENDC}] {msg}")

    print(f"{Colors.DIM}============================================================{Colors.ENDC}\n")
    time.sleep(0.5)

    # Run Header
    print(f"{Colors.HEADER}Starting Run #842 - Type: STANDARD{Colors.ENDC}")
    print(f"Target Sites: {Colors.CYAN}15 active{Colors.ENDC} | Mode: {Colors.YELLOW}Continuous{Colors.ENDC}")
    print(f"Workers: {Colors.BOLD}5{Colors.ENDC} | Strategy: {Colors.BOLD}V14_LOG_SCALING{Colors.ENDC}")
    print()
    time.sleep(1)

    # Worker Simulation
    workers = 5
    sites = [
        "https://royal-wins.com", "https://lucky-spins.net", "https://mega-bonus.org",
        "https://slots-city.vip", "https://poker-hub.io", "https://vegas-mirror-2.com",
        "https://bet-king-pro.com", "https://golden-chip.net", "https://red-black-777.com",
        "https://ace-high.club", "https://spin-master-3.com", "https://jackpot-city-v2.com"
    ]
    
    lock = threading.Lock()
    
    def worker_sim(id):
        while True:
            site = random.choice(sites)
            
            # Start
            with lock:
                print(f"[{Colors.CYAN}W{id}{Colors.ENDC}] Processing {site}...", end="\r")
            
            # Simulate work
            time.sleep(random.uniform(1.5, 3.0))
            
            outcome = random.random()
            if outcome > 0.9: # Error
                with lock:
                    err_code = random.choice(["403 Forbidden", "502 Bad Gateway", "Connection Refused"])
                    print(f"[{Colors.RED}W{id}{Colors.ENDC}] {Colors.RED}FAILED{Colors.ENDC}  {site} - {err_code} (Retrying...)")
            elif outcome > 0.8: # No bonuses
                with lock:
                    print(f"[{Colors.CYAN}W{id}{Colors.ENDC}] {Colors.YELLOW}EMPTY{Colors.ENDC}   {site} - No active promotions found.")
            else: # Success
                bonuses = random.randint(3, 12)
                new_b = random.randint(0, 2)
                pv_score = round(random.uniform(20.0, 180.0), 1)
                rating = "Excellent" if pv_score > 120 else ("Good" if pv_score > 80 else "Fair")
                color = Colors.GREEN if rating == "Excellent" else (Colors.BLUE if rating == "Good" else Colors.DIM)
                
                with lock:
                    print(f"[{Colors.CYAN}W{id}{Colors.ENDC}] {Colors.GREEN}SUCCESS{Colors.ENDC} {site} - Found {bonuses} bonuses ({new_b} new)")
                    if new_b > 0:
                        print(f"      {Colors.DIM}↳ Top Find: PV {pv_score} ({rating}) - {color}Welcome Bonus 100%{Colors.ENDC}")

            time.sleep(random.uniform(0.5, 1.5))
            if random.random() > 0.95: break # Worker finishes occasionally for demo

    # Launch threads
    threads = []
    for i in range(1, workers + 1):
        t = threading.Thread(target=worker_sim, args=(i,))
        t.daemon = True
        t.start()
        threads.append(t)
        time.sleep(0.2) # Stagger start

    # Run for a bit then finish
    time.sleep(10)
    print(f"\n{Colors.YELLOW}[MANAGER] Run #842 Complete! Pausing for 60s...{Colors.ENDC}")
    print(f"{Colors.DIM}Stats: 12 Sites Checked | 10 Success | 2 Failed | 45 Bonuses Found (5 New){Colors.ENDC}")

if __name__ == "__main__":
    simulate_startup()
