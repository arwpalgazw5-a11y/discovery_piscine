import sys

low = float(sys.argv[1])
high = float(sys.argv[2])

first = True
inside = 0

for line in sys.stdin:
    outside = float(line)

    
    if first == True:
        inside = outside
        first = False

    
    if inside < low:
        inside = inside + 0.5
        print(outside, "- heating -", inside, flush=True)

    
    elif inside > high:
        inside = inside - 0.5
        print(outside, "- cooling -", inside, flush=True)

    
    else:
        if inside < outside:
            inside = inside + 0.25
        if inside > outside:
            inside = inside - 0.25
        print(outside, "- nothing -", inside, flush=True)