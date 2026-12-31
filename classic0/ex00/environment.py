import sys
import time

if len(sys.argv) != 2:
    sys.exit("write one season")

season = sys.argv[1]

if season == "spring":
    temp = 10
elif season == "summer":
    temp = 24
elif season == "autumn":
    temp = 15
elif season == "winter":
    temp = 4
else:
    sys.exit("wrong season")

count = 0

while count < 48:
    print(temp, flush=True)
    time.sleep(1)

    if count < 10:
        temp = temp - 0.25    # آخر الليل: برد
    elif count < 30:
        temp = temp + 0.5     # النهار: حر
    else:
        temp = temp - 0.25    # المسا: برد

    count = count + 1