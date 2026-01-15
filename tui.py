
import logging
from textual.app import App, ComposeResult
from textual.containers import Container, Vertical
from textual.widgets import Header, Footer, Static, DataTable, Log, Label, Button
from textual.binding import Binding

class TextualLogHandler(logging.Handler):
    def __init__(self, app_instance):
        super().__init__()
        self.app_instance = app_instance

    def emit(self, record):
        msg = self.format(record)
        if self.app_instance.is_running:
            self.app_instance.call_from_thread(self.app_instance.write_log, msg)

class WorkerMatrix(DataTable):
    def on_mount(self) -> None:
        self.cursor_type = "row"
        self.add_columns("ID", "Status", "Action", "Target", "Proxy", "Stats", "Elapsed")

class SidebarContent(Container):
    def compose(self) -> ComposeResult:
        yield Label("[bold]System Status[/bold]")
        yield Label("Active Threads: 0", id="lbl_active_threads")
        yield Label("Total Success: 0", id="lbl_success")
        yield Label("Total Failures: 0", id="lbl_failures")
        yield Label("IP Score: -", id="lbl_ip_score")
        yield Static("")
        yield Button("Pause System", variant="warning", id="btn_pause")
        yield Button("Stop System", variant="error", id="btn_stop")

class ConductorApp(App):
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
    
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("p", "toggle_pause", "Pause/Resume"),
        Binding("s", "stop_system", "Stop"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield SidebarContent()
        with Vertical(id="main-container"):
            yield WorkerMatrix(id="worker_matrix")
            yield Log(id="log_view")
        yield Footer()

    def on_mount(self) -> None:
        self.title = "Conductor v2"

    def write_log(self, message: str) -> None:
        """Called by TextualLogHandler from any thread."""
        log_view = self.query_one("#log_view", Log)
        log_view.write(message)

    def update_worker(self, worker_id: str, status: str, action: str, target: str, proxy: str, stats: str, elapsed: str) -> None:
        """Update or add a worker row."""
        matrix = self.query_one("#worker_matrix", DataTable)
        try:
            matrix.update_cell(worker_id, "Status", status)
            matrix.update_cell(worker_id, "Action", action)
            matrix.update_cell(worker_id, "Target", target)
            matrix.update_cell(worker_id, "Proxy", proxy)
            matrix.update_cell(worker_id, "Stats", stats)
            matrix.update_cell(worker_id, "Elapsed", elapsed)
        except:
            # Row might not exist, add it
            # We assume worker_id is the Row Key
            if worker_id not in matrix.rows:
                 matrix.add_row(worker_id, status, action, target, proxy, stats, elapsed, key=worker_id)

    def action_toggle_pause(self) -> None:
        pass

    def action_stop_system(self) -> None:
        self.exit()

if __name__ == "__main__":
    app = ConductorApp()
    app.run()
