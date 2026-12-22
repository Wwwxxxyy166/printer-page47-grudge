import os

# Drafting notes
# Draft 1: printer tired of deadlines, too generic.
# Page 47 and the March cyan insult make it a specific grudge.
# First-person printer voice, no surrounding quotation marks.
# Punchline lands in the back half: it kept the receipt.
# Revision: trimmed to stay under 160 characters.
# Final pass: concrete detail first, punchline in back half.

ENTRY = "I jammed on page 47 of your boarding pass because you called my cyan 'basically empty' in March and I have kept that receipt longer than you have."
LIMIT = 160

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
