import time
import random
import sys
import collections
import re
from rich.console import Console

# --- Mocking the logic from ui.py ---

cs = Console(highlight=False)
DURATION_SAMPLES = collections.deque(maxlen=10)
# Rolling history for calculating health windows (Max 100 to cover R100)
ROLLING_HISTORY = collections.deque(maxlen=100) 
START_TIME = time.time()

# Streak Tracking Globals
CURRENT_STREAK_TYPE = None # True = Success, False = Fail
CURRENT_STREAK_COUNT = 0

# Mapping of success rates to status icons
STATUS_MARKERS = [
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"♥️ "),(25.0,"🟧"),(35.0,"🟠"),
 (45.0,"🧡"),(50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),(75.0,"🟩"),
 (85.0,"🟢"),(95.0,"💚"),(100.0,"💚")
]

def print_legend():
    from rich.panel import Panel
    from rich.text import Text
    
    l_text = Text.assemble(
        ("📊 Health: ", "bold"), 
        ("🟥🔴♥️ Bad  ", "red"), ("🟧🟠🧡 Decent  ", "orange1"), 
        ("🟨🟡💛 Good  ", "yellow"), ("🟩🟢💚 Perfect\n\n", "green"),
        ("🛠️ Icons : ", "bold"), ("✅ Success | ", "bright_green"), ("👻 404 | ", "grey58"), ("🚫 403 | ", "red"), 
        ("🚚 301 | ", "cyan"), ("📡 101 | ", "yellow"), ("☁️ 503 | ", "gold1"), ("🌩️ 502 | ", "gold1"), ("💥 500 | ", "red"), ("🐌 Lag | ", "orange1"), ("💻 Err", "red")
    )
    cs.print(Panel(l_text, title="[bold]STATUS LEGEND[/]", border_style="bright_white", padding=(1, 2)))

def get_success_color(percentage):
    """Returns a hex color string representing a gradient from red to green."""
    if percentage < 25:
        r, g, b = 255, int(165 * (percentage / 25)), 0
    elif percentage < 50:
        r, g, b = 255, int(165 + (90 * ((percentage - 25) / 25))), 0
    elif percentage < 75:
        r, g, b = int(255 * ((75 - percentage) / 25)), 255, 0
    else:
        r, g, b = 0, int(255 - (155 * ((percentage - 75) / 25))), 0
    return f"#{r:02x}{g:02x}{b:02x}"

def get_eta_color(current_idx, total_sites):
    """Complex gradient: 0-5% (Blue->Purple->Red), 5-100% (Red->Orange->Yellow->Green->Dark Green)."""
    if total_sites <= 0: return "#0000ff"
    progress = current_idx / total_sites
    
    if progress <= 0.05:
        p = progress / 0.05
        if p < 0.5: 
            sp = p / 0.5
            r, g, b = int(128 * sp), 0, int(255 - 127 * sp)
        else: 
            sp = (p - 0.5) / 0.5
            r, g, b = int(128 + 127 * sp), 0, int(128 - 128 * sp)
    else:
        p = (progress - 0.05) / 0.95
        if p < 0.25:
            sp = p / 0.25
            r, g, b = 255, int(165 * sp), 0
        elif p < 0.50:
            sp = (p - 0.25) / 0.25
            r, g, b = 255, int(165 + 90 * sp), 0
        elif p < 0.75:
            sp = (p - 0.50) / 0.25
            r, g, b = int(255 * (1 - sp)), 255, 0
        else:
            sp = (p - 0.75) / 0.25
            r, g, b = 0, int(255 - 155 * sp), 0
            
    return f"#{r:02x}{g:02x}{b:02x}"

def calculate_rolling_metric(history, window_size):
    """Calculates success % for the last N items in history."""
    if not history: return 0
    window = list(history)[-window_size:]
    if not window: return 0
    return int((sum(window) / len(window)) * 100)

def format_metric(value):
    """Formats percentage for display: '100' -> 'AA', <10 with leading zero."""
    if value == 100: return "[bright_green]AA[/]"
    color = get_success_color(value)
    return f"[{color}]{value:02d}[/]"

