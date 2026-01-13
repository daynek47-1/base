import discover
import os
from unittest.mock import patch, MagicMock

# Create mock affiliate page
MOCK_HTML = """
<html>
    <body>
        <a href="https://new-casino-1.com">New Casino 1</a>
        <a href="https://facebook.com/casino">Social Link</a>
        <a href="https://existing-casino.com">Existing one</a>
        <a href="https://google.com">Search</a>
    </body>
</html>
"""

# Mock existing urls.txt
os.makedirs("in", exist_ok=True)
with open("in/urls.txt", "w") as f:
    f.write("https://existing-casino.com\n")

# Clear staging
if os.path.exists("data/staging_urls.txt"):
    os.remove("data/staging_urls.txt")

print("Testing URL Discovery...")

# Mock requests.get
with patch('requests.get') as mock_get:
    mock_response = MagicMock()
    mock_response.text = MOCK_HTML
    mock_get.return_value = mock_response
    
    # Run discovery
    discover.run_discovery(["https://seed.com"])

assert os.path.exists("data/staging_urls.txt")
with open("data/staging_urls.txt", "r") as f:
    staging = f.read()
    print(f"Staging content:\n{staging}")
    assert "https://new-casino-1.com" in staging
    assert "google.com" not in staging
    assert "facebook.com" not in staging

print("All discovery tests passed!")