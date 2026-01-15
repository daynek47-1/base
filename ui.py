import re
import bisect
import collections
import datetime
import config as c
import threading
import network_health as nh
import requests
import http.client
import error_definitions as ed
from rich.console import Console

cs = Console(highlight=False)
DS = collections.deque(maxlen=10)
UL = threading.Lock()
VB = "min"
TUI_APP = None

SM = [
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"❤️"),
 (25.0,"🟧"),(35.0,"🟠"),(45.0,"🧡"),
 (50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),
 (75.0,"🟩"),(85.0,"🟢"),(95.0,"💚"),
 (100.0,"👑")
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
    wid = d.get('wid', '0') # Worker ID
    
    el = d.get('elapsed', 0)
    DS.append(el)
    avg_d = sum(DS) / len(DS) if DS else 0
    avg_del = (c.MIN_DELAY + c.MAX_DELAY) / 2
    rem = N - idx
    est = rem * (avg_d + avg_del)
    rem_td = datetime.timedelta(seconds=int(est))
    ft = (datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10))) + rem_td).strftime("%H:%M")
    
    hrs, r = divmod(int(est), 3600)
    mins = r // 60
    dur = f"{hrs}h{mins}m" if hrs > 0 else f"{mins}m"
    
    sr = (suc / idx * 100) if idx > 0 else 0
    s_sr = g_rs(sr)
    sb = int(d.get("site_bonuses_gt_zero", 0))
    c_var = g_cl(sr)
    
    v_msg = ""
    if msg.startswith("✅"):
        txt, icon, sc = "DONE", "✅", "green"
    else:
        m = re.search(r"E(\d+)", msg)
        if m:
            code = int(m.group(1))
            ei = ed.get_error_info(code)
            if VB == "min":
                txt, icon, sc = f"E{code}", "⛔", "red"
            elif VB == "med":
                txt, icon, sc = f"E{code}: {ei['brief']}", "⛔", "red"
            else:
                txt, icon, sc = f"E{code}: {ei['brief']}", "⛔", "red"
                v_msg = f"\n  [dim italic]└─ {ei['verbose']}[/]"
                if d.get('error_details'):
                    v_msg += f"\n  [dim]└─ Raw: {d.get('error_details')}[/]"
        else:
            txt, icon, sc = "FAIL", "⛔", "red"
            
    etc = f"[dim]{ft}/{dur}[/]"
    h_s = d.get('ip_score', 0)
    h_txt, h_col = nh.g_hs(h_s)
    
    try: requests.post('http://localhost:8000/update', json=d, timeout=0.1)
    except: pass
    
    log_line = f"[{h_col}]{h_txt}[/] {idx:03d} {s_sr} [bright_cyan]{sb:03d}[/]/[dodger_blue1]{tot:03d}[/] [{c_var}]{int(sr):03d}%[/] {s_sr} [{sc}]{txt}[/] {icon} {etc} 🌐 [bright_white]{url}[/]{v_msg}"

    if TUI_APP:
        # Map to TUI columns: ID, Status, Target, Metrics, Network, Details
        status_str = f"[{sc}]{icon} {txt}[/]"
        metrics_str = f"✅ {sb} | 📉 {int(sr)}% | 🏁 {idx}/{N}"
        network_str = f"[{h_col}]{h_txt}[/]"
        details_str = f"{etc} {v_msg.strip()}"
        
        TUI_APP.call_from_thread(TUI_APP.update_worker, wid, status_str, url, metrics_str, network_str, details_str)
        TUI_APP.call_from_thread(TUI_APP.write_log, log_line)
        # Get burned/cooling count
        try:
            burned_count = d.Q("SELECT COUNT(*) FROM proxy_health WHERE status IN ('cooling', 'blacklisted')")[0][0]
        except:
            burned_count = 0
            
        TUI_APP.call_from_thread(TUI_APP.update_stats, d.get('nw', '?'), str(suc), str(d['failures']), str(burned_count), f"[{h_col}]{h_txt} ({h_s})[/]")
        
        # Update Sparklines
        if msg.startswith("✅"):
            TUI_APP.call_from_thread(TUI_APP.update_sparkline, "success", 1)
            TUI_APP.call_from_thread(TUI_APP.update_sparkline, "failure", 0)
        else:
            TUI_APP.call_from_thread(TUI_APP.update_sparkline, "success", 0)
            TUI_APP.call_from_thread(TUI_APP.update_sparkline, "failure", 1)
            
    with UL:
        if not TUI_APP:
            cs.print(log_line)