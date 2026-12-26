import time
hour = time.localtime().tm_hour #remember this for time
if hour < 12:
    greeting = "Good morning"
elif hour < 17:
    greeting = "Good afternoon"
elif hour < 19:
    greeting = "Good evening"
else:
    greeting = "Good night"
print(f"{greeting}")                