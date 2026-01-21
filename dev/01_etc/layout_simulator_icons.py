import random

class Simulator:
    def __init__(self):
        self.urls = [
            "ijoker88au.com", "google.com", "example.org", "api.service.net",
            "bet365.com"
        ]
        self.total = 50

    def get_data(self):
        idx = random.randint(1, 150)
        sb = random.randint(0, 50) 
        suc = random.randint(0, idx)
        fails = idx - suc
        sr = (suc / idx * 100) if idx > 0 else 0
        hist_sr = random.randint(40, 99)

        # Enhanced Status Logic
        status_types = [
            ("✅", "DONE", "🏁"), 
            ("⛔", "E503", "🚧"), 
            ("⛔", "E404", "👻"), 
            ("⛔", "E403", "🛡️"),
            ("✅", "DONE", "🏁")
        ]
        icon, txt, icon_alt = random.choice(status_types)
        
        el = random.uniform(0.1, 9.9)
        h_txt = random.choice(["🟢", "🟡", "🔴"])
        
        bh = "💚" if sr > 80 else "🟡" if sr > 50 else "🔴"
        rh = "💚" if hist_sr > 80 else "🟡" if hist_sr > 50 else "🔴"
        
        mins = random.randint(0, 5)
        secs = random.randint(0, 59)
        
        mem = random.randint(100, 999)
        wid = random.randint(1, 9)
        tp = random.uniform(0.1, 9.9)
        
        # Circled Numbers for Workers
        wid_icons = ["0", "①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨"]
        wid_icon = wid_icons[wid] if wid < 10 else str(wid)

        # Trend Icon
        trend = random.choice(["📈", "📉", "➡️"])

        d = {
            "h": h_txt, "id": f"{idx:03d}", "rh": rh, "bf": f"{sb:03d}", "bt": f"{self.total:03d}", 
            "bh": bh, "rp": f"{int(sr):03d}%", 
            "st_i": icon, "st_t": txt, "st_alt": icon_alt,
            "tm": f"{mins:02d}:{secs:02d}", 
            "sc": f"{suc:02d}", "fc": f"{fails:02d}", 
            "lat": f"{el:04.1f}", "wid": f"{wid:02d}", "wid_i": wid_icon,
            "mem": f"{mem:03d}MB", 
            "err": f"{random.randint(0,9):01d}", "tp": f"{tp:04.1f}/s",
            "url": random.choice(self.urls),
            "trend": trend
        }
        
        # Prefix Construction (Standard)
        d['prefix'] = f"{d['h']}{d['id']}{d['rh']}{d['bf']}/{d['bt']}{d['bh']}{d['rp']}"
        
        # Padded version
        def vpad(s, w):
            l = 0
            for c in s:
                l += 2 if ord(c) > 1000 else 1
            return s + " " * max(0, w - l)
            
        d['prefix_pad'] = vpad(d['prefix'], 20)
        return d

def render():
    sim = Simulator()
    data_points = [sim.get_data() for _ in range(5)]
    
    layouts = [
        {
            "name": "1. Status Icons Replacement",
            "legend": "Replaced text codes (DONE/E404) with icons (🏁/👻/🚧/🛡️).",
            "fmt": (
                "{prefix} {st_alt}       ⏱️{tm}      ⚡{lat}\n"
                "                  💾{mem}    📊{sc}/{fc}    🚀{tp}       🌐{url}"
            )
        },
        {
            "name": "2. Worker & Trends",
            "legend": "Worker ID -> ①-⑨. Latency Trend -> 📈/📉.",
            "fmt": (
                "{prefix} {st_i}{st_t:<4} ⏱️{tm}      ⚡{lat}{trend}\n"
                "                  💾{mem}    📊{sc}/{fc}    👷{wid_i}          🌐{url}"
            )
        },
        {
            "name": "3. Minimalist Symbols",
            "legend": "Removed 'DONE' entirely. Success/Fail labeled with ✔️/✖️.",
            "fmt": (
                "{prefix} {st_i}          ⏱️{tm}      ⚡{lat}\n"
                "                  💾{mem}    ✔️{sc} ✖️{fc}   🚀{tp}       🌐{url}"
            )
        },
        {
            "name": "4. The 'Emoji Only' Row",
            "legend": "Row 1 is almost entirely abstract symbols.",
            "fmt": (
                "{prefix} {st_alt}          ⏱️{tm}      ⚡{lat}{trend}\n"
                "                  💾{mem}    ✔️{sc} ✖️{fc}   👷{wid_i}          🌐{url}"
            )
        },
        {
            "name": "5. High Density Icons",
            "legend": "Combines all replacements.",
            "fmt": (
                "{prefix} {st_alt}          ⏱️{tm}      ⚡{lat}{trend}\n"
                "                  💾{mem}    📊{sc}:{fc}    🚀{tp} 👷{wid_i}    🌐{url}"
            )
        }
    ]

    print("# Experimental Icon Layouts\n")
    
    for layout in layouts:
        print(f"## {layout['name']}")
        print(f"**Legend:** {layout['legend']}\n")
        print("```text")
        
        for d in data_points:
            # We need to manually handle the indent for the second line based on prefix width
            # Prefix visual width is approx 20.
            # Using basic string formatting here for simplicity in this experiment.
            print(layout['fmt'].format(**d))
            
        print("```\n")

if __name__ == "__main__":
    render()
