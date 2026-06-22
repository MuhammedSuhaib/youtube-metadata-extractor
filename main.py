import requests
import re
import time

with open("channels.md", "r", encoding="utf-8") as f:
    text = f.read()

# Matches any text (name) followed by a newline and a handle (@...)
blocks = re.findall(r'^\s*(.+?)\s*\n\s*(@[\w.-]+)', text, re.MULTILINE)

if not blocks:
    print("No channels found. Check channels.md format.")
else:
    print(f"Found {len(blocks)} channels.\n")

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for name, handle in blocks:
    url = f"https://www.youtube.com/{handle}"
    res = requests.get(f"{url}/about?hl=en", headers=headers)
    
    date = "Unknown"
    if match := re.search(r'var ytInitialData = ({.*?});', res.text, re.DOTALL):
        if date_match := re.search(r'"joinedDateText":\s*\{[^}]*"content":\s*"([^"]+)"', match.group(1)):
            date = date_match.group(1)
            
    print(f"{name.strip()} | {url} | {date}")
    time.sleep(1) # Prevents YouTube from rate-limiting your IP