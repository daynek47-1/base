import re,bisect;from rich.console import Console
console=Console()
SYMBOL_MAP=[(0.0,"💀"),(2.5,"⚪"),(5.0,"🔘"),(7.5,"⚫"),(10.0,"🌑"),(12.5,"🌘"),(15.0,"🌗"),(17.5,"🌖"),(20.0,"🌕"),(22.5,"🔴"),(25.0,"♈"),(27.5,"❤️ "),(30.0,"🟠"),(32.5,"♊"),(35.0,"🧡"),(37.5,"🟡"),(40.0,"♌"),(42.5,"💛"),(45.0,"🟢"),(47.5,"♍"),(50.0,"💚"),(52.5,"🔵"),(55.0,"♐"),(57.5,"💙"),(60.0,"🟣"),(62.5,"♒"),(65.0,"💜"),(67.5,"🩷"),(70.0,"💖"),(72.5,"✨"),(75.0,"🌟"),(77.5,"⭐"),(80.0,"🥉"),(82.5,"🥈"),(85.0,"🥇"),(87.5,"🏅"),(90.0,"🎖️"),(92.5,"🏆"),(95.0,"⚜️"),(97.5,"👑")]
def get_rate_symbol(rate):
 idx=bisect.bisect_right(SYMBOL_MAP,(rate,""))-1
 return SYMBOL_MAP[max(0,idx)][1]
def update(d):
 idx,suc,fail,tot,url,msg=d['index'],d['successes'],d['failures'],d['total_bonuses'],d['site_url'].replace('https://','').replace('www.',''),d['status_message']
 sr=(suc/idx*100)if idx>0 else 0
 fr=(fail/idx*100)if idx>0 else 0
 sym=get_rate_symbol(sr)
 b_char=str(d.get("site_bonuses_gt_zero",0))
 if msg.startswith("✅"):txt,icon,col="DONE","✅","bright_green"
 else:
  m=re.search(r"E(\d+)",msg);txt=f"E{m.group(1)}"if m else"FAIL"
  icon,col="⛔","bright_red"
 console.print(f"[bold white]{idx:03d}[/bold white]{sym} [green]🟩{suc:03d}/{sr:02.0f}%[/green][red]🟥{fail:03d}/{fr:02.0f}%[/red][cyan]🔷{tot}🆕{b_char}[/cyan][{col}]{sym}{txt}{icon}[/{col}][dim]{url}[/dim]")
