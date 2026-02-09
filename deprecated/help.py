import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns

def show_main_menu():
    c = Console()
    
    # --- Header ---
    c.print(Panel.fit(
        "[bold cyan]🎰 Gemini Bonus Scraper Ecosystem - Main Help Menu[/bold cyan]", 
        subtitle="v2.0 - Stable",
        border_style="bright_blue"
    ))
    
    c.print("\n[italic]This system consists of several specialized utilities. Below are the primary entry points and their purposes.[/italic]\n")

    # --- Core Engine Section ---
    core_table = Table(title="Core Engine", box=None, header_style="bold magenta")
    core_table.add_column("Command", style="cyan")
    core_table.add_column("Description")
    core_table.add_row("python main.py", "Launch the multi-threaded scraping engine.")
    core_table.add_row("python main.py -h", "Quick help for scraper flags.")
    core_table.add_row("python main.py --manual", "Detailed manual page (MANPAGE style).")
    
    # --- Search & Analysis ---
    data_table = Table(title="Data & Analysis", box=None, header_style="bold magenta")
    data_table.add_column("Command", style="cyan")
    data_table.add_column("Description")
    data_table.add_row("python util/search.py", "Search bonuses in the database by name/merchant.")
    data_table.add_row("python util/export_history.py", "Export database records to CSV/JSON formats.")
    data_table.add_row("python util/ingest_bonuses.py", "Bulk import bonuses from external CSV files.")
    
    # --- Network & Discovery ---
    net_table = Table(title="Network & Discovery", box=None, header_style="bold magenta")
    net_table.add_column("Command", style="cyan")
    net_table.add_column("Description")
    net_table.add_row("python util/discover.py", "Crawl seed sites for new casino URLs.")
    net_table.add_row("python util/fetch_proxies.py", "Fetch live IPs from BrightData API.")
    net_table.add_row("python util/generate_sessions.py", "Generate virtual session-based proxies.")

    # --- Layout ---
    c.print(core_table)
    c.print("\n")
    c.print(data_table)
    c.print("\n")
    c.print(net_table)
    
    c.print("\n" + Panel(
        "[bold]Documentation Files:[/bold]\n"
        "• [yellow]docs/cliref.md[/yellow]    - Full CLI Argument Reference\n"
        "• [yellow]docs/FEATURES.md[/yellow]  - Technical Feature Breakdown\n"
        "• [yellow]LEGEND.md[/yellow]         - Symbol and Emoji Meanings",
        border_style="dim"
    ))

if __name__ == "__main__":
    show_main_menu()
