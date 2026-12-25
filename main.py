import argparse
import os
import time
from donut import render_frame

parser = argparse.ArgumentParser(description="Spinning terminal donut")
parser.add_argument("--speed", type=float, default=1.0)
parser.add_argument("--frames", type=int, default=0)
args = parser.parse_args()

os.system("")
a = 0
b = 0
count = 0
print("\x1b[2J\x1b[?25l", end="")

try:
    while args.frames == 0 or count < args.frames:
        frame = render_frame(a, b)
        print("\x1b[H" + frame, end="", flush=True)
        a += 0.07 * args.speed
        b += 0.03 * args.speed
        count += 1
        time.sleep(0.03)
except KeyboardInterrupt:
    pass
finally:
    print("\x1b[?25h")