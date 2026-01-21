import re
import bisect
import collections
import datetime
import time
import config as c
import threading
import network_health as nh
import requests
import http.client
import error_definitions as ed
from rich.console import Console
from rich.text import Text

cs = Console(highlight=False)
DS = collections.deque(maxlen=10)
UL = threading.Lock()
VB = "min"
START_TIME = time.time()

SM = [
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"♥️"),
 (25.0,"🟧"),(35.0,"🟠"),(45.0,"🧡"),
 (50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),
 (75.0,"🟩"),(85.0,"🟢"),(95.0,"💚"),
 (100.0,"💚")
]

def print_legend():
    """Prints a legend for the console icons."""
    l_text = """
[bold underline]Console Legend[/]
[bold]Health Gradient:[/] 🟥🔴♥️  🟧🟠🧡  🟨🟡💛  🟩🟢💚
[bold]Proxy H (1):[/] 💚 Safe  🟨 Caution  🟥 High Risk
[bold]Status:[/] 🏁[bright_green]Success[/]  👻[grey58]Not Found[/]  🔒[deep_pink2]Blocked[/]  🚧[gold1]Maint[/]  🐌[orange1]Timeout[/]
[bold]Metrics:[/] ⏱️ Time  📊Stats  📶Lat  👷Work  🌐URL
    """
    cs.print(l_text.strip())
    cs.print("─" * 60, style="dim")

# Call once on module load or init
print_legend()

def g_rs(r):
    i = bisect.bisect_right(SM, (r, "zzzz")) - 1
    return SM[max(0, i)][1]

def g_cl(p):
    if p < 50: r, g = 255, int(255 * (p / 50)) 
    else: g, r = 255, int(255 * ((100 - p) / 50))
    return f"#{r:02x}{g:02x}00"

def up(d):
    idx, suc, tot = d['index'], d['successes'], d['total_bonuses']
    url = d['site_url'].replace('https://', '').replace('www.', '')
    msg, N = d['status_message'], d.get('N', 0)
    wid = d.get('wid', '0') # Worker ID
    
    el = d.get('elapsed', 0)
    DS.append(el)
    avg_d = sum(DS) / len(DS) if DS else 0
    avg_del = (c.MIN_DELAY + c.MAX_DELAY) / 2
    rem = N - idx
    est = rem * (avg_d + avg_del)
    
    hrs, r = divmod(int(est), 3600)
    mins = r // 60
    # Total minutes for compact display
    total_mins = int(est) // 60
    dur = f"{total_mins:02d}m"
    
    # Elapsed time from start
    el_total = time.time() - START_TIME
    et_m, et_s = divmod(int(el_total), 60)
    et_h, et_m = divmod(et_m, 60)
    el_str = f"{et_h:02d}:{et_m:02d}:{et_s:02d}" if et_h > 0 else f"{et_m:02d}:{et_s:02d}"

    sr = (suc / idx * 100) if idx > 0 else 0
    s_sr = g_rs(sr)
    c_var = g_cl(sr)
    
    v_msg = ""
    # Enhanced Icon Logic with Color Coding
    if msg.startswith("✅"):
        txt, icon, sc = "DONE", "🏁", "bright_green"
    elif "404" in msg:
        txt, icon, sc = "E404", "👻", "grey58"
    elif "403" in msg:
        txt, icon, sc = "E403", "🛡️", "deep_pink2"
    elif "503" in msg:
        txt, icon, sc = "E503", "🚧", "gold1"
    elif "Timeout" in msg or "408" in msg:
        txt, icon, sc = "TIME", "🐌", "orange1"
    else:
        m = re.search(r"E(\d+)", msg)
        if m:
            code = int(m.group(1))
            ei = ed.get_error_info(code)
            txt, icon, sc = f"E{code}", "⛔", "red"
            # Optional verbose
            # v_msg = f"\n  [dim italic]└─ {ei['brief']}[/]"
        else:
            txt, icon, sc = "FAIL", "⛔", "red"
            
    h_s = d.get('ip_score', 0)
    # Invert Risk Score to map to Success Gradient (Low Risk = High Quality)
    h_qual = max(0, 100 - h_s)
    h_txt = g_rs(h_qual)
    h_col = g_cl(h_qual)
    
    sb = int(d.get("site_bonuses_gt_zero", 0))
    fails = d.get('failures', 0)
    
    try: requests.post('http://localhost:8000/update', json=d, timeout=0.1)
    except: pass
    
    # User's Reference Layout:
    # 🟢020💚003/050💚100%✅DONE⏱️01:22/55m📊20/0⚡5.8↑/4.2👷1🌐ijoker88au.com
    
    # Components
    p_health = f"[{h_col}]{h_txt}[/]"
    p_idx = f"[white]{idx:03d}[/]"
    p_bonus = f"{s_sr}[bright_cyan]{sb:03d}[/]/[dodger_blue1]{tot:03d}[/]"
    p_rate = f"{s_sr}[{c_var}]{int(sr):03d}%[/]"
    p_status = f"[{sc}]{icon}{txt}[/]"
    p_time = f"⏱️ {el_str}/{dur}"
    p_stats = f" [dim]📊[green]{suc}[/]/[red]{fails}[/]"
    p_speed = f"⚡{el:.1f}↑/{avg_d:.1f}"
    p_worker = f"👷{int(wid)+1}[/]"
    p_url = f"🌐[bright_white]{url}[/]"

    # Consolidated Line
    log_line = f"{p_health}{p_idx}{p_bonus}{p_rate} {p_status} {p_time}{p_stats}{p_speed}{p_worker}{p_url}{v_msg}"

    with UL:
        cs.print(log_line)