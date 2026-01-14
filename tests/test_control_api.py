import unittest
import asyncio
from web_server import pause_system, resume_system, stop_system, get_status
from shared_state import state

class TestControlAPI(unittest.IsolatedAsyncioTestCase):
    async def test_control_flow(self):
        # 1. Initially should be running (not paused, not stopped)
        # Reset state if it was modified by other tests
        state.resume()
        self.assertFalse(state.is_paused)
        self.assertFalse(state.is_stopped)

        # 2. Test Pause
        resp = await pause_system()
        self.assertEqual(resp["status"], "paused")
        self.assertTrue(state.is_paused)

        # 3. Test Resume
        resp = await resume_system()
        self.assertEqual(resp["status"], "running")
        self.assertFalse(state.is_paused)

        # 4. Test Stop
        resp = await stop_system()
        self.assertEqual(resp["status"], "stopping")
        self.assertTrue(state.is_stopped)

    async def test_status_endpoint(self):
        # Reset state
        state.resume()
        state._stop_event.clear() # Force clear for test
        
        status = await get_status()
        self.assertFalse(status["is_paused"])
        self.assertFalse(status["is_stopped"])
        
        await pause_system()
        status = await get_status()
        self.assertTrue(status["is_paused"])

if __name__ == "__main__":
    unittest.main()
