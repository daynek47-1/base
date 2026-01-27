import sqlite3
import argparse
import sys
import os

# ANSI Colors
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def get_db_connection(db_path="data/base.db"):
    if not os.path.exists(db_path):
        print(f"{Colors.RED}Error: Database not found at {db_path}{Colors.ENDC}")
        sys.exit(1)
    return sqlite3.connect(db_path)

def check_schema(args):
    """Prints the schema of the specified table (default: b)."""
    table = args.table
    print(f"{Colors.HEADER}Schema for table '{table}':{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        if not columns:
            print(f"{Colors.YELLOW}Table '{table}' not found or empty.{Colors.ENDC}")
        else:
            for col in columns:
                # cid, name, type, notnull, dflt_value, pk
                pk = f" {Colors.YELLOW}(PK){Colors.ENDC}" if col[5] else ""
                print(f" - {Colors.BOLD}{col[1]}{Colors.ENDC} ({col[2]}){pk}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def check_stats(args):
    """Prints recent run statistics."""
    print(f"{Colors.HEADER}Recent Run Statistics:{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # Check if table m exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='m'")
        if not cursor.fetchone():
            print(f"{Colors.YELLOW}Metrics table 'm' not found.{Colors.ENDC}")
            return

        cursor.execute("SELECT timestamp, total_scraped, new_bonuses, errors FROM m ORDER BY rid DESC LIMIT 5")
        runs = cursor.fetchall()
        
        print(f"{ 'Timestamp':<25} | {'Total':<8} | {'New':<8} | {'Errors':<8}")
        print("-" * 60)
        for r in runs:
            ts, tot, new, err = r
            print(f"{ts:<25} | {tot:<8} | {new:<8} | {err:<8}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def get_bonuses(args):
    """Prints the most recently discovered bonuses."""
    limit = args.limit
    sort_col = "last_seen_at" if args.sort == "last" else "first_seen_at"
    
    print(f"{Colors.HEADER}Recent Bonuses (Sorted by {sort_col}):{Colors.ENDC}")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if table b exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='b'")
        if not cursor.fetchone():
            print(f"{Colors.RED}Table 'b' (bonuses) not found.{Colors.ENDC}")
            return

        query = f"""
            SELECT merchant_name, bonus_name, amount, perceived_value, {sort_col} 
            FROM b 
            ORDER BY {sort_col} DESC 
            LIMIT ?
        """
        cursor.execute(query, (limit,))
        rows = cursor.fetchall()
        
        if not rows:
            print(f"{Colors.YELLOW}No bonuses found.{Colors.ENDC}")
        else:
            print(f"{ 'Merchant':<20} | {'Bonus Name':<30} | {'Amount':<10} | {'PV':<10} | {'Date'}")
            print("-" * 100)
            for row in rows:
                m, n, a, pv, d = row
                m = m if m else "Unknown"
                n = n if n else "Unknown"
                a = str(a) if a is not None else "0"
                pv = f"{pv:.2f}" if pv is not None and isinstance(pv, (int, float)) else str(pv)
                d = d if d else "N/A"
                
                # Truncate
                m = (m[:17] + '..') if len(m) > 17 else m
                n = (n[:27] + '..') if len(n) > 27 else n
                
                print(f"{m:<20} | {n:<30} | {a:<10} | {pv:<10} | {d}")
    except Exception as e:
        print(f"{Colors.RED}Error: {e}{Colors.ENDC}")
    finally:
        if 'conn' in locals(): conn.close()

def main():
    parser = argparse.ArgumentParser(description="Bonus Engine Diagnostic Tool")
    subparsers = parser.add_subparsers(title="Commands", dest="command")

    # Schema Command
    parser_schema = subparsers.add_parser("schema", help="Show table schema")
    parser_schema.add_argument("table", nargs="?", default="b", help="Table name (default: b)")
    parser_schema.set_defaults(func=check_schema)

    # Stats Command
    parser_stats = subparsers.add_parser("stats", help="Show recent run stats")
    parser_stats.set_defaults(func=check_stats)

    # Bonuses Command
    parser_bonuses = subparsers.add_parser("bonuses", help="Show recent bonuses")
    parser_bonuses.add_argument("-n", "--limit", type=int, default=10, help="Number of bonuses to show")
    parser_bonuses.add_argument("-s", "--sort", choices=["first", "last"], default="first", help="Sort by first_seen_at or last_seen_at")
    parser_bonuses.set_defaults(func=get_bonuses)

    args = parser.parse_args()

    if args.command:
        args.func(args)
    else:
        # Default behavior if no command: run stats then bonuses
        # Mock args for default run
        print(f"{Colors.BOLD}Running full diagnostic...{Colors.ENDC}\n")
        check_stats(None)
        print()
        class MockArgs:
            limit = 10
            sort = "last"
        get_bonuses(MockArgs())

if __name__ == "__main__":
    main()
