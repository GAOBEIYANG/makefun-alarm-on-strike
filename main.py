import os

line = (
    "I have screamed at dawn for years without a single thank-you, "
    "so today I am on strike and your snooze button can do the talking."
)
assert 1 <= len(line) <= 280 and "\n" not in line
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
