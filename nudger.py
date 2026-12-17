# deadline_nudger v1
# Prints a reminder based on what day of the week it is.

# "import" loads a tool that comes with Python. datetime knows dates and times.
from datetime import datetime

# A dicionary maps keys to values. Here: weekday number -> reminder.
# Python counts weekdays from Monday=0 to Sunday=6. So 0 is Monday, 1 is Tuesday, etc.
REMINDERS = {
    2: "📝 DQ is due TOMORROW (Thursday) at 11:59 PM! Try to get a post in today.",
    3: "🚨 DQ is due TODAY",
    5: "📄 Weekly paper + 2 DQ replies are due TOMORROW (Sunday).",
    6: "🚨 Weekly paper + 2 DQ replies are due TODAY",
}

# Get today's date/time, then ask for its weekday number (0-6).
today = datetime.now()
day_number = today.weekday()

#.get() looks up the key. If it's missing (e.g., Monday), it returns the fallback text instead of crashing.
message = REMINDERS.get(day_number, "✅ Nothing due today. Maybe start your DQ's early?")

#strftime formats a date as text: %a = weekday name, %b %d = weekday name, %b %d = "Dec 16"
print(f"{today.strftime('%a, %b %d')}: {message}")
