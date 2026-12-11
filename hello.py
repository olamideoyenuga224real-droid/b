from datetime import datetime

# Ask for the user's name, and keep asking if they leave it blank
name = input("What is your name? ").strip()
while name == "":
    name = input("Please type your name: ").strip()

# Pick a greeting based on the time of day
hour = datetime.now().hour
if hour < 12:
    greeting = "Good morning"
elif hour < 18:
    greeting = "Good afternoon"
else:
    greeting = "Good evening"

print(f"{greeting}, {name}! Welcome to the command line.")
