import os

ENTRY = "At 7:12 my keys locked themselves inside, clicked the deadbolt at 7:13, and watched through the peephole while Dina carried my interview shoes to the lobby: evicted."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
