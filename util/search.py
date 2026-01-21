import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import db as d
import argparse
from rich.console import Console
from rich.table import Table

def s(q, mpv=0):
    sql = """
    SELECT b.url, b.external_id, b.amount, b.perceived_value, r.json_data 
    FROM b 
    JOIN raw_data r ON b.raw_json_hash = r.hash 
    WHERE (b.merchant_name LIKE ? OR b.bonus_name LIKE ?) AND b.perceived_value >= ?
    ORDER BY b.perceived_value DESC
    """
    return d.Q(sql, (f"%{q}%", f"%{q}%", mpv))

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Global Bonus Search")
    p.add_argument("query", help="Search query (FTS5 syntax)")
    p.add_argument("--pv", type=float, default=0, help="Minimum PV")
    a = p.parse_args()

    cs = Console()
    r = s(a.query, a.pv)

    if not r:
        cs.print("[red]No results found.[/]")
        sys.exit(0)

    tb = Table(title=f"Search Results: {a.query}")
    tb.add_column("Site", style="cyan")
    tb.add_column("ID", style="magenta")
    tb.add_column("Value", style="green")
    tb.add_column("PV", style="bold yellow")
    tb.add_column("Details", style="dim")

    for u, eid, v, pv, raw in r:
        tb.add_row(u, str(eid), f"{v:.2f}", f"{pv:.2f}", raw[:50] + "...")

    cs.print(tb)
