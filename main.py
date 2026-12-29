import os

ENTRY = """One Sock Left — mending & matching, est. the morning you gave up looking.
YOUR OTHER SOCK ISN'T LOST. IT'S WAITING.
In the window: one clothesline, forty single socks, each pinned beside a card naming the street where it was found — a red heel from Elm Row, a striped toe from the bus stop on 9th. Bring its partner, or bring the lonely one you kept. We darn holes invisibly, match orphans by yarn and wear, and sew a tiny brass number inside so the pair can find each other in any wash.
$3 a sock, matched or mended within 24 hours — or it's free, and we keep looking for a year.
Open 7am–7pm. First coffee for anyone who brings the whole drawer."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
