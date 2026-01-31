import time
import random
import sys
import collections
from rich.console import Console

# --- Mocking the logic from ui.py ---

cs = Console(highlight=False)
DS = collections.deque(maxlen=10)
START_TIME = time.time()

# The Heart/Circle Gradient from ui.py
SM = [
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"♥️"),
 (25.0,"🟧"),(35.0,"🟠"),(45.0,"🧡"),
 (50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),
 (75.0,"🟩"),(85.0,"🟢"),(95.0,"💚"),
 (100.0,"💚")
]

def print_legend():
    l_text = """
[bold underline]Console Legend[/]
[bold]Health Gradient:[/] 🟥🔴♥️  🟧🟠🧡  🟨🟡💛  🟩🟢💚
[bold]Proxy H (1):[/] 💚 Safe  🟨 Caution  🟥 High Risk
[bold]Status:[/] 🏁[bright_green]Success[/]  👻[grey58]Not Found[/]  🛡️[deep_pink2]Blocked[/]  🚧[gold1]Maint[/]  🐌[orange1]Timeout[/]
[bold]Metrics:[/] ⏱️ Time  📊Stats  📶Lat  👷Work  🌐URL
    """
    cs.print(l_text.strip())
    cs.print("─" * 60, style="dim")

def g_rs(r):
    import bisect
    i = bisect.bisect_right(SM, (r, "zzzz")) - 1
    return SM[max(0, i)][1]

def g_cl(p):
    # Mocking the hex color generation
    if p < 50: return "red"
    if p < 80: return "yellow"
    return "green"

def get_eta_color(current_idx, total_sites):
    """Complex gradient: 0-5% (Blue->Purple->Red), 5-100% (Red->Orange->Yellow->Green->Dark Green)."""
    if total_sites <= 0: return "#0000ff"
    progress = current_idx / total_sites
    
    if progress <= 0.05:
        p = progress / 0.05
        if p < 0.5: # Blue to Purple
            sp = p / 0.5
            r, g, b = int(128 * sp), 0, int(255 - 127 * sp)
        else: # Purple to Red
            sp = (p - 0.5) / 0.5
            r, g, b = int(128 + 127 * sp), 0, int(128 - 128 * sp)
    else:
        p = (progress - 0.05) / 0.95
        if p < 0.25: # Red to Orange
            sp = p / 0.25
            r, g, b = 255, int(165 * sp), 0
        elif p < 0.50: # Orange to Yellow
            sp = (p - 0.25) / 0.25
            r, g, b = 255, int(165 + 90 * sp), 0
        elif p < 0.75: # Yellow to Green
            sp = (p - 0.50) / 0.25
            r, g, b = int(255 * (1 - sp)), 255, 0
        else: # Green to Dark Green
            sp = (p - 0.75) / 0.25
            r, g, b = 0, int(255 - 155 * sp), 0
            
    return f"#{r:02x}{g:02x}{b:02x}"

def simulate_up(d):
    # Extract Data
    idx = d['index']
    suc = d['successes']
    tot = d['total_bonuses']
    url = d['site_url'].replace('https://', '').replace('www.', '')
    msg = d['status_message']
    wid = d['wid']
    N = d['N']
    el = d['elapsed']
    
    # Calculate Time
    DS.append(el)
    avg_d = sum(DS) / len(DS)
    rem = N - idx
    est = rem * (avg_d + 1.5) # Mock delay
    
    et_m = int(est // 60)
    et_s = est % 60
    time_str = f"{et_m}m{et_s:06.3f}s"

    # Stats & Colors
    sr = (suc / idx * 100) if idx > 0 else 0
    s_sr = g_rs(sr)
    c_var = g_cl(sr)

    # Icon Logic
    if msg.startswith("✅"):
        txt, icon, sc = "DONE", "✅", "bright_green"
    elif "403" in msg:
        txt, icon, sc = "E403", "🚫", "deep_pink2"
    elif "301" in msg:
        txt, icon, sc = "E301", "↪️ ", "cyan"
    elif "101" in msg:
        txt, icon, sc = "E101", "📡", "yellow"
    elif "503" in msg:
        txt, icon, sc = "E503", "☁️ ", "gold1"
    elif "502" in msg:
        txt, icon, sc = "E502", "🌩️ ", "gold1"
    elif "500" in msg:
        txt, icon, sc = "E500", "💥", "red"
    elif "Timeout" in msg or "408" in msg or "104" in msg:
        txt, icon, sc = "TIME", "🐌", "orange1"
    else:
        txt, icon, sc = "FAIL", "⛔", "red"

    # Proxy Health
    h_s = d.get('ip_score', 0)
    h_qual = max(0, 100 - h_s)
    h_txt = g_rs(h_qual)
    h_col = g_cl(h_qual)
    
    sb = d.get("site_bonuses_gt_zero", 0)
    total_new_bonuses = d.get('total_bonuses', 0) # Mapping to what ui.py expects
    fails = d.get('failures', 0)

    # Construction
    p_health = f"{h_txt}"
    p_idx = f"{idx:03d}"
    p_rate = f" [{c_var}]{int(sr):d}%[/]"
    p_status = f" [{sc}]{txt}{icon}[/]"
    p_stats = f"[green]{suc:03d}[/]/[red]{fails:03d}[/]"
    p_bonus = f"💎{sb:02d}|{total_new_bonuses:03d}"
    eta_color = get_eta_color(idx, N)
    p_time = f"⏱️ [{eta_color}]{time_str}[/]"
    p_url = f"🌐[bright_white]{url}[/]"

    log_line = f"{p_health}{p_idx}{p_rate}{p_status}{p_stats}{p_bonus}{p_time}{p_url}"
    cs.print(log_line)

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
        el = random.uniform(0.5, 4.5)
        time.sleep(el * 0.3) # Speed up for demo
        
        # Simulate Outcome
        is_fail = random.random() > 0.85
        if is_fail:
            failures += 1
            msg = random.choice(["E403 Forbidden", "E502 Bad Gateway"])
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
            'ip_score': random.randint(0, 20), # Low score = Good health
            'site_bonuses_gt_zero': sb
        }
        
        simulate_up(data)

if __name__ == "__main__":
    run_simulation()
