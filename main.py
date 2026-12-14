import os

line = "Sorry I'm late — my kid told her class I'm a spy, so the principal kept me to explain why I drive a 2014 Corolla."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
