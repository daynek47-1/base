import filter
import datetime

tests = [
    ("Valid until: 2026-01-20", "2026-01-20"),
    ("Ends: 15/01", "2026-01-15"),
    ("Bonus expires on 10/02/2026", "2026-02-10"),
    ("No date here", None),
]

print("Testing Expiry Extraction...")
for text, expected in tests:
    res = filter.extract_expiry(text)
    res_str = res.strftime("%Y-%m-%d") if res else None
    print(f"Text: {text} -> Found: {res_str} (Expected: {expected})")
    assert res_str == expected
print("All tests passed!")
