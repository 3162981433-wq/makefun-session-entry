import os
LINE = "Session expired for your security. Your unsaved form and full cart are gone, but we kept your name, every click, and both password typos — priorities."
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
except OSError:
    with open("entry.txt", "w") as f:
        f.write(LINE + "\n")
print(LINE)
