import os

LINE = (
    "By Dec 2027, the first $1B company with zero human employees will run "
    "entirely onchain: AI agents will raise its token capital, hire other agents, and "
    "settle every bill in stablecoins."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
