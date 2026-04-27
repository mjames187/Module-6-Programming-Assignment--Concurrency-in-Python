#13.2
f = open("today.txt")
today_string = f.read()

#13.3
import time
fmt = "%Y-%m-%d"
print(time.strptime(today_string,fmt))