import os

TEXT = "You've refreshed the same dashboard 6 times. It's 3 PM, I'm empty, and the numbers aren't the problem. Refill me?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
