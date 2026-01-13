import io_manager as io
import db
import datetime
import time

# Initialize DB
db.I()

print("Testing Session Persistence...")

# 1. Save a session
print("Saving session...")
io.S("test_user", "https://test.com", {"ck": "test"}, {"token": "t1"})
s1 = io.L("test_user", "https://test.com")
print(f"Session 1 ts: {s1['ts']}")

# 2. Check if valid
ts = datetime.datetime.fromisoformat(s1['ts']).replace(tzinfo=datetime.timezone.utc)
assert (datetime.datetime.now(datetime.timezone.utc) - ts).total_seconds() < 21600
print("Session 1 is valid (TTL test)")

# 3. Simulate expired session (manual DB update)
print("Simulating expired session...")
db.Q("UPDATE s SET ts = ? WHERE uid = ?", ("2020-01-01 00:00:00", "test_user"))
s2 = io.L("test_user", "https://test.com")
ts2 = datetime.datetime.fromisoformat(s2['ts']).replace(tzinfo=datetime.timezone.utc)
assert (datetime.datetime.now(datetime.timezone.utc) - ts2).total_seconds() > 21600
print("Session 2 is expired as expected")

print("All session tests passed!")
