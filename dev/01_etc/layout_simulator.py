import random
import time

class Simulator:
    def __init__(self):
        self.urls = [
            "ijoker88au.com", "google.com", "example.org", "api.service.net",
            "very-long-domain-name-test.co.uk", "short.io", "test-site.com"
        ]
        self.total = 50

    def get_data(self, i):
        idx = random.randint(1, 150)
        sb = random.randint(0, 50) 
        suc = random.randint(0, idx)
        fails = idx - suc
        sr = (suc / idx * 100) if idx > 0 else 0
        hist_sr = random.randint(40, 99)

        status_types = [
            ("✅", "DONE", "🏁"), 
            ("⛔", "E503", "🚧"), 
            ("⛔", "E404", "👻"), 
            ("⛔", "E403", "🛡️"),
            ("✅", "DONE", "🏁")
        ]
        icon, txt, icon_alt = random.choice(status_types)
        
        el = random.uniform(0.1, 9.9)
        avg_d = random.uniform(2.0, 5.0)
        h_txt = random.choice(["🟢", "🟡", "🔴"])
        
        bh = "💚" if sr > 80 else "🟡" if sr > 50 else "🔴"
        rh = "💚" if hist_sr > 80 else "🟡" if hist_sr > 50 else "🔴"
        
        mins = random.randint(0, 5)
        secs = random.randint(0, 59)
        dur_m = random.randint(20, 99)
        
        mem = random.randint(100, 999)
        cpu = random.randint(1, 99)
        wid = random.randint(1, 9)
        tp = random.uniform(0.1, 9.9)
        
        wid_icons = ["0", "①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨"]
        wid_i = wid_icons[wid] if wid < 10 else str(wid)
        trend = random.choice(["📈", "📉", "➡️"])

        return {
            "h": h_txt, "id": f"{idx:03d}", "rh": rh, "bf": f"{sb:03d}", "bt": f"{self.total:03d}", 
            "bh": bh, "rp": f"{int(sr):03d}%", "st_i": icon, "st_t": txt, "st_a": icon_alt,
            "tm": f"{mins:02d}:{secs:02d}", "td": f"{dur_m:02d}m", "sc": f"{suc:02d}", "fc": f"{fails:02d}", 
            "lat": f"{el:04.1f}", "avg": f"{avg_d:04.1f}", "wid": f"{wid:02d}", "wi": wid_i,
            "url": self.urls[i % len(self.urls)], "mem": f"{mem:03d}MB", "cpu": f"{cpu:02d}%", 
            "err": f"{random.randint(0,9):01d}", "tp": f"{tp:04.1f}/s", "tr": trend
        }

def render():
    sim = Simulator()
    data_points = [sim.get_data(i) for i in range(5)]
    
    PREFIX_FMT = "{h}{id}{rh}{bf}/{bt}{bh}{rp}"
    
    layouts = [
        {
            "name": "1. Reference Icons (Single Line)",
            "legend": "[Prefix] [Status] [Time] [Stats] [Lat] [Work] [Err] [URL]",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_i}{st_t:<4} ⏱️{tm}/{td} 📊{sc}/{fc} ⚡{lat} 👷{wi} ❌{err} 🌐{url}"
        },
        {
            "name": "2. Abstract Status",
            "legend": "Replaces text DONE/E404 with symbols 🏁/👻.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_a} ⏱️{tm}/{td} 📊{sc}/{fc} ⚡{lat} 🚀{tp} 👷{wi} ❌{err} 🌐{url}"
        },
        {
            "name": "3. Throughput Priority",
            "legend": "Moves Rocket icon early.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 🚀{tp} {st_i}{st_t:<4} ⏱️{tm} 📊{sc}/{fc} ⚡{lat} 👷{wi} 🌐{url}"
        },
        {
            "name": "4. System Focused",
            "legend": "Adds Mem/CPU to the single line.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 💾{mem} 🖥️{cpu} {st_i}{st_t:<4} ⏱️{tm} ⚡{lat} 👷{wi} 🌐{url}"
        },
        {
            "name": "5. Trend Watcher",
            "legend": "Includes latency trends 📈/📉.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_i}{st_t:<4} ⚡{lat}{tr} ⏱️{tm} 📊{sc}/{fc} 🚀{tp} 👷{wi} 🌐{url}"
        },
        {
            "name": "6. Minimalist Symbol Mix",
            "legend": "Removes labels like 'DONE' and 'MB'.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_a} ⏱️{tm} 📊{sc}:{fc} ⚡{lat} 👷{wi} ❌{err} 🌐{url}"
        },
        {
            "name": "7. Error Auditor",
            "legend": "Puts errors and fails early.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} ❌{err} 📊{sc}/{fc} {st_i}{st_t:<4} ⏱️{tm} ⚡{lat} 👷{wi} 🌐{url}"
        },
        {
            "name": "8. Resource & Net",
            "legend": "Packs system and network together.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 💾{mem} ⚡{lat} 🚀{tp} {st_i}{st_t:<4} 📊{sc}/{fc} 👷{wi} 🌐{url}"
        },
        {
            "name": "9. Worker Centric",
            "legend": "Worker ID early.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 👷{wi} {st_i}{st_t:<4} ⏱️{tm} 📊{sc}/{fc} ⚡{lat} 🚀{tp} 🌐{url}"
        },
        {
            "name": "10. Compact Block",
            "legend": "Uses square brackets for grouping.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} [{st_a}][⏱️{tm}][📊{sc}/{fc}][⚡{lat}][🚀{tp}] 👷{wi} 🌐{url}"
        },
        {
            "name": "11. High Speed",
            "legend": "Throughput and Latency first.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 🚀{tp} ⚡{lat}{tr} {st_i}{st_t:<4} ⏱️{tm} 👷{wi} 🌐{url}"
        },
        {
            "name": "12. Stats Only",
            "legend": "Very dense count view.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} 📊{sc}/{fc} ❌{err} 🏁{st_a} ⏱️{tm} ⚡{lat} 👷{wi} 🌐{url}"
        },
        {
            "name": "13. Time First (After Prefix)",
            "legend": "Timeline focused.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} ⏱️{tm}/{td} 👷{wi} {st_i}{st_t:<4} 📊{sc}/{fc} ⚡{lat} 🌐{url}"
        },
        {
            "name": "14. Full Icon Row",
            "legend": "All metrics as icons/values.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_a} 💾{mem} 🖥️{cpu} ⏱️{tm} 📊{sc}/{fc} ⚡{lat} 👷{wi} 🌐{url}"
        },
        {
            "name": "15. The Ultra Sink",
            "legend": "Every single variable on one line.",
            "fmt": "{h}{id}{rh}{bf}/{bt}{bh}{rp} {st_i}{st_t:<4} {st_a} ⏱️{tm} 💾{mem} 🖥️{cpu} 📊{sc}/{fc} ⚡{lat}↑/{avg} 🚀{tp} ❌{err} 👷{wi} 🌐{url}"
        }
    ]

    print("# One-Line Kitchen Sink Layouts\n")
    for layout in layouts:
        print(f"## {layout['name']}\nLegend: {layout['legend']}\n```text")
        for d in data_points:
            print(layout['fmt'].format(**d))
        print("```\n")

if __name__ == "__main__":
    render()