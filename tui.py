
from textual.widgets import Header, Footer, Static, DataTable, Log, Label, Button, Sparkline, TabbedContent, TabPane, Input
from textual.screen import ModalScreen
from textual.binding import Binding
from shared_state import st
import db as d

class OverwriteModal(ModalScreen):
    # ... (previous code)

class AddURLModal(ModalScreen):
    def compose(self) -> ComposeResult:
        with Vertical(id="modal_container"):
            yield Label("Add New URL to Staging")
            yield Input(placeholder="https://new-site.com", id="new_url")
            yield Horizontal(
                Button("Stage URL ➕", variant="success", id="stage_save"),
                Button("Cancel", id="stage_cancel"),
                id="stage_row"
            )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "stage_cancel":
            self.dismiss()
            return
        
        if event.button.id == "stage_save":
            url = self.query_one("#new_url", Input).value
            if url:
                with open("data/staging_urls.txt", "a") as f:
                    f.write(f"\n{url}")
                self.dismiss(True)

class AuditModal(ModalScreen):
    def __init__(self, url: str):
        super().__init__()
        self.url = url

    def compose(self) -> ComposeResult:
        with Vertical(id="modal_container"):
            yield Label(f"[bold]Audit URL:[/bold] {self.url}")
            
            yield Label("Paste Site JSON API Response:")
            yield TextArea(id="json_input", classes="json_box")
            yield Button("Parse & Auto-Fill ⚡", variant="primary", id="btn_parse_json")
            
            yield Label("Manual Overwrite:")
            yield Horizontal(
                Input(placeholder="Bonus Name", id="in_name"),
                Input(placeholder="Amount", id="in_amount"),
                classes="form_row"
            )
            yield Horizontal(
                Input(placeholder="Rollover", id="in_rollover"),
                Input(placeholder="Min/Max WD", id="in_withdraw"),
                classes="form_row"
            )
            
            yield Horizontal(
                Button("Verified ✅", variant="success", id="audit_verified"),
                Button("Broken Link 🔗", variant="error", id="audit_broken"),
                Button("Fix Parser 🛠️", variant="warning", id="audit_fix_parser"),
                id="audit_row_1"
            )
            yield Button("Cancel", id="audit_cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "audit_cancel":
            self.dismiss()
            return
        
        if event.button.id == "btn_parse_json":
            self.parse_json_input()
            return

        status_map = {
            "audit_verified": "verified",
            "audit_broken": "broken_link",
            "audit_fix_parser": "parser_fix_needed",
        }
        
        if event.button.id in status_map:
            status = status_map[event.button.id]
            d.update_verification_status(self.url, status)
            
            if status == "parser_fix_needed":
                report_path = d.export_diagnostic_report(self.url)
                if report_path:
                    self.app.notify(f"Diagnostic report exported: {report_path}")
                else:
                    self.app.notify("No debug HTML found for this site", variant="warning")
            
            if status == "manual_only":
                self.dismiss("trigger_overwrite")
                return

            self.dismiss(True)

    def parse_json_input(self) -> None:
        raw = self.query_one("#json_input", TextArea).text
        try:
            data = json.loads(raw)
            # Find bonus/promotions
            bonuses = data.get('data', {}).get('bonus', []) + data.get('data', {}).get('promotions', [])
            if not bonuses and isinstance(data, list): bonuses = data
            
            if bonuses:
                b = bonuses[0] # Pick first
                self.query_one("#in_name", Input).value = str(b.get('name', ''))
                self.query_one("#in_amount", Input).value = str(b.get('amount', ''))
                self.query_one("#in_rollover", Input).value = str(b.get('rollover', ''))
                self.notify("JSON parsed successfully")
                
                # Check for mirrors
                self.check_mirrors(raw)
            else:
                self.notify("No bonuses found in JSON", variant="error")
        except Exception as e:
            self.notify(f"JSON Error: {e}", variant="error")

    def check_mirrors(self, text: str) -> None:
        import re
        mirrors = re.findall(r'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        if mirrors:
            with open('data/staging_urls.txt', 'a') as f:
                for m in mirrors:
                    if m != self.url:
                        f.write(f"{m}\n")
            self.notify(f"Staged {len(mirrors)} potential mirrors")

    def save_audit(self, status: str) -> None:
        d.update_verification_status(self.url, status)
        
        # Save manual data if present
        name = self.query_one("#in_name", Input).value
        if name:
            amount = self.query_one("#in_amount", Input).value
            uid = f"manual|{self.url}"
            # Insert into b as verified
            d.Q("""
                REPLACE INTO b (uid, u, name, v, verified, sl, raw) 
                VALUES (?, ?, ?, ?, 1, CURRENT_TIMESTAMP, ?)
            """, (uid, self.url, name, amount, '{"source": "manual"}'))

class WorkerMatrix(DataTable):
    def on_mount(self) -> None:
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns("ID", "Status", "Target", "Metrics", "Network", "Details")
        # Initialize with 5 fixed rows
        self.add_row("🏠 Local", "⚪ Idle", "-", "✅ 0 | ❌ 0", "127.0.0.1", "Waiting...", key="0")
        for i in range(1, 5):
            self.add_row(f"🤖 Proxy {i}", "⚪ Idle", "-", "✅ 0 | ❌ 0", "-", "Waiting...", key=str(i))

class ResearchBacklog(DataTable):
    BINDINGS = [
        Binding("a", "add_url", "Add URL"),
    ]

    def on_mount(self) -> None:
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns("URL", "Last Scraped", "Status", "Errors", "Audit Status")
        self.refresh_backlog()

    def action_add_url(self) -> None:
        self.app.push_screen(AddURLModal(), self.handle_add_url)

    def handle_add_url(self, result: bool) -> None:
        if result:
            self.app.notify("URL staged for discovery")

    def refresh_backlog(self) -> None:
        self.clear()
        backlog = d.get_research_backlog(limit=100)
        for u, ts, status, fc, vs in backlog:
            self.add_row(u, ts or "NEVER", status, str(fc), vs or "pending")

class SidebarContent(Container):
    def compose(self) -> ComposeResult:
        yield Label("[bold]System Status[/bold]")
        yield Label("Active Threads: 0", id="lbl_active_threads")
        
        yield Label("Success Trend (60s):")
        yield Sparkline(data=[], summary_function=max, id="spark_success")
        
        yield Label("Failure Trend (60s):")
        yield Sparkline(data=[], summary_function=max, id="spark_failure")
        
        yield Label("Total Success: 0", id="lbl_success")
        yield Label("Total Failures: 0", id="lbl_failures")
        yield Label("Burned Proxies: 0", id="lbl_burned")
        yield Label("IP Score: -", id="lbl_ip_score")
        
        yield Static("")
        yield Button("Pause System", variant="warning", id="btn_pause")
        yield Button("Stop System", variant="error", id="btn_stop")

class ConductorApp(App):
    CSS = """
    SidebarContent {
        width: 25%;
        dock: left;
        background: $panel;
        padding: 1;
    }
    
    #main-container {
        width: 100%;
        height: 100%;
    }

    WorkerMatrix {
        height: 16; /* Fixed height for ~5-6 rows */
        border: solid green;
    }

    Log {
        height: 1fr; /* Fills remaining space */
        border: solid yellow;
    }
    
    Sparkline {
        height: 3;
        margin-bottom: 1;
    }

    #spark_success {
        color: green;
    }

    #spark_failure {
        color: red;
    }

    #modal_container {
        width: 60%;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 1;
        align: center middle;
    }

    #modal_container_large {
        width: 80%;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 1;
        align: center middle;
    }

    #modal_container_large Input {
        margin-bottom: 1;
    }

    #modal_container Label {
        margin-bottom: 1;
        text-align: center;
        width: 100%;
    }

    #modal_container Button {
        margin: 1;
    }

    #audit_row_1, #audit_row_2, #ov_row {
        height: auto;
        align: center middle;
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
        with TabbedContent():
            with TabPane("Live Monitor", id="tab_live"):
                with Vertical(id="main-container"):
                    yield WorkerMatrix(id="worker_matrix")
                    yield Log(id="log_view")
            with TabPane("Research", id="tab_research"):
                yield ResearchBacklog(id="research_backlog")
        yield Footer()

    def on_mount(self) -> None:
        self.title = "Conductor v2"

    def write_log(self, message: str) -> None:
        """Called by TextualLogHandler from any thread."""
        try:
            log_view = self.query_one("#log_view", Log)
            log_view.write(message)
        except Exception:
            pass

    def update_worker(self, worker_id: str, status: str, target: str, metrics: str, network: str, details: str) -> None:
        """Update a worker row."""
        try:
            matrix = self.query_one("#worker_matrix", DataTable)
            # We map worker IDs 0-4 to the table keys
            key = str(worker_id)
            if key in matrix.rows:
                matrix.update_cell(key, "Status", status)
                matrix.update_cell(key, "Target", target)
                matrix.update_cell(key, "Metrics", metrics)
                matrix.update_cell(key, "Network", network)
                matrix.update_cell(key, "Details", details)
        except Exception:
            pass
    
    def update_sparkline(self, type: str, value: int) -> None:
        """Update sparklines."""
        try:
            if type == "success":
                spark = self.query_one("#spark_success", Sparkline)
            else:
                spark = self.query_one("#spark_failure", Sparkline)
            
            # Ensure data is a list
            data = list(spark.data) if spark.data else []
            data.append(float(value))
            if len(data) > 60:
                data.pop(0)
            spark.data = data
        except Exception:
            pass

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_pause":
            self.action_toggle_pause()
        elif event.button.id == "btn_stop":
            self.action_stop_system()

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        if event.data_table.id == "research_backlog":
            # URL is in the first column
            url = event.data_table.get_row(event.row_key)[0]
            self.push_screen(AuditModal(url), self.handle_audit_result)

    def handle_audit_result(self, result) -> None:
        if result == "trigger_overwrite":
            # We need to find the URL again or pass it through. 
            # For now, let's just use the selected row.
            matrix = self.query_one("#research_backlog", ResearchBacklog)
            url = matrix.get_row(matrix.cursor_row)[0]
            self.push_screen(OverwriteModal(url), self.handle_audit_result)
            return

        if result:
            self.query_one("#research_backlog", ResearchBacklog).refresh_backlog()
            self.notify("Audit status updated")

    def update_stats(self, active: str, success: str, failures: str, burned: str, ip_score: str) -> None:
        """Update sidebar statistics."""
        try:
            self.query_one("#lbl_active_threads", Label).update(f"Active Threads: {active}")
            self.query_one("#lbl_success", Label).update(f"Total Success: {success}")
            self.query_one("#lbl_failures", Label).update(f"Total Failures: {failures}")
            self.query_one("#lbl_burned", Label).update(f"Burned/Cooling: {burned}")
            self.query_one("#lbl_ip_score", Label).update(f"IP Score: {ip_score}")
        except: pass

    def action_toggle_pause(self) -> None:
        if st.ip:
            st.p()
            self.notify("System Paused")
            self.query_one("#btn_pause", Button).label = "Resume System"
            self.query_one("#btn_pause", Button).variant = "success"
        else:
            st.r()
            self.notify("System Resumed")
            self.query_one("#btn_pause", Button).label = "Pause System"
            self.query_one("#btn_pause", Button).variant = "warning"

    def action_stop_system(self) -> None:
        st.s()
        self.notify("System Stopping...")
        # We don't exit immediately, we let the threads finish


if __name__ == "__main__":
    app = ConductorApp()
    app.run()
