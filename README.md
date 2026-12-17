# Deadline Nudger 📅

Deadline Nudger is a little script I built in python to remind me at 6pm my time a day before a deadline and the day of. I built it to remind me after work to actually do my homework.

## What it does
- Checks what day it is
- Sends a reminder to my phone when a school deadline is coming up
- Runs automatically every evening in the cloud, so my PC doesn't need to be on

## How it works
- **Python** picks the right reminder based on the weekday
- **ntfy.sh** delivers the push notification to my phone
- **GitHub Actions** runs the script on a daily schedule
- The ntfy topic is stored as a **GitHub Secret**

## Run it yourself
1. Install the ntfy app and subscribe to a private topic
2. Fork this repo and add a secret named `NTFY_TOPIC` with your topic
3. Edit the reminders in `nudger.py` to match your schedule

## What I learned
- [2-3 things, like debugging the NoneType error or how timezones break cron jobs]

## Next ideas
- Possibly make the notification title what my class title is so it looks cleaner, or change it to only notify me on the actual due date.