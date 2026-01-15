import unittest
import asyncio
from web_server import p_sys, r_sys, s_sys, g_stat
from shared_state import st

class TestControlAPI(unittest.IsolatedAsyncioTestCase):
    async def test_control_flow(self):
        # 1. Initially should be running (not paused, not stopped)
        st.r()
        self.assertFalse(st.ip)
        self.assertFalse(st.ist)

        # 2. Test Pause
        resp = await p_sys()
        self.assertEqual(resp["status"], "paused")
        self.assertTrue(st.ip)

        # 3. Test Resume
        resp = await r_sys()
        self.assertEqual(resp["status"], "running")
        self.assertFalse(st.ip)

        # 4. Test Stop
        resp = await s_sys()
        self.assertEqual(resp["status"], "stopping")
        self.assertTrue(st.ist)

    async def test_status_endpoint(self):
        st.r()
        st._se.clear() 
        
        status = await g_stat()
        self.assertFalse(status["is_paused"])
        self.assertFalse(status["is_stopped"])
        
        await p_sys()
        status = await g_stat()
        self.assertTrue(status["is_paused"])

if __name__ == "__main__":
    unittest.main()