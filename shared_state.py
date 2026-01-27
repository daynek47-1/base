import threading

class SystemState:
    """Manages global thread-safe state for the scraper (Pause, Stop, Resume)."""
    def __init__(self):
        # _pause_event: Set = Running, Cleared = Paused
        self._pause_event = threading.Event()
        # _stop_event: Set = Stopped, Cleared = Running
        self._stop_event = threading.Event()
        # Start in running state
        self._pause_event.set()

    @property
    def is_paused(self):
        return not self._pause_event.is_set()

    @property
    def is_stopped(self):
        return self._stop_event.is_set()

    def pause(self):
        """Signals workers to pause."""
        self._pause_event.clear()

    def resume(self):
        """Signals workers to resume."""
        self._pause_event.set()

    def stop(self):
        """Signals workers to stop immediately."""
        self._stop_event.set()
        self._pause_event.set() # Ensure workers aren't stuck waiting for resume while stopping

    def wait_for_resume(self):
        """Block until the pause event is set."""
        self._pause_event.wait()

# Global instance
state = SystemState()

# Compatibility alias (to be removed after global main.py refactor)
st = state
