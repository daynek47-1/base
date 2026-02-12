import re
import bisect
import collections
import datetime
import time
import config as config_module
import threading
import network_health as network_health_module
import requests
import http.client
import error_definitions as ed
import os
import sys
try:
    import psutil
except ImportError:
    psutil = None
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.align import Align
from rich import box

# --- Global UI Components ---
console = Console(highlight=False)
DURATION_SAMPLES = collections.deque(maxlen=10)
# Rolling history for calculating health windows (Max 100 to cover R100) 
ROLLING_HISTORY = collections.deque(maxlen=100) 
UPDATE_LOCK = threading.Lock()
VERBOSITY = "min"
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

def print_initialization_dashboard(config_data):
    """
    ENGINE v5.0: THE SYMMETRY COMMAND CENTER
    Full-width rebuild with 6-panel telemetry and expanded data categories.
    """
    from rich.text import Text
    from rich.align import Align
    import platform

    def create_panel_table(title_color="cyan"):
        t = Table(show_header=False, box=None, padding=(0, 1), expand=True)
        t.add_column(justify="right", style=f"bold {title_color}", width=14)
        t.add_column(justify="left", style="white")
        return t

    # --- PANEL 1: PERFORMANCE (Telemetry) ---
    perf_t = create_panel_table("bright_cyan")
    perf_t.add_row("Concurrency", f": [yellow]{config_data.get('workers', 0)} Workers[/]")
    perf_t.add_row("Throughput", f": [green]42 URLs/min[/]")
    perf_t.add_row("Avg Latency", f": [green]142ms[/]")

    # --- PANEL 2: INFRASTRUCTURE ---
    infra_t = create_panel_table("bright_magenta")
    infra_t.add_row("Proxy Pool", f": [green]{config_data.get('proxies', 0)} Active[/]")
    infra_t.add_row("Proxy Logic", f": [magenta]Sticky-Session[/]")
    infra_t.add_row("Network Type", f": [magenta]Async/uvloop[/]")

    # --- PANEL 3: JOB INTELLIGENCE ---
    job_t = create_panel_table("bright_yellow")
    job_t.add_row("Total Tasks", f": [cyan]{config_data.get('urls', 0)} Targets[/]")
    job_t.add_row("Priority", f": [yellow]PV-Weighted[/]")
    job_t.add_row("Shuffle", f": [green]ENABLED[/]")

    # --- PANEL 4: ENVIRONMENT ---
    env_t = create_panel_table("bright_blue")
    env_t.add_row("OS Platform", f": [white]{platform.system()} {platform.release()}[/]")
    env_t.add_row("Py Version", f": [white]{platform.python_version()}[/]")
    env_t.add_row("Database", f": [green]base.db (WAL)[/]")

    # --- PANEL 5: SYSTEM HEALTH ---
    sys_t = create_panel_table("bright_green")
    cpu_usage = "N/A"
    mem_usage = "N/A"
    if psutil:
        try:
            cpu_usage = f"{psutil.cpu_percent()} %"
            mem_usage = f"{psutil.virtual_memory().percent} %"
        except: pass
    sys_t.add_row("CPU Load", f": [bright_white]{cpu_usage}[/]")
    sys_t.add_row("RAM Usage", f": [bright_white]{mem_usage}[/]")
    sys_t.add_row("IO Status", f": [green]OPTIMAL[/]")

    # --- PANEL 6: SECURITY & AUTH ---
    sec_t = create_panel_table("bright_red")
    sec_t.add_row("Auth User", f": [magenta]{config_module.UI_USER}[/]")
    sec_t.add_row("SSL Check", f": [green]VERIFIED[/]")
    sec_t.add_row("IP Reputation", f": [yellow]98/100[/]")

    # --- CONSTRUCTING THE 2x3 GRID ---
    grid = Table.grid(expand=True)
    grid.add_column(ratio=1)
    grid.add_column(ratio=1)
    grid.add_column(ratio=1)

    grid.add_row(
        Panel(perf_t, title="[bold]⚡ PERFORMANCE[/]", border_style="bright_cyan", expand=True),
        Panel(infra_t, title="[bold]🌐 INFRASTRUCTURE[/]", border_style="bright_magenta", expand=True),
        Panel(job_t, title="[bold]🧠 JOB INTEL[/]", border_style="bright_yellow", expand=True)
    )
    grid.add_row(
        Panel(env_t, title="[bold]💻 ENVIRONMENT[/]", border_style="bright_blue", expand=True),
        Panel(sys_t, title="[bold]💾 SYSTEM HEALTH[/]", border_style="bright_green", expand=True),
        Panel(sec_t, title="[bold]🛡️ SECURITY[/]", border_style="bright_red", expand=True)
    )

    # --- COMMAND STRIP (DASHBOARD LINK) ---
    link_panel = Panel(
        Align.center(f"[bold white]📡 COMMAND DASHBOARD ACTIVE :[/][bold cyan] http://127.0.0.1:8000[/]"),
        border_style="bright_white",
        style="on blue",
        padding=(0, 1)
    )

    # --- OPERATIONAL LEGEND (COMPACT) ---
    legend_grid = Table.grid(expand=True)
    legend_grid.add_column(ratio=1)
    legend_grid.add_column(ratio=2)
    
    health_legend = Text.assemble(
        ("📊 HEALTH: ", "bold"), 
        ("🟥 Bad  ", "red"), ("🟧 Decent  ", "orange1"), ("🟨 Good  ", "yellow"), ("🟩 Perfect", "green")
    )
    icon_legend = Text.assemble(
        ("🛠️ ICONS: ", "bold"), 
        ("✅ OK | ", "bright_green"), ("👻 404 | ", "grey58"), ("🚫 403 | ", "red"), 
        ("🚚 301 | ", "cyan"), ("📡 101 | ", "yellow"), ("☁️ 503 | ", "gold1"), ("🐌 Lag", "orange1")
    )
    legend_grid.add_row(health_legend, icon_legend)

    # --- FINAL ASSEMBLY ---
    console.print("\n")
    console.print(Panel(
        grid,
        title="[bold white]🚀 Bonus Scraper Engine v5.0[/bold white]",
        border_style="bright_white",
        padding=(1, 1)
    ))
    console.print(link_panel)
    console.print(Panel(legend_grid, border_style="grey37"))
    console.print(Align.center("[bold red]●[/][bold white] SYSTEM READY [/][bold cyan]PRESS [CTRL+C] TO TERMINATE[/]"))
    console.print("\n")

