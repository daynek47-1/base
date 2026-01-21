from rich.console import Console
from rich.table import Table

console = Console()

def print_palette():
    table = Table(title="Available Icon & Shape Palette")
    table.add_column("Category", style="bold cyan")
    table.add_column("Icons / Shapes", style="white")

    # Geometric
    table.add_row("Circles", "● ⬤ 🌑 ⚪ ○ ⭕ 🔘 ⦿ ◉ ◎")
    table.add_row("Squares", "■ ◼️ ◾ ◽ ◻️ ⬜ □ ▢ ▣ ▤ ▥ ▦ ▧ ▨ ▩")
    table.add_row("Triangles", "▲ ▼ ◀ ▶ △ ▽ ◁ ▷ ▴ ▾ ◂ ▸ ◢ ◣ ◤ ◥")
    table.add_row("Diamonds", "◆ ◇ ◈ ◊ ❖")
    
    # Tech / UI
    table.add_row("Tech", "⚡ 🔌 🔋 💾 💿 📀 🖥️ 💻 📱 📡 🛰️ 🔒 🔓 🔑 🗝️ 🔨 🔧 ⚙️ ⚖️ 🔗 📎")
    table.add_row("Status", "✅ ✔️ ☑️ ❌ ✖️ ❎ ➕ ➖ ➗ ❓ ❔ ❗ ❗️ ‼ ❕ ⚠️ 🚫 ⛔ 📛 💢 ♨️")
    table.add_row("Arrows", "➡️ ⬅️ ⬆️ ⬇️ ↗️ ↘️ ↙️ ↖️ ↕️ ↔️ 🔄 🔁 🔂 🔃 ⤵️ ⤴️ ↩️ ↪️")
    table.add_row("Charts", "📊 📉 📈 💹 📑 📋 📜 📄 📅 📆")
    
    # Metaphor
    table.add_row("Nature/Speed", "🚀 ✈️ 🚁 🚂 🚄 🚅 🏎️ 🏍️ 🐌 🐢 🐇 🐎 🐆 💨 🌪️ 🔥 💧 ❄️ 🧊")
    table.add_row("Faces/Roles", "👷 👮 🕵️ 💂 🤖 👽 👻 💀 ☠️ 👺 👹 🤡 🤠 🤴 👸")
    table.add_row("Objects", "💣 🛡️ 💊 💉 🩸 🧬 🔭 🔬 📦 🎁 🎈 🎀 🏮 🧧 🔔 🔕 📣 📢")

    console.print(table)

if __name__ == "__main__":
    print_palette()
