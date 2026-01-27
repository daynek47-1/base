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
[bold cyan]NAME[/bold cyan]
    [bold green]main.py[/bold green] - The core execution engine for the Bonus Scraper.

[bold cyan]SYNOPSIS[/bold cyan]
    python main.py [[bold yellow]-v[/bold yellow] [italic]level[/italic]] [[bold yellow]-r[/bold yellow]] [[bold yellow]-s[/bold yellow]]

[bold cyan]DESCRIPTION[/bold cyan]
    This script coordinates the scraping process. It manages a thread pool of workers
    to fetch data from casino APIs, processes the responses, calculates perceived
    values (PV), and updates the local SQLite database.

    It supports parallel execution using a mix of local IP and proxy servers (if configured).

[bold cyan]OPTIONS[/bold cyan]

    [bold green]-h[/bold green], [bold green]--help[/bold green]
        Display the basic help summary and exit.

    [bold green]--manual[/bold green]
        Display this detailed manual page.

    [bold green]-v[/bold green], [bold green]--verbose[/bold green] [[italic]level[/italic]]
        Control the amount of information printed to the console during runtime.
        
        *   [yellow]min[/yellow] (Default)
            Minimal output. Displays a compact status line for each processed site.
            Errors are shown as short codes (e.g., [red]E101[/red]).
            
        *   [yellow]med[/yellow]
            Medium output. Error codes are accompanied by brief descriptions.
            
        *   [yellow]max[/yellow]
            Maximum output. Prints full stack traces for unhandled exceptions
            and detailed debug information.

    [bold green]-r[/bold green], [bold green]--raw[/bold green]
        Enable "Raw Mode". When set, the full JSON response received from the
        target API is saved to the [underline]data/raw_responses/[/underline] directory.
        
        Files are named with the timestamp and domain:
        [dim]YYYYMMDD_HHMMSS_domain_com.json[/dim]
        
        Use this for debugging parsing issues or auditing API changes.

    [bold green]-s[/bold green], [bold green]--shuffle[/bold green]
        Force "Shuffle Mode". Normally, the scraper prioritizes sites based on
        their historical value (PV). This flag forces the task list to be
        randomized, ensuring that lower-priority or "cold" sites are checked.

[bold cyan]ENVIRONMENT[/bold cyan]
    The scraper relies on [bold]in/config.ini[/bold] for settings (delays, credentials)
    and [bold]in/proxies.txt[/bold] for proxy configuration.

[bold cyan]EXIT STATUS[/bold cyan]
    Returns [green]0[/green] on successful execution (even if individual sites fail).
    Returns non-zero on fatal initialization errors.

[bold cyan]SEE ALSO[/bold cyan]
    [italic]util/search.py[/italic], [italic]util/discover.py[/italic]
        """
        
        c.print(man_text)
