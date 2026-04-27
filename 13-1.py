#13.1
import datetime
today = str(datetime.date.today())

with open ("today.txt", "w") as f:
    f.write(today)