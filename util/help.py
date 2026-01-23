import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table

def show_help(verbose=False):
    """
    Displays help information for the main scraper.
    
    Args:
        verbose (bool): If True, displays the detailed 'man page' style help.
                        If False, displays the basic usage summary.
    """
    c = Console()
    
    if not verbose:
        # --- BASIC HELP ---
        c.print(Panel("[bold cyan]Gemini Scraper CLI[/bold cyan]", expand=False))
        
        c.print("\n[bold]Usage:[/bold]")
        c.print("  python main.py [OPTIONS]")
        
        t = Table(show_header=True, header_style="bold magenta")
        t.add_column("Option", style="cyan", width=20)
        t.add_column("Description")
        
        t.add_row("-h, --help", "Show this help message.")
        t.add_row("--manual", "Show detailed manual page.")
        t.add_row("-v, --verbose [LVL]", "Set verbosity: [green]min[/], [yellow]med[/], [red]max[/].")
        t.add_row("-r, --raw", "Save raw API responses to disk.")
        t.add_row("-s, --shuffle", "Randomize task order.")
        
        c.print(t)
        c.print("\n[dim]Run 'python main.py --manual' for full documentation.[/dim]\n")
        
    else:
        # --- VERBOSE MANUAL ---
        man_text = """
# NAME
    **main.py** - The core execution engine for the Bonus Scraper.

# SYNOPSIS
    python main.py [**-v** *level*] [**-r**] [**-s**]

# DESCRIPTION
    This script coordinates the scraping process. It manages a thread pool of workers
    to fetch data from casino APIs, processes the responses, calculates perceived
    values (PV), and updates the local SQLite database.

    It supports parallel execution using a mix of local IP and proxy servers (if configured).

# OPTIONS

    **-h**, **--help**
        Display the basic help summary and exit.

    **--manual**
        Display this detailed manual page.

    **-v**, **--verbose** [*level*]
        Control the amount of information printed to the console during runtime.
        
        *   **min** (Default)
            Minimal output. Displays a compact status line for each processed site.
            Errors are shown as short codes (e.g., E101).
            
        *   **med**
            Medium output. Error codes are accompanied by brief descriptions.
            
        *   **max**
            Maximum output. Prints full stack traces for unhandled exceptions
            and detailed debug information.

    **-r**, **--raw**
        Enable "Raw Mode". When set, the full JSON response received from the
        target API is saved to the `data/raw_responses/` directory.
        
        Files are named with the timestamp and domain:
        `YYYYMMDD_HHMMSS_domain_com.json`
        
        Use this for debugging parsing issues or auditing API changes.

    **-s**, **--shuffle**
        Force "Shuffle Mode". Normally, the scraper prioritizes sites based on
        their historical value (PV). This flag forces the task list to be
        randomized, ensuring that lower-priority or "cold" sites are checked.

# ENVIRONMENT
    The scraper relies on `in/config.ini` for settings (delays, credentials)
    and `in/proxies.txt` for proxy configuration.

# EXIT STATUS
    Returns 0 on successful execution (even if individual sites fail).
    Returns non-zero on fatal initialization errors.

# SEE ALSO
    `util/search.py`, `util/discover.py`
        "
        
        md = Markdown(man_text)
        c.print(md)
