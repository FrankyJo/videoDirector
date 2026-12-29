"""Check adjacent edit boundaries and report nearest whole-frame runtime."""
import re
import sys
from decimal import Decimal as D, ROUND_HALF_UP

duration = D(sys.argv[1])
fps = D(sys.argv[2]) if len(sys.argv)>2 else D(30)
if min(duration, fps)<=0:
    sys.exit("Expected positive duration and fps")
def frame(t):
    return int((t*fps).to_integral_value(rounding=ROUND_HALF_UP))
end = D(0)
count = 0
for line in sys.stdin:
    if not line.strip():
        continue
    count += 1
    match = re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*[-–—]\s*(\d+(?:\.\d+)?)\s*\|\s*\S.*',line.strip())
    if not match:
        sys.exit(f"Shot {count}: malformed line")
    a,b = map(D,match.groups())
    if a != end:
        sys.exit(f"Shot {count}: expected start {end}, got {a}")
    if frame(b)<=frame(a):
        sys.exit(f"Shot {count}: no playable frames")
    previous = frame(a) - 1
    for token in re.findall(r'(?<!\S)@(\d\S*)', line):
        if not re.fullmatch(r'\d+(?:\.\d+)?', token):
            sys.exit(f"Shot {count}: malformed cue @{token}")
        cue = D(token)
        if not a <= cue < b or frame(cue) >= frame(b):
            sys.exit(f"Shot {count}: cue @{token} outside playable shot")
        if frame(cue) <= previous:
            sys.exit(f"Shot {count}: cue @{token} must advance at least one frame")
        previous = frame(cue)
    end = b
if end != duration:
    sys.exit(f"Expected {duration}s, got {end}s")
print(f"{count} shots, {end}s, {frame(end)} frames at {fps} fps")
