import db,sys,argparse as a;from rich.console import Console;from rich.table import Table
S=lambda q,p=0:db.Q("SELECT b.u,b.eid,b.v,b.pv,b.raw FROM b JOIN b_fts ON b.rowid=b_fts.rowid WHERE b_fts MATCH ? AND b.pv>=? ORDER BY b.pv DESC",(q,p))
if __name__=="__main__":
 p=a.ArgumentParser();p.add_argument("query");p.add_argument("--pv",type=float,default=0);A=p.parse_args();c=Console();r=S(A.query,A.pv)
 if not r:c.print("[red]No results.[/]");sys.exit(0)
 t=Table(title=f"Results: {A.query}");[t.add_column(x)for x in["Site","ID","Value","PV","Details"]];[t.add_row(u,str(e),f"{v:.2f}",f"{p:.2f}",w[:50]+"...")for u,e,v,p,w in r];c.print(t)
