import os

ENTRY = """The Komodo dragon does not move when you pass. It turns one eye, and you remember, suddenly, that you are the guest here."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