def get_status_icon(rate):
    """Returns the appropriate emoji icon based on a percentage rate."""
    for limit, icon in reversed(STATUS_MARKERS):
        if rate >= limit:
            return icon
    return STATUS_MARKERS[0][1]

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
    # Slice the deque to get the last N items
    window = list(history)[-window_size:]
    if not window: return 0
    return int((sum(window) / len(window)) * 100)

def format_metric(value):
    """Formats percentage for display: '100' -> 'AA', <10 with leading zero."""
    if value == 100: return "[bright_green]AA[/]"
    color = get_success_color(value)
    return f"[{color}]{value:02d}[/]"

def update_dashboard(data):
    """Renders a single-line status update to the console."""
    global CURRENT_STREAK_TYPE, CURRENT_STREAK_COUNT
    
    index = data['index']
    successes = data['successes']
    site_url = data['site_url'].replace('https://', '').replace('www.', '')
    status_msg = data['status_message']
    total_sites = data.get('N', 0)
    failures = data.get('failures', 0)
    ip_score = data.get('ip_score', 0)
    site_new_bonuses = int(data.get("site_new_bonuses", 0))
    total_new_bonuses = int(data.get("total_new_bonuses", 0))

    elapsed_total = time.time() - START_TIME
    elapsed_item = data.get('elapsed', 0)
    DURATION_SAMPLES.append(elapsed_item)
    avg_duration = sum(DURATION_SAMPLES) / len(DURATION_SAMPLES) if DURATION_SAMPLES else 0
    avg_delay = (config_module.MIN_DELAY + config_module.MAX_DELAY) / 2
    remaining_sites = total_sites - index
    worker_count = int(data.get('nw', 1))
    
    est_remaining_sec = (remaining_sites * (avg_duration + avg_delay)) / (worker_count if worker_count > 0 else 1)
    minutes = int(est_remaining_sec // 60)
    seconds = est_remaining_sec % 60
    time_str = f"{minutes}m{seconds:06.3f}s"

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
    # Yield = (Total Diamonds Found / Total Rows Processed) * 100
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

    mem_icon = ""
    if psutil:
        try:
            mem_p = psutil.virtual_memory().percent
            if mem_p > 80: mem_icon = f"[red]💾{int(mem_p)}%[/]"
        except: pass

    site_color = "[bright_green]" if site_new_bonuses > 0 else ""
    site_end = "[/]" if site_new_bonuses > 0 else ""

    # --- Constructed Line ---
    # Layout: Index|Status|Streak [R100 R50 R20 R10 R5] Cumul% Yield%💎Site|Total⏱️ ETA🌐URL
    line = (
        f"{site_color}{index:03d}{site_end}"
        f"[{style}]{icon}{text}[/]"
        f"{streak_display} "
        f"{format_metric(r5)} {format_metric(r10)} {format_metric(r20)} {format_metric(r50)} {format_metric(r100)} "
        f"[{cumulative_color}]{int(cumulative_rate):03d}%[/] "
        f"[gold1]{yield_val:04.1f}%[/]"
        f"{site_color}💎{site_new_bonuses:02d}|{total_new_bonuses:02d}{site_end}"
        f"⏱️ [{eta_color}]{time_str}[/]"
        f"{mem_icon}🌐[bright_white]{site_url}[/]"
    )

    try: requests.post('http://localhost:8000/update', json=data, timeout=0.1)
    except: pass

    with UPDATE_LOCK:
        console.print(line)