def simulate_up(d):
    global CURRENT_STREAK_TYPE, CURRENT_STREAK_COUNT

    # Extract Data
    index = d['index']
    successes = d['successes']
    total_new_bonuses = d['total_bonuses']
    site_url = d['site_url'].replace('https://', '').replace('www.', '')
    status_msg = d['status_message']
    total_sites = d['N']
    elapsed_item = d['elapsed']
    site_new_bonuses = d.get("site_bonuses_gt_zero", 0)
    
    # Time Calc
    DURATION_SAMPLES.append(elapsed_item)
    avg_duration = sum(DURATION_SAMPLES) / len(DURATION_SAMPLES) if DURATION_SAMPLES else 0
    rem = total_sites - index
    est = rem * (avg_duration + 0.5) # Mock delay
    et_m = int(est // 60)
    et_s = est % 60
    time_str = f"{et_m}m{et_s:06.3f}s"

    # --- Streak & History Logic ---
    is_success = 1 if status_msg.startswith("✅") else 0
    ROLLING_HISTORY.append(is_success)

    # Streak Counter
    if CURRENT_STREAK_TYPE is None:
        CURRENT_STREAK_TYPE = bool(is_success)
        CURRENT_STREAK_COUNT = 1
    elif CURRENT_STREAK_TYPE == bool(is_success):
        CURRENT_STREAK_COUNT += 1
    else:
        CURRENT_STREAK_TYPE = bool(is_success)
        CURRENT_STREAK_COUNT = 1

    streak_icon = "✅" if CURRENT_STREAK_TYPE else "❌"
    streak_color = "bright_green" if CURRENT_STREAK_TYPE else "red"
    streak_display = f"[{streak_color}]{streak_icon}{CURRENT_STREAK_COUNT:02d}[/]"

    # Calculate Rolling Metrics
    r5 = calculate_rolling_metric(ROLLING_HISTORY, 5)
    r10 = calculate_rolling_metric(ROLLING_HISTORY, 10)
    r20 = calculate_rolling_metric(ROLLING_HISTORY, 20)
    r50 = calculate_rolling_metric(ROLLING_HISTORY, 50)
    r100 = calculate_rolling_metric(ROLLING_HISTORY, 100)
    
    # Calculate Yield (Value Rate)
    yield_val = (total_new_bonuses / index * 100) if index > 0 else 0.0

    cumulative_rate = (successes / index * 100) if index > 0 else 0
    cumulative_color = get_success_color(cumulative_rate)
    eta_color = get_eta_color(index, total_sites)
    
    # Text Status Formatting
    if status_msg.startswith("✅"):
        text, icon, style = "DONE", "✅", "bright_green"
    elif "404" in status_msg:
        text, icon, style = "E404", "👻", "grey58"
    elif "403" in status_msg:
        text, icon, style = "E403", "🚫", "red"
    elif "301" in status_msg:
        text, icon, style = "E301", "🚚", "cyan"
    elif "101" in status_msg:
        text, icon, style = "E101", "📡", "yellow"
    elif "503" in status_msg:
        text, icon, style = "E503", "☁️", "gold1"
    elif "502" in status_msg:
        text, icon, style = "E502", "🌩️", "gold1"
    elif "500" in status_msg:
        text, icon, style = "E500", "💥", "red"
    elif "Timeout" in status_msg or "408" in status_msg or "104" in status_msg:
        text, icon, style = "TIME", "🐌", "orange1"
    else:
        error_match = re.search(r"E(\d+)", status_msg)
        text, icon, style = (f"E{error_match.group(1)}", "💻", "red") if error_match else ("FAIL", "⛔", "red")

    site_color = "[bright_green]" if site_new_bonuses > 0 else ""
    site_end = "[/]" if site_new_bonuses > 0 else ""
    mem_icon = ""

    # --- Constructed Line ---
    # Layout: Index|Status|Streak [R100 R50 R20 R10 R5] Cumul% Yield%💎Site|Total⏱️ ETA🌐URL
    line = (
        f"{site_color}{index:03d}{site_end}"
        f"[{style}]{icon}{text}[/]"
        f"{streak_display} "
        f"{format_metric(r5)} {format_metric(r10)} {format_metric(r20)} {format_metric(r50)} {format_metric(r100)} "
        f"[{cumulative_color}]{int(cumulative_rate):03d}%[/] "
        f"[gold1]{yield_val:04.1f}%[/]"
        f"{site_color}💎{site_new_bonuses:d}|{total_new_bonuses:02d}{site_end}"
        f"⏱️ [{eta_color}]{time_str}[/]"
        f"{mem_icon}🌐[bright_white]{site_url}[/]\n"
    )

    cs.print(line)

def run_simulation():
    print_legend()
    time.sleep(1)
    
    sites = [
        "royal-wins.com", "lucky-spins.net", "mega-bonus.org", "poker-hub.io",
        "vegas-mirror-2.com", "bet-king-pro.com", "golden-chip.net", "red-black-777.com",
        "ace-high.club", "spin-master-3.com", "jackpot-city-v2.com", "omega-slots.vip",
        "ruby-fortune-mx.com", "sapphire-bet.io", "diamond-reels.co"
    ]
    
    total_sites = len(sites)
    successes = 0
    failures = 0
    total_bonuses = 0
    
    for i, site in enumerate(sites, 1):
        # Simulate Network Latency
        el = random.uniform(0.1, 0.5)
        time.sleep(el * 0.1) 
        
        # Simulate Outcome
        is_fail = random.random() > 0.7
        if is_fail:
            failures += 1
            msg = random.choice(["E403 Forbidden", "E502 Bad Gateway", "E301 Moved", "Timeout"])
            sb = 0
        else:
            successes += 1
            msg = "✅ Success"
            sb = random.randint(2, 15)
            total_bonuses += sb
            
        data = {
            'index': i,
            'successes': successes,
            'failures': failures,
            'total_bonuses': total_bonuses,
            'site_url': site,
            'status_message': msg,
            'wid': str(random.randint(1, 5)),
            'N': total_sites,
            'elapsed': el,
            'ip_score': random.randint(0, 20),
            'site_bonuses_gt_zero': sb
        }
        
        simulate_up(data)

if __name__ == "__main__":
    run_simulation()