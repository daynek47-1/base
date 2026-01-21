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
import psutil
import os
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
    wid = d.get('wid', '0')
    fails = d.get('failures', 0)
    ips = d.get('ip_score', 0)
    sb = int(d.get("site_bonuses_gt_zero", 0))

    # Timing & Throughput
    el_total = time.time() - START_TIME
    thru = idx / el_total if el_total > 0 else 0
    
    el_item = d.get('elapsed', 0)
    DS.append(el_item)
    avg_d = sum(DS) / len(DS) if DS else 0
    avg_del = (c.MIN_DELAY + c.MAX_DELAY) / 2
    rem = N - idx
    est_rem_sec = rem * (avg_d + avg_del)
    
    total_sec = el_total + est_rem_sec
    dur_str = f"{int(total_sec // 60)}m"
    
    eta = (datetime.datetime.now() + datetime.timedelta(seconds=est_rem_sec)).strftime("%H:%M")
    
    et_m, et_s = divmod(int(el_total), 60)
    et_h, et_m = divmod(et_m, 60)
    el_str = f"{et_h:02d}:{et_m:02d}:{et_s:02d}" if et_h > 0 else f"{et_m:02d}m{et_s:02d}s"

    # Health & Success
    sr = (suc / idx * 100) if idx > 0 else 0
    s_h = g_rs(sr)
    c_sr = g_cl(sr)
    
    # Proxy Health
    p_h = g_rs(max(0, 100 - ips))
    
    # Historical Health (Mocked for now as we don't pass it in d)
    # We could simulate it based on site url or just use a neutral yellow circle
    h_h = "🟡"
    
    # Status
    if msg.startswith("✅"):
        txt, icon, sc = "DONE", "✅", "bright_green"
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
        txt, icon, sc = (f"E{m.group(1)}", "⛔", "red") if m else ("FAIL", "⛔", "red")

    # System Stats
    cpu = psutil.cpu_percent()
    mem_mb = psutil.Process(os.getpid()).memory_info().rss / 1024 / 1024
    
    # Throughput average (simulated/calculated)
    thru_avg = thru # Simplification
    
    # Formatting
    # Line 1: [ProxyH][Count][RunH][Run%][HistH][Bonuses/TotalBonusesRun]📊[Success/Fail]❌[Err]✅[StatusText]🌐[URL]
    l1 = f"{p_h}{idx:03d}{s_h}[{c_sr}]{int(sr):03d}%[/]{h_h}{sb:03d}/{tot:03d}📊{suc:03d}/{fails:03d}❌{fails} {icon}[{sc}]{txt}[/]🌐[bright_white]{url}[/]"
    
    # Line 2: [CPU]💾[Mem]📶[LatCurrent]/[LatAvg]🚀[ThruCurrent]/[ThruAvg]👷[Wid]⏱️[Elapsed]/[TotalDuration] @[ETA]
    l2 = f"🖥️{int(cpu)}%💾{int(mem_mb)}m📶{el_item:.1f}/{avg_d:.1f}🚀{thru:.1f}/{thru_avg:.1f}👷{int(wid)+1}⏱️{el_str}/{dur_str} @{eta}"

    try: requests.post('http://localhost:8000/update', json=d, timeout=0.1)
    except: pass

    with UL:
        cs.print(l1)
        cs.print(l2)