
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Static, DataTable, Log, Label, Button, TabbedContent, TabPane
from textual.binding import Binding
import sys

class WorkerMatrix(DataTable):
    def on_mount(self) -> None:
        self.add_columns("ID", "Status", "Action", "Target", "Proxy", "Stats", "Elapsed")
        self.add_rows([
            ("1", "🟢 Active", "Scraping", "example.com", "192.168.1.1", "5/0/5", "1.2s"),
            ("2", "🟡 Retry", "Connecting", "test.site", "10.0.0.1", "2/1/3", "5.0s"),
            ("3", "🔴 Error", "Timeout", "fail.org", "127.0.0.1", "0/5/5", "15.0s"),
            ("4", "⚪ Sleep", "Waiting", "-", "-", "10/0/10", "0.0s"),
        ])

class SidebarContent(Container):
    def compose(self) -> ComposeResult:
        yield Label("[bold]System Status[/bold]")
        yield Label("Active Threads: 4")
        yield Label("Total Success: 17")
        yield Label("Total Failures: 6")
        yield Label("IP Score: 15 (Good)")
        yield Static("")
        yield Button("Pause System", variant="warning")
        yield Button("Stop System", variant="error")

class LayoutA(App):
    CSS = """
    SidebarContent {
        width: 20%;
        dock: left;
        background: $panel;
        padding: 1;
    }
    
    #main-container {
        width: 100%;
        height: 100%;
    }

    WorkerMatrix {
        height: 50%;
        border: solid green;
    }

    Log {
        height: 50%;
        border: solid yellow;
    }
    """
    
    BINDINGS = [Binding("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield SidebarContent()
        with Vertical(id="main-container"):
            yield WorkerMatrix()
            log = Log()
            log.write("INFO: System started (Layout A).")
            log.write("INFO: Worker 1 scraping example.com...")
            yield log
        yield Footer()

class LayoutB(App):
    CSS = """
    WorkerMatrix {
        height: 100%;
    }
    Log {
        height: 100%;
    }
    SidebarContent {
        width: 100%;
        height: 100%;
        align: center middle;
    }
    """
    
    BINDINGS = [Binding("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with TabbedContent():
            with TabPane("Worker Matrix"):
                yield WorkerMatrix()
            with TabPane("Live Logs"):
                log = Log()
                log.write("INFO: System started (Layout B).")
                log.write("INFO: Worker 1 scraping example.com...")
                yield log
            with TabPane("System Stats"):
                yield SidebarContent()
        yield Footer()

if __name__ == "__main__":
    layout = "a"
    if len(sys.argv) > 1:
        layout = sys.argv[1].lower()
    
    if layout == "b":
        app = LayoutB()
    else:
        app = LayoutA()
    
    app.run()
