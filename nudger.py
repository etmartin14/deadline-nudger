# deadline_nudger v3

import os

from datetime import datetime
from pathlib import Path        # handles file paths cleanly on any OS
import urllib.request           # built-in tool for making web requests (no install needed)

REMINDERS = {
    2: "📝 DQ is due TOMORROW (Thursday) at 11:59 PM! Try to get a post in today.",
    3: "🚨 DQ is due TODAY",
    5: "📄 Weekly paper + 2 DQ replies are due TOMORROW (Sunday).",
    6: "🚨 Weekly paper + 2 DQ replies are due TODAY",
}
TOPIC_FILE = Path(__file__).parent / "topic.txt"
topic = os.environ.get("NTFY_TOPIC")
if not topic:
    topic = TOPIC_FILE.read_text().strip()

# Get today's date/time, then ask for its weekday number (0-6).
today = datetime.now()
day_number = today.weekday()
message = REMINDERS.get(day_number, "✅ Nothing due today. Maybe start your DQ's early?")
full_message = f"{today.strftime('%a, %b %d')}: {message}"
print(full_message)

request = urllib.request.Request(
    f"https://ntfy.sh/{topic}",
    data=full_message.encode("utf-8"),
    headers={"Title": "Deadline Nudger"},
)
urllib.request.urlopen(request)

print("Sent to phone via ntfy.sh")