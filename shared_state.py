import threading

class SystemState:
    def __init__(self):
        self._pause_event = threading.Event()
        self._stop_event = threading.Event()
        self._pause_event.set() # Default to running (True)

    @property
    def is_paused(self):
        return not self._pause_event.is_set()

    @property
    def is_stopped(self):
        return self._stop_event.is_set()

    def pause(self):
        """Pauses execution."""
        self._pause_event.clear()

    def resume(self):
        """Resumes execution."""
        self._pause_event.set()

    def stop(self):
        """Signals all workers to stop."""
        self._stop_event.set()
        # Ensure we don't hang if we stop while paused
        self._pause_event.set()

    def wait_for_resume(self):
        """Blocks until the system is resumed (not paused)."""
        self._pause_event.wait()

# Global singleton instance
state = SystemState()
