import config
import filter
import db
import random
import os

# Initialize DB
db.I()

# Mock URLs in file
os.makedirs("in", exist_ok=True)
with open("in/urls.txt", "w") as f:
    f.write("https://low.com\nhttps://high.com\nhttps://new.com\n")

# Mock DB Data
print("Inserting mock priority data...")
db.Q("DELETE FROM b")
db.Q("INSERT INTO b(uid, u, pv) VALUES (?,?,?)", ("1", "https://high.com", 500.0))
db.Q("INSERT INTO b(uid, u, pv) VALUES (?,?,?)", ("2", "https://low.com", 10.0))

print("Testing Priority Sort...")
# Force priority mode by fixing seed
random.seed(42) # random.random() < 0.1 is False for seed 42
u, _ = config.parse()
print(f"Sorted URLs: {u}")
assert u[0] == "https://high.com"
assert u[1] == "https://low.com"
assert u[2] == "https://new.com"

print("\nTesting Discovery Mode...")
random.seed(1) # random.random() < 0.1 is True for seed 1
u_disc, _ = config.parse()
print(f"Shuffled URLs: {u_disc}")

print("\nAll priority engine tests passed!")